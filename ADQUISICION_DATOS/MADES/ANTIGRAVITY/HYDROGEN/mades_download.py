#!/usr/bin/env python3
"""Herramienta CLI autónoma para la adquisición controlada de datos del MADES.

Diseñada para ejecutarse directamente desde la terminal sin dependencia de
agentes de IA. Implementa:
- Selección explícita de estaciones, parámetros y ventanas temporales.
- Paginación por cursor preservando los filtros originales de la consulta.
- Control estricto de frecuencia (pausa entre páginas, pausa periódica, ventana
  móvil por minuto, manejo de HTTP 429 / Retry-After y reintentos acotados).
- Persistencia atómica de páginas crudas y reanudación por cursor sin perder
  progreso ni escribir archivos Parquet truncados.
- Reconocimiento de los 200 archivos Parquet históricos existentes (194 anuales
  y 6 mensuales de PM10) para evitar descargas redundantes sin ocultar archivos
  parciales o truncados.
- Preservación íntegra de las observaciones recibidas (sin interpolación,
  conversión de unidades ni eliminación de filas).
- Autenticación segura mediante variable de entorno o entrada oculta.
"""

from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
import getpass
import gzip
import json
import os
from pathlib import Path
import re
import sys
import time
from typing import Any, Callable, Iterable
from urllib.parse import parse_qs, urlencode, urlparse, urlunparse

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import requests
from requests.adapters import HTTPAdapter


DEFAULT_BASE_URL = "https://calidadaire.mades.gov.py/api/v1"
DEFAULT_KEY_ENV = "MADES_API_KEY"
DEFAULT_DATA_DIR = Path("/home/dbaez/tesis/data/mades/adquisicion_controlada")
DEFAULT_HISTORICAL_ANNUAL_DIR = Path("/home/dbaez/tesis/data/mades/raw")
DEFAULT_HISTORICAL_PM10_DIR = Path(
    "/home/dbaez/pm25_ml_experiment/01_data_raw/mades/pm10"
)
DEFAULT_PER_PAGE = 100
DEFAULT_DELAY_SECONDS = 1.1
DEFAULT_PAUSE_EVERY = 50
DEFAULT_PAUSE_SECONDS = 10.0
DEFAULT_STATION_PAUSE_SECONDS = 3.0
DEFAULT_MAX_REQUESTS_PER_MIN = 55
DEFAULT_MAX_RETRIES = 8
DEFAULT_TIMEOUT_SECONDS = 30.0

PARAGUAY_TZ = timezone(timedelta(hours=-3))
ANNUAL_PARQUET_RE = re.compile(r"^(?P<param>.+)_(?P<year>\d{4})\.parquet$")
MONTHLY_PARQUET_RE = re.compile(
    r"^(?P<param>.+)_(?P<year>\d{4})_(?P<month>\d{2})\.parquet$"
)
STATION_DIR_RE = re.compile(r"^(?:station_)?(?P<id>\d+)$")


class MadesClientError(RuntimeError):
    """Error operativo o de protocolo al comunicarse con la API del MADES."""


class MaxCallsReachedError(RuntimeError):
    """Se alcanzó el límite explícito --max-calls configurado por el operador."""


class SecretRedactor:
    """Enmascara credenciales antes de emitir mensajes, logs o errores."""

    def __init__(self, secrets: Iterable[str] = ()) -> None:
        self._secrets = [s for s in dict.fromkeys(secrets) if s]

    def add(self, secret: str | None) -> None:
        if secret and secret not in self._secrets:
            self._secrets.append(secret)

    def redact(self, text: str) -> str:
        masked = text
        for secret in self._secrets:
            if secret in masked:
                masked = masked.replace(secret, "[REDACTED]")
        return masked


class PinnedSNIAdapter(HTTPAdapter):
    """HTTPAdapter que conecta a una IP explícita manteniendo TLS + SNI del dominio.

    Permite resolver contingencias de DNS sin desactivar jamás la verificación
    del certificado TLS (verify=True) ni el nombre de host esperado en el SAN.
    """

    def __init__(self, target_host: str, resolve_ip: str, **kwargs: Any) -> None:
        self._target_host = target_host
        self._resolve_ip = resolve_ip
        super().__init__(**kwargs)

    def init_poolmanager(self, *args: Any, **kwargs: Any) -> Any:
        kwargs["server_hostname"] = self._target_host
        kwargs["assert_hostname"] = self._target_host
        return super().init_poolmanager(*args, **kwargs)


class RateLimiter:
    """Controlador de frecuencia con pausa base, pausa periódica y ventana móvil."""

    def __init__(
        self,
        delay_seconds: float = DEFAULT_DELAY_SECONDS,
        pause_every: int = DEFAULT_PAUSE_EVERY,
        pause_seconds: float = DEFAULT_PAUSE_SECONDS,
        max_requests_per_min: int = DEFAULT_MAX_REQUESTS_PER_MIN,
        sleep_fn: Callable[[float], None] = time.sleep,
        monotonic_fn: Callable[[], float] = time.monotonic,
    ) -> None:
        if delay_seconds < 0 or pause_seconds < 0:
            raise ValueError("Las pausas no pueden ser negativas.")
        if max_requests_per_min < 1 or max_requests_per_min > 60:
            raise ValueError("max_requests_per_min debe estar entre 1 y 60.")
        self.delay_seconds = delay_seconds
        self.pause_every = max(0, pause_every)
        self.pause_seconds = pause_seconds
        self.max_requests_per_min = max_requests_per_min
        self._sleep = sleep_fn
        self._monotonic = monotonic_fn
        self._request_timestamps: deque[float] = deque()
        self._total_requests = 0

    def wait_for_slot(self, is_page_step: bool = False, page_index: int = 0) -> None:
        """Espera el tiempo necesario antes de emitir la siguiente petición HTTP."""
        if is_page_step and page_index > 1:
            if self.delay_seconds > 0:
                self._sleep(self.delay_seconds)
            if (
                self.pause_every > 0
                and self.pause_seconds > 0
                and (page_index - 1) % self.pause_every == 0
            ):
                self._sleep(self.pause_seconds)

        now = self._monotonic()
        cutoff = now - 60.0
        while self._request_timestamps and self._request_timestamps[0] <= cutoff:
            self._request_timestamps.popleft()

        if len(self._request_timestamps) >= self.max_requests_per_min:
            oldest = self._request_timestamps[0]
            wait_needed = max(0.0, (oldest + 60.05) - now)
            if wait_needed > 0:
                self._sleep(wait_needed)
            now = self._monotonic()
            cutoff = now - 60.0
            while self._request_timestamps and self._request_timestamps[0] <= cutoff:
                self._request_timestamps.popleft()

        self._request_timestamps.append(self._monotonic())
        self._total_requests += 1


class MadesApiClient:
    """Cliente HTTP seguro y acotado para la API v1 del MADES."""

    def __init__(
        self,
        base_url: str,
        api_key: str,
        rate_limiter: RateLimiter,
        redactor: SecretRedactor,
        timeout: float = DEFAULT_TIMEOUT_SECONDS,
        max_retries: int = DEFAULT_MAX_RETRIES,
        max_calls: int | None = None,
        resolve_ip: str | None = None,
        sleep_fn: Callable[[float], None] = time.sleep,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.rate_limiter = rate_limiter
        self.redactor = redactor
        self.timeout = timeout
        self.max_retries = max(0, max_retries)
        self.max_calls = max_calls
        self.resolve_ip = resolve_ip
        self.sleep_fn = sleep_fn
        self.calls_made = 0

        parsed = urlparse(self.base_url)
        if parsed.scheme not in {"https", "http"} or not parsed.netloc:
            raise ValueError(f"URL base inválida: {base_url}")
        self._base_parsed = parsed

        self.session = requests.Session()
        self.session.trust_env = False
        self.session.headers.update(
            {
                "Accept": "application/json",
                "X-Api-Key": api_key,
                "User-Agent": "mades-download-cli/1.0",
            }
        )
        if self.resolve_ip:
            if parsed.scheme != "https":
                raise ValueError("--resolve-ip solo aplica a URLs HTTPS.")
            hostname = parsed.hostname or ""
            adapter = PinnedSNIAdapter(target_host=hostname, resolve_ip=self.resolve_ip)
            self.session.mount(f"https://{self.resolve_ip}", adapter)
            self.session.headers["Host"] = parsed.netloc

    def _build_request_url(self, path: str) -> str:
        clean_path = path if path.startswith("/") else f"/{path}"
        full_url = f"{self.base_url}{clean_path}"
        if not self.resolve_ip:
            return full_url
        parsed = urlparse(full_url)
        port = f":{parsed.port}" if parsed.port else ""
        return urlunparse(parsed._replace(netloc=f"{self.resolve_ip}{port}"))

    @staticmethod
    def _parse_retry_after(header_value: str | None) -> float | None:
        if not header_value:
            return None
        try:
            seconds = float(header_value.strip())
            return max(0.0, min(seconds, 300.0))
        except ValueError:
            return None

    def get_json(
        self,
        path: str,
        params: dict[str, Any] | None = None,
        is_page_step: bool = False,
        page_index: int = 0,
    ) -> tuple[Any, dict[str, str]]:
        """Ejecuta GET con control de tasa, reintentos acotados y verificación TLS."""
        if self.max_calls is not None and self.calls_made >= self.max_calls:
            raise MaxCallsReachedError(
                f"Se alcanzó --max-calls={self.max_calls}; ejecución detenida limpiamente."
            )

        url = self._build_request_url(path)
        last_error: Exception | None = None

        for attempt in range(self.max_retries + 1):
            if self.max_calls is not None and self.calls_made >= self.max_calls:
                raise MaxCallsReachedError(
                    f"Se alcanzó --max-calls={self.max_calls}; ejecución detenida limpiamente."
                )

            self.rate_limiter.wait_for_slot(
                is_page_step=is_page_step and attempt == 0,
                page_index=page_index,
            )
            self.calls_made += 1

            try:
                resp = self.session.get(
                    url,
                    params=params,
                    timeout=self.timeout,
                    verify=True,
                    allow_redirects=False,
                )
            except requests.RequestException as exc:
                last_error = exc
                if attempt >= self.max_retries:
                    break
                backoff = min(60.0, 2.0 ** min(attempt + 1, 5))
                self.sleep_fn(backoff)
                continue

            if 300 <= resp.status_code < 400:
                location = resp.headers.get("Location", "")
                raise MadesClientError(
                    f"Redirección inesperada HTTP {resp.status_code} hacia {self.redactor.redact(location)}"
                )

            if resp.status_code == 429:
                retry_after = self._parse_retry_after(resp.headers.get("Retry-After"))
                wait_s = retry_after if retry_after is not None else min(90.0, 15.0 * (attempt + 1))
                last_error = MadesClientError("HTTP 429 Too Many Requests")
                if attempt >= self.max_retries:
                    break
                self.sleep_fn(wait_s)
                continue

            if resp.status_code in {500, 502, 503, 504}:
                last_error = MadesClientError(f"HTTP {resp.status_code} del servidor")
                if attempt >= self.max_retries:
                    break
                backoff = min(60.0, 2.0 ** min(attempt + 1, 5))
                self.sleep_fn(backoff)
                continue

            if resp.status_code >= 400:
                snippet = self.redactor.redact(resp.text[:300].strip())
                raise MadesClientError(
                    f"Error HTTP permanente {resp.status_code} en {path}: {snippet}"
                )

            try:
                payload = resp.json()
            except ValueError as exc:
                raise MadesClientError(
                    f"Respuesta no JSON en {path} (HTTP {resp.status_code}): {exc}"
                ) from exc

            rate_headers = {
                k: v
                for k, v in resp.headers.items()
                if k.lower() in {"x-ratelimit-limit", "x-ratelimit-remaining", "retry-after"}
            }
            return payload, rate_headers

        raise MadesClientError(
            self.redactor.redact(
                f"Agotados {self.max_retries} reintentos en {path}: {last_error}"
            )
        )


def atomic_write_text(path: Path, content: str) -> None:
    """Escribe texto de forma atómica mediante archivo temporal + os.replace."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_name(f".{path.name}.tmp.{os.getpid()}")
    tmp_path.write_text(content, encoding="utf-8")
    os.replace(tmp_path, path)


def atomic_write_json(path: Path, data: Any) -> None:
    """Serializa JSON de forma atómica."""
    atomic_write_text(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def atomic_write_bytes(path: Path, data: bytes) -> None:
    """Escribe bytes de forma atómica mediante archivo temporal + os.replace."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_name(f".{path.name}.tmp.{os.getpid()}")
    tmp_path.write_bytes(data)
    os.replace(tmp_path, path)


def extract_next_cursor(payload: dict[str, Any], expected_path: str) -> str | None:
    """Extrae el cursor de la página siguiente validando la estructura de respuesta."""
    links = payload.get("links")
    next_url: str | None = None
    if isinstance(links, dict):
        raw_next = links.get("next")
        if isinstance(raw_next, str) and raw_next.strip():
            next_url = raw_next.strip()
    if not next_url:
        raw_next = payload.get("next_page_url")
        if isinstance(raw_next, str) and raw_next.strip():
            next_url = raw_next.strip()

    if next_url:
        parsed = urlparse(next_url)
        if parsed.path and not parsed.path.endswith(expected_path):
            raise MadesClientError(
                f"Paginación inesperada: links.next apunta a ruta distinta ({parsed.path})."
            )
        cursors = parse_qs(parsed.query).get("cursor")
        if cursors and cursors[0]:
            return cursors[0]
        raise MadesClientError(
            "La respuesta incluye links.next pero no contiene el parámetro 'cursor'."
        )

    for container in (payload, payload.get("meta")):
        if isinstance(container, dict):
            next_cursor = container.get("next_cursor")
            if isinstance(next_cursor, str) and next_cursor.strip():
                return next_cursor.strip()
    return None


def resolve_api_key(
    key_env: str = DEFAULT_KEY_ENV,
    interactive: bool = True,
) -> str:
    """Obtiene la API key desde variable de entorno o entrada oculta sin eco."""
    env_val = os.environ.get(key_env, "").strip()
    if env_val:
        return env_val
    if not interactive or not sys.stdin.isatty():
        raise MadesClientError(
            f"No se encontró la credencial en la variable de entorno {key_env}. "
            f"Exporta {key_env} antes de ejecutar este comando."
        )
    entered = getpass.getpass(
        f"Introduce la clave de API MADES ({key_env}, entrada oculta): "
    ).strip()
    if not entered:
        raise MadesClientError("Clave de API vacía; operación cancelada.")
    return entered


def parse_iso_date(value: str) -> date:
    """Valida y convierte una fecha YYYY-MM-DD."""
    try:
        return date.fromisoformat(value.strip())
    except ValueError as exc:
        raise ValueError(f"Fecha inválida '{value}': se esperaba formato YYYY-MM-DD.") from exc


def split_date_range_into_windows(
    start_date: date,
    end_date: date,
    granularity: str = "year",
    today: date | None = None,
) -> list[tuple[date, date, str]]:
    """Divide [start_date, end_date] en ventanas válidas <= 1 año y no futuras."""
    ref_today = today or datetime.now(PARAGUAY_TZ).date()
    if start_date > end_date:
        raise ValueError(f"Fecha inicial {start_date} posterior a fecha final {end_date}.")
    if end_date > ref_today:
        raise ValueError(
            f"La fecha final {end_date} es futura respecto a la fecha actual en Paraguay ({ref_today}). "
            "La API del MADES rechaza consultas con fechas futuras."
        )

    windows: list[tuple[date, date, str]] = []
    if granularity == "single":
        if (end_date - start_date).days > 365:
            raise ValueError(
                "Una ventana única no puede superar 365 días; usa granularity=year o month."
            )
        label = f"{start_date.isoformat()}_a_{end_date.isoformat()}"
        windows.append((start_date, end_date, label))
        return windows

    if granularity == "year":
        for year in range(start_date.year, end_date.year + 1):
            w_start = max(start_date, date(year, 1, 1))
            w_end = min(end_date, date(year, 12, 31))
            if (w_end - w_start).days > 365:
                # En años bisiestos, 01-01 a 12-31 son 366 días (365 de diferencia).
                # Si alguna regla de API exigiera <365 días estrictos, se ajusta aquí si hiciera falta.
                pass
            label = f"{year}" if w_start == date(year, 1, 1) and w_end == date(year, 12, 31) else f"{year}_{w_start.strftime('%m%d')}_{w_end.strftime('%m%d')}"
            windows.append((w_start, w_end, label))
        return windows

    if granularity == "month":
        cur = date(start_date.year, start_date.month, 1)
        while cur <= end_date:
            if cur.month == 12:
                next_month = date(cur.year + 1, 1, 1)
            else:
                next_month = date(cur.year, cur.month + 1, 1)
            month_end = next_month - timedelta(days=1)
            w_start = max(start_date, cur)
            w_end = min(end_date, month_end)
            label = (
                f"{cur.year}_{cur.month:02d}"
                if w_start == cur and w_end == month_end
                else f"{cur.year}_{cur.month:02d}_{w_start.strftime('%d')}_{w_end.strftime('%d')}"
            )
            windows.append((w_start, w_end, label))
            cur = next_month
        return windows

    raise ValueError(f"Granularidad desconocida: {granularity}")


@dataclass
class HistoricalParquetRecord:
    """Metadata verificada de un archivo Parquet existente en disco."""

    path: Path
    source_kind: str  # "historical_annual" | "historical_pm10_monthly" | "controlled_v2"
    station_id: int
    parameter: str
    year: int
    month: int | None
    row_count: int
    file_size: int
    min_ts: str | None
    max_ts: str | None
    distinct_days: int | None
    coverage_status: str  # "cubierto_local_completo" | "cubierto_local_parcial_o_incierto" | "error_lectura"
    notes: str = ""


def inspect_parquet_summary(path: Path) -> dict[str, Any]:
    """Lee metadatos básicos y rango temporal de un Parquet sin modificarlo."""
    pf = pq.ParquetFile(path)
    meta = pf.metadata
    row_count = meta.num_rows
    file_size = path.stat().st_size

    table = pq.read_table(path)
    df = table.to_pandas()
    ts_series: pd.Series | None = None
    if isinstance(df.index, pd.DatetimeIndex):
        ts_series = pd.Series(df.index)
    elif "date_time" in df.columns:
        ts_series = pd.to_datetime(df["date_time"], errors="coerce")

    min_ts: str | None = None
    max_ts: str | None = None
    distinct_days: int | None = None
    if ts_series is not None and not ts_series.dropna().empty:
        valid_ts = ts_series.dropna()
        min_ts = valid_ts.min().isoformat()
        max_ts = valid_ts.max().isoformat()
        distinct_days = int(valid_ts.dt.date.nunique())

    return {
        "row_count": int(row_count),
        "file_size": int(file_size),
        "columns": list(df.columns),
        "index_name": df.index.name,
        "min_ts": min_ts,
        "max_ts": max_ts,
        "distinct_days": distinct_days,
    }


def classify_historical_completeness(
    year: int,
    month: int | None,
    min_ts: str | None,
    max_ts: str | None,
    distinct_days: int | None,
    row_count: int,
    today: date | None = None,
) -> tuple[str, str]:
    """Distingue cobertura local completa probable de cobertura parcial o incierta.

    Regla conservadora:
    - Si no hay filas o fechas válidas -> parcial/incierto.
    - Si pertenece al año/mes en curso (abierto) -> parcial/incierto.
    - Para un mes cerrado: debe tener al menos 20 días distintos y alcanzar el inicio/fin
      del mes (margen de 3 días).
    - Para un año cerrado: debe abarcar desde enero hasta diciembre (margen de 7 días en
      ambos extremos) y tener >= 300 días distintos; de lo contrario se marca explícitamente
      como parcial o incierto (por ejemplo los archivos de dic-2025 o años truncados).
    """
    ref_today = today or datetime.now(PARAGUAY_TZ).date()
    if row_count <= 0 or not min_ts or not max_ts or distinct_days is None:
        return "cubierto_local_parcial_o_incierto", "Archivo vacío o sin marcas temporales válidas."

    min_d = datetime.fromisoformat(min_ts).date()
    max_d = datetime.fromisoformat(max_ts).date()

    if month is not None:
        m_start = date(year, month, 1)
        m_next = date(year + 1, 1, 1) if month == 12 else date(year, month + 1, 1)
        m_end = m_next - timedelta(days=1)
        if m_end >= ref_today:
            return "cubierto_local_parcial_o_incierto", "Mes en curso o no cerrado."
        if min_d <= m_start + timedelta(days=3) and max_d >= m_end - timedelta(days=3) and distinct_days >= 20:
            return "cubierto_local_completo", "Mes cerrado cubierto en extremos y densidad diaria."
        return (
            "cubierto_local_parcial_o_incierto",
            f"Cobertura parcial del mes ({min_d} a {max_d}, {distinct_days} días distintos).",
        )

    y_start = date(year, 1, 1)
    y_end = date(year, 12, 31)
    if y_end >= ref_today:
        return "cubierto_local_parcial_o_incierto", "Año en curso o no cerrado."
    if min_d <= y_start + timedelta(days=7) and max_d >= y_end - timedelta(days=7) and distinct_days >= 300:
        return "cubierto_local_completo", "Año cerrado cubierto en extremos y >= 300 días."
    return (
        "cubierto_local_parcial_o_incierto",
        f"Cobertura parcial del año ({min_d} a {max_d}, {distinct_days} días distintos).",
    )


def scan_historical_parquets(
    historical_dirs: Iterable[Path],
    today: date | None = None,
) -> list[HistoricalParquetRecord]:
    """Escanea los árboles históricos conocidos y clasifica cada Parquet encontrado."""
    records: list[HistoricalParquetRecord] = []
    for base_dir in historical_dirs:
        if not base_dir.exists():
            continue
        for parquet_path in sorted(base_dir.rglob("*.parquet")):
            parent_match = STATION_DIR_RE.match(parquet_path.parent.name)
            if not parent_match:
                continue
            station_id = int(parent_match.group("id"))
            m_month = MONTHLY_PARQUET_RE.match(parquet_path.name)
            m_year = ANNUAL_PARQUET_RE.match(parquet_path.name)
            if m_month:
                param = m_month.group("param")
                year = int(m_month.group("year"))
                month: int | None = int(m_month.group("month"))
                source_kind = "historical_pm10_monthly"
            elif m_year:
                param = m_year.group("param")
                year = int(m_year.group("year"))
                month = None
                source_kind = "historical_annual"
            else:
                continue

            try:
                info = inspect_parquet_summary(parquet_path)
                status, note = classify_historical_completeness(
                    year=year,
                    month=month,
                    min_ts=info["min_ts"],
                    max_ts=info["max_ts"],
                    distinct_days=info["distinct_days"],
                    row_count=info["row_count"],
                    today=today,
                )
                records.append(
                    HistoricalParquetRecord(
                        path=parquet_path,
                        source_kind=source_kind,
                        station_id=station_id,
                        parameter=param,
                        year=year,
                        month=month,
                        row_count=info["row_count"],
                        file_size=info["file_size"],
                        min_ts=info["min_ts"],
                        max_ts=info["max_ts"],
                        distinct_days=info["distinct_days"],
                        coverage_status=status,
                        notes=note,
                    )
                )
            except Exception as exc:  # noqa: BLE001
                records.append(
                    HistoricalParquetRecord(
                        path=parquet_path,
                        source_kind=source_kind,
                        station_id=station_id,
                        parameter=param,
                        year=year,
                        month=month,
                        row_count=0,
                        file_size=parquet_path.stat().st_size,
                        min_ts=None,
                        max_ts=None,
                        distinct_days=None,
                        coverage_status="error_lectura",
                        notes=str(exc),
                    )
                )
    return records


def build_task_id(
    station_id: int,
    parameter: str,
    date_from: date,
    date_to: date,
) -> str:
    """Construye un identificador determinista de tarea de adquisición."""
    safe_param = re.sub(r"[^A-Za-z0-9_.-]+", "_", parameter)
    return f"st{station_id:02d}__{safe_param}__{date_from.isoformat()}__{date_to.isoformat()}"


def task_dir_for(data_dir: Path, station_id: int, parameter: str, label: str) -> Path:
    """Ruta canónica de una tarea dentro del directorio de adquisición controlada."""
    safe_param = re.sub(r"[^A-Za-z0-9_.-]+", "_", parameter)
    return data_dir / "series" / f"station_{station_id:02d}" / safe_param / label


def load_task_state(task_dir: Path) -> dict[str, Any] | None:
    """Carga state.json de una tarea si existe."""
    state_path = task_dir / "state.json"
    if not state_path.exists():
        return None
    return json.loads(state_path.read_text(encoding="utf-8"))


def rows_to_raw_dataframe(rows: list[dict[str, Any]]) -> pd.DataFrame:
    """Convierte registros JSON crudos en DataFrame sin alterar ni descartar datos.

    Reglas de preservación:
    - No interpola, no convierte unidades, no elimina nulos ni duplicados.
    - Conserva todos los campos recibidos en el JSON de la API.
    - Si existe `date_time`, conserva el texto original en `date_time_raw` y parsea
      `date_time` con su desplazamiento horario cuando sea posible.
    """
    if not rows:
        return pd.DataFrame()
    df = pd.DataFrame(rows)
    if "date_time" in df.columns:
        df["date_time_raw"] = df["date_time"]
        df["date_time"] = pd.to_datetime(df["date_time"], errors="coerce", utc=False)
    return df


def write_raw_parquet_from_pages(
    pages_dir: Path,
    parquet_path: Path,
) -> dict[str, Any]:
    """Reconstruye el Parquet final a partir de todas las páginas crudas guardadas."""
    page_files = sorted(pages_dir.glob("page_*.json.gz"))
    all_rows: list[dict[str, Any]] = []
    for pfile in page_files:
        payload = json.loads(gzip.decompress(pfile.read_bytes()).decode("utf-8"))
        data = payload.get("data", [])
        if isinstance(data, list):
            all_rows.extend(data)

    df = rows_to_raw_dataframe(all_rows)
    table = pa.Table.from_pandas(df, preserve_index=False)
    parquet_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = parquet_path.with_name(f".{parquet_path.name}.tmp.{os.getpid()}")
    pq.write_table(table, tmp_path, compression="snappy")
    os.replace(tmp_path, parquet_path)

    return {
        "pages_count": len(page_files),
        "rows_count": len(all_rows),
        "parquet_path": str(parquet_path),
    }


def _match_historical_for_window(
    station_id: int,
    parameter: str,
    w_start: date,
    w_end: date,
    historical_records: list[HistoricalParquetRecord],
) -> list[HistoricalParquetRecord]:
    """Busca archivos históricos relevantes para una ventana (estación, parámetro, rango)."""
    matches: list[HistoricalParquetRecord] = []
    for rec in historical_records:
        if rec.station_id != station_id or rec.parameter != parameter:
            continue
        if rec.month is None:
            rec_start = date(rec.year, 1, 1)
            rec_end = date(rec.year, 12, 31)
        else:
            rec_start = date(rec.year, rec.month, 1)
            next_m = date(rec.year + 1, 1, 1) if rec.month == 12 else date(rec.year, rec.month + 1, 1)
            rec_end = next_m - timedelta(days=1)
        if not (rec_end < w_start or rec_start > w_end):
            matches.append(rec)
    return matches


def build_acquisition_plan(
    stations: list[int],
    parameters: list[str],
    start_date: date,
    end_date: date,
    granularity: str,
    data_dir: Path,
    historical_dirs: list[Path],
    today: date | None = None,
) -> list[dict[str, Any]]:
    """Genera el plan explícito de tareas cruzando estado local e histórico."""
    windows = split_date_range_into_windows(
        start_date=start_date,
        end_date=end_date,
        granularity=granularity,
        today=today,
    )
    historical_records = scan_historical_parquets(historical_dirs, today=today)
    plan_items: list[dict[str, Any]] = []

    for station_id in stations:
        for param in parameters:
            for w_start, w_end, label in windows:
                tdir = task_dir_for(data_dir, station_id, param, label)
                state = load_task_state(tdir)
                hist_matches = _match_historical_for_window(
                    station_id, param, w_start, w_end, historical_records
                )

                if state and state.get("status") == "completed":
                    local_status = "completado_v2"
                    recommended = "omitir"
                    detail = f"Ya completado en adquisición controlada ({state.get('rows_fetched', 0)} filas)."
                elif state and state.get("status") in {"in_progress", "interrupted", "failed"}:
                    local_status = "en_progreso"
                    recommended = "reanudar"
                    detail = (
                        f"Estado previo '{state.get('status')}' "
                        f"({state.get('pages_fetched', 0)} páginas, {state.get('rows_fetched', 0)} filas)."
                    )
                elif any(m.coverage_status == "cubierto_local_completo" for m in hist_matches):
                    local_status = "cubierto_local_completo"
                    recommended = "omitir"
                    covered_paths = [str(m.path) for m in hist_matches if m.coverage_status == "cubierto_local_completo"]
                    detail = f"Cobertura histórica completa probable: {', '.join(covered_paths)}"
                elif hist_matches:
                    local_status = "cubierto_local_parcial_o_incierto"
                    recommended = "revisar_o_descargar"
                    notes = [f"{m.path.name}: {m.notes}" for m in hist_matches]
                    detail = "Cobertura histórica parcial o incierta: " + "; ".join(notes)
                else:
                    local_status = "pendiente"
                    recommended = "descargar"
                    detail = "Sin cobertura local detectada."

                plan_items.append(
                    {
                        "task_id": build_task_id(station_id, param, w_start, w_end),
                        "station_id": station_id,
                        "parameter": param,
                        "date_from": w_start.isoformat(),
                        "date_to": w_end.isoformat(),
                        "window_label": label,
                        "task_dir": str(tdir),
                        "local_status": local_status,
                        "recommended_action": recommended,
                        "historical_matches": [str(m.path) for m in hist_matches],
                        "detail": detail,
                    }
                )
    return plan_items


def execute_task(
    client: MadesApiClient,
    task: dict[str, Any],
    per_page: int,
    redactor: SecretRedactor,
    force: bool = False,
) -> dict[str, Any]:
    """Ejecuta o reanuda una tarea individual guardando páginas crudas y estado."""
    station_id = int(task["station_id"])
    param = str(task["parameter"])
    date_from = str(task["date_from"])
    date_to = str(task["date_to"])
    label = str(task["window_label"])
    tdir = Path(task["task_dir"])
    pages_dir = tdir / "pages"
    pages_dir.mkdir(parents=True, exist_ok=True)
    state_path = tdir / "state.json"
    parquet_path = tdir / f"{re.sub(r'[^A-Za-z0-9_.-]+', '_', param)}_{label}.parquet"

    existing_state = load_task_state(tdir)
    if existing_state and existing_state.get("status") == "completed" and not force:
        return existing_state

    if existing_state and not force:
        page_index = int(existing_state.get("pages_fetched", 0))
        rows_fetched = int(existing_state.get("rows_fetched", 0))
        next_cursor: str | None = existing_state.get("next_cursor")
        if page_index > 0 and not next_cursor:
            # Si había páginas pero sin next_cursor, ya terminó la paginación: solo falta cerrar Parquet.
            summary = write_raw_parquet_from_pages(pages_dir, parquet_path)
            existing_state.update(
                {
                    "status": "completed",
                    "completed_at": datetime.now(PARAGUAY_TZ).isoformat(),
                    "parquet_path": summary["parquet_path"],
                    "rows_fetched": summary["rows_count"],
                    "last_error": None,
                }
            )
            atomic_write_json(state_path, existing_state)
            return existing_state
    else:
        page_index = 0
        rows_fetched = 0
        next_cursor = None

    endpoint = f"/stations/{station_id}/data"
    state: dict[str, Any] = {
        "task_id": task["task_id"],
        "station_id": station_id,
        "parameter": param,
        "date_from": date_from,
        "date_to": date_to,
        "window_label": label,
        "per_page": per_page,
        "status": "in_progress",
        "started_at": (
            existing_state.get("started_at")
            if existing_state and not force
            else datetime.now(PARAGUAY_TZ).isoformat()
        ),
        "updated_at": datetime.now(PARAGUAY_TZ).isoformat(),
        "pages_fetched": page_index,
        "rows_fetched": rows_fetched,
        "next_cursor": next_cursor,
        "parquet_path": None,
        "last_error": None,
    }
    atomic_write_json(state_path, state)

    try:
        while True:
            page_index += 1
            query_params: dict[str, Any] = {
                "parameter_name": param,
                "date_from": date_from,
                "date_to": date_to,
                "per_page": per_page,
            }
            if next_cursor:
                query_params["cursor"] = next_cursor

            payload, rate_headers = client.get_json(
                endpoint,
                params=query_params,
                is_page_step=True,
                page_index=page_index,
            )
            if not isinstance(payload, dict):
                raise MadesClientError(
                    f"Formato inesperado de respuesta en {endpoint}: se esperaba objeto JSON."
                )

            data_rows = payload.get("data", [])
            if not isinstance(data_rows, list):
                raise MadesClientError(
                    f"Campo 'data' inesperado en {endpoint}: se esperaba lista."
                )

            page_file = pages_dir / f"page_{page_index:05d}.json.gz"
            raw_bytes = gzip.compress(
                json.dumps(payload, ensure_ascii=False).encode("utf-8")
            )
            atomic_write_bytes(page_file, raw_bytes)

            rows_fetched += len(data_rows)
            next_cursor = extract_next_cursor(payload, expected_path=endpoint)

            state.update(
                {
                    "updated_at": datetime.now(PARAGUAY_TZ).isoformat(),
                    "pages_fetched": page_index,
                    "rows_fetched": rows_fetched,
                    "next_cursor": next_cursor,
                    "last_rate_headers": rate_headers,
                    "last_error": None,
                }
            )
            atomic_write_json(state_path, state)

            if not next_cursor:
                break

        summary = write_raw_parquet_from_pages(pages_dir, parquet_path)
        state.update(
            {
                "status": "completed",
                "completed_at": datetime.now(PARAGUAY_TZ).isoformat(),
                "updated_at": datetime.now(PARAGUAY_TZ).isoformat(),
                "parquet_path": summary["parquet_path"],
                "rows_fetched": summary["rows_count"],
                "next_cursor": None,
                "last_error": None,
            }
        )
        atomic_write_json(state_path, state)
        return state

    except MaxCallsReachedError as exc:
        state.update(
            {
                "status": "interrupted",
                "updated_at": datetime.now(PARAGUAY_TZ).isoformat(),
                "last_error": redactor.redact(str(exc)),
            }
        )
        atomic_write_json(state_path, state)
        raise
    except Exception as exc:  # noqa: BLE001
        state.update(
            {
                "status": "failed",
                "updated_at": datetime.now(PARAGUAY_TZ).isoformat(),
                "last_error": redactor.redact(str(exc)),
            }
        )
        atomic_write_json(state_path, state)
        raise


def verify_controlled_or_historical(
    targets: list[Path],
) -> dict[str, Any]:
    """Verifica integridad de Parquet en adquisición controlada y/o históricos."""
    reports: list[dict[str, Any]] = []
    errors = 0

    parquet_files: list[Path] = []
    for target in targets:
        if not target.exists():
            continue
        if target.is_file() and target.suffix == ".parquet":
            parquet_files.append(target)
        elif target.is_dir():
            parquet_files.extend(sorted(target.rglob("*.parquet")))

    for pfile in parquet_files:
        try:
            table = pq.read_table(pfile)
            df = table.to_pandas()
            row_count = len(df)
            if isinstance(df.index, pd.DatetimeIndex):
                ts = pd.Series(df.index)
            elif "date_time" in df.columns:
                ts = pd.to_datetime(df["date_time"], errors="coerce")
            else:
                ts = pd.Series([], dtype="datetime64[ns]")

            null_ts = int(ts.isna().sum()) if len(ts) else 0
            dup_ts = int(ts.dropna().duplicated().sum()) if len(ts) else 0
            monotonic_inc = bool(ts.dropna().is_monotonic_increasing) if len(ts) else True
            monotonic_dec = bool(ts.dropna().is_monotonic_decreasing) if len(ts) else True

            pages_dir = pfile.parent / "pages"
            pages_rows: int | None = None
            pages_match: bool | None = None
            if pages_dir.is_dir():
                total_p_rows = 0
                for gz in sorted(pages_dir.glob("page_*.json.gz")):
                    payload = json.loads(gzip.decompress(gz.read_bytes()).decode("utf-8"))
                    total_p_rows += len(payload.get("data", []))
                pages_rows = total_p_rows
                pages_match = total_p_rows == row_count
                if not pages_match:
                    errors += 1

            reports.append(
                {
                    "path": str(pfile),
                    "ok": (pages_match is not False),
                    "rows": row_count,
                    "columns": list(df.columns),
                    "null_timestamps": null_ts,
                    "duplicate_timestamps": dup_ts,
                    "monotonic": "asc" if monotonic_inc else ("desc" if monotonic_dec else "no_monotono"),
                    "min_ts": ts.dropna().min().isoformat() if not ts.dropna().empty else None,
                    "max_ts": ts.dropna().max().isoformat() if not ts.dropna().empty else None,
                    "pages_rows": pages_rows,
                    "pages_match": pages_match,
                }
            )
        except Exception as exc:  # noqa: BLE001
            errors += 1
            reports.append(
                {
                    "path": str(pfile),
                    "ok": False,
                    "error": str(exc),
                }
            )

    return {
        "files_checked": len(reports),
        "errors": errors,
        "reports": reports,
    }


def _parse_csv_ints(values: list[str]) -> list[int]:
    result: list[int] = []
    for item in values:
        for part in item.split(","):
            part = part.strip()
            if part:
                result.append(int(part))
    return list(dict.fromkeys(result))


def _parse_csv_strs(values: list[str]) -> list[str]:
    result: list[str] = []
    for item in values:
        for part in item.split(","):
            part = part.strip()
            if part:
                result.append(part)
    return list(dict.fromkeys(result))


def _resolve_period_args(args: argparse.Namespace) -> tuple[date, date]:
    if getattr(args, "year", None) is not None:
        year = int(args.year)
        if getattr(args, "month", None) is not None:
            month = int(args.month)
            if not 1 <= month <= 12:
                raise ValueError(f"Mes inválido: {month}")
            start = date(year, month, 1)
            next_m = date(year + 1, 1, 1) if month == 12 else date(year, month + 1, 1)
            end = next_m - timedelta(days=1)
            return start, end
        return date(year, 1, 1), date(year, 12, 31)

    if not getattr(args, "start", None) or not getattr(args, "end", None):
        raise ValueError(
            "Debes especificar el período explícitamente con --start YYYY-MM-DD --end YYYY-MM-DD "
            "o con --year AAAA [--month MM]."
        )
    return parse_iso_date(args.start), parse_iso_date(args.end)


def _build_client_from_args(args: argparse.Namespace, redactor: SecretRedactor) -> MadesApiClient:
    api_key = resolve_api_key(key_env=args.key_env, interactive=not args.non_interactive)
    redactor.add(api_key)
    limiter = RateLimiter(
        delay_seconds=args.delay,
        pause_every=args.pause_every,
        pause_seconds=args.pause_seconds,
        max_requests_per_min=args.max_requests_per_min,
    )
    return MadesApiClient(
        base_url=args.base_url,
        api_key=api_key,
        rate_limiter=limiter,
        redactor=redactor,
        timeout=args.timeout,
        max_retries=args.max_retries,
        max_calls=args.max_calls,
        resolve_ip=args.resolve_ip,
    )


def cmd_stations(args: argparse.Namespace, redactor: SecretRedactor) -> int:
    client = _build_client_from_args(args, redactor)
    path = f"/stations/{args.station}" if args.station is not None else "/stations"
    payload, _ = client.get_json(path)
    if args.save:
        out_path = args.data_dir / "metadata" / (
            f"station_{args.station}.json" if args.station is not None else "stations.json"
        )
        atomic_write_json(out_path, payload)
        print(f"Metadatos guardados en: {out_path}")

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    rows = payload.get("data", payload) if isinstance(payload, dict) else payload
    if isinstance(rows, dict):
        rows = [rows]
    if not isinstance(rows, list):
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    print(f"{'ID':>4}  {'Nombre':<38}  {'Estado':<10}")
    print("-" * 58)
    for st in rows:
        sid = st.get("id", st.get("station_id", "?"))
        name = str(st.get("name", st.get("station_name", "")))[:38]
        status = str(st.get("status", st.get("active", "")))
        print(f"{str(sid):>4}  {name:<38}  {status:<10}")
    return 0


def cmd_parameters(args: argparse.Namespace, redactor: SecretRedactor) -> int:
    client = _build_client_from_args(args, redactor)
    payload, _ = client.get_json("/parameters")
    if args.save:
        out_path = args.data_dir / "metadata" / "parameters.json"
        atomic_write_json(out_path, payload)
        print(f"Metadatos guardados en: {out_path}")

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    rows = payload.get("data", payload) if isinstance(payload, dict) else payload
    if not isinstance(rows, list):
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    print(f"{'Parámetro':<24}  {'Unidad':<12}  {'Descripción'}")
    print("-" * 72)
    for item in rows:
        if isinstance(item, str):
            print(f"{item:<24}  {'':<12}  ")
        elif isinstance(item, dict):
            name = str(item.get("name", item.get("parameter_name", "")))[:24]
            unit = str(item.get("unit", ""))[:12]
            desc = str(item.get("description", item.get("label", "")))
            print(f"{name:<24}  {unit:<12}  {desc}")
    return 0


def cmd_plan(args: argparse.Namespace) -> int:
    stations = _parse_csv_ints(args.stations)
    parameters = _parse_csv_strs(args.parameters)
    start_date, end_date = _resolve_period_args(args)
    historical_dirs = [Path(p) for p in args.historical_dirs]

    plan = build_acquisition_plan(
        stations=stations,
        parameters=parameters,
        start_date=start_date,
        end_date=end_date,
        granularity=args.granularity,
        data_dir=args.data_dir,
        historical_dirs=historical_dirs,
    )

    if args.out:
        atomic_write_json(Path(args.out), plan)
        print(f"Plan guardado en: {args.out}")

    if args.json:
        print(json.dumps(plan, ensure_ascii=False, indent=2))
        return 0

    print(
        f"{'Est':>3}  {'Parámetro':<16}  {'Desde':<10}  {'Hasta':<10}  "
        f"{'Estado local':<33}  {'Acción'}"
    )
    print("-" * 102)
    for item in plan:
        print(
            f"{item['station_id']:>3}  {item['parameter']:<16}  {item['date_from']:<10}  "
            f"{item['date_to']:<10}  {item['local_status']:<33}  {item['recommended_action']}"
        )
    return 0


def cmd_download(args: argparse.Namespace, redactor: SecretRedactor) -> int:
    if args.plan_file:
        plan = json.loads(Path(args.plan_file).read_text(encoding="utf-8"))
    else:
        if not args.stations or not args.parameters:
            raise ValueError(
                "Debes indicar explícitamente --stations y --parameters (o usar --plan-file). "
                "Esta herramienta nunca descarga el catálogo completo por defecto."
            )
        stations = _parse_csv_ints(args.stations)
        parameters = _parse_csv_strs(args.parameters)
        start_date, end_date = _resolve_period_args(args)
        historical_dirs = [Path(p) for p in args.historical_dirs]
        plan = build_acquisition_plan(
            stations=stations,
            parameters=parameters,
            start_date=start_date,
            end_date=end_date,
            granularity=args.granularity,
            data_dir=args.data_dir,
            historical_dirs=historical_dirs,
        )

    tasks_to_run: list[dict[str, Any]] = []
    for item in plan:
        status = item["local_status"]
        if status == "completado_v2" and not args.force:
            print(f"[OMITIDA] {item['task_id']}: ya completada en adquisición controlada.")
            continue
        if status == "cubierto_local_completo" and not args.include_covered and not args.force:
            print(f"[OMITIDA] {item['task_id']}: {item['detail']}")
            continue
        if status == "cubierto_local_parcial_o_incierto" and not args.include_partial and not args.force:
            print(
                f"[OMITIDA-PARCIAL] {item['task_id']}: {item['detail']} "
                "(usa --include-partial para descargarla explícitamente)."
            )
            continue
        tasks_to_run.append(item)

    if args.dry_run:
        print(f"Simulación (--dry-run): {len(tasks_to_run)} tarea(s) serían ejecutadas.")
        for item in tasks_to_run:
            print(f"  - {item['task_id']} ({item['local_status']})")
        return 0

    if not tasks_to_run:
        print("No hay tareas pendientes por ejecutar según los filtros seleccionados.")
        return 0

    client = _build_client_from_args(args, redactor)
    prev_station: int | None = None
    completed = 0
    for idx, task in enumerate(tasks_to_run):
        st_id = int(task["station_id"])
        if prev_station is not None and st_id != prev_station and args.station_pause > 0:
            time.sleep(args.station_pause)
        elif idx > 0 and args.station_pause > 0:
            time.sleep(min(args.station_pause, 1.0))
        prev_station = st_id

        print(f"[EJECUTANDO] {task['task_id']} ({task['date_from']} -> {task['date_to']})...")
        res = execute_task(
            client=client,
            task=task,
            per_page=args.per_page,
            redactor=redactor,
            force=args.force,
        )
        completed += 1
        print(
            f"[OK] {task['task_id']}: {res.get('pages_fetched')} página(s), "
            f"{res.get('rows_fetched')} fila(s) -> {res.get('parquet_path')}"
        )

    print(f"Finalizado: {completed}/{len(tasks_to_run)} tarea(s) completada(s).")
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    states: list[dict[str, Any]] = []
    if args.data_dir.exists():
        for spath in sorted(args.data_dir.rglob("state.json")):
            states.append(json.loads(spath.read_text(encoding="utf-8")))

    hist_records = []
    if args.include_historical:
        hist_records = scan_historical_parquets([Path(p) for p in args.historical_dirs])

    if args.json:
        out = {
            "controlled_tasks": states,
            "historical_count": len(hist_records),
            "historical": [
                {
                    "path": str(r.path),
                    "station_id": r.station_id,
                    "parameter": r.parameter,
                    "year": r.year,
                    "month": r.month,
                    "rows": r.row_count,
                    "coverage_status": r.coverage_status,
                    "notes": r.notes,
                }
                for r in hist_records
            ],
        }
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    print(f"Tareas en adquisición controlada ({args.data_dir}): {len(states)}")
    if states:
        print(f"{'Task ID':<42}  {'Estado':<12}  {'Págs':>5}  {'Filas':>8}  {'Error'}")
        print("-" * 92)
        for st in states:
            err = str(st.get("last_error") or "")[:30]
            print(
                f"{st.get('task_id', '?'):<42}  {st.get('status', '?'):<12}  "
                f"{int(st.get('pages_fetched', 0)):>5}  {int(st.get('rows_fetched', 0)):>8}  {err}"
            )

    if args.include_historical:
        complete_n = sum(1 for r in hist_records if r.coverage_status == "cubierto_local_completo")
        partial_n = sum(
            1 for r in hist_records if r.coverage_status == "cubierto_local_parcial_o_incierto"
        )
        err_n = sum(1 for r in hist_records if r.coverage_status == "error_lectura")
        print(
            f"\nHistóricos detectados: {len(hist_records)} archivos "
            f"(completos probables: {complete_n}, parciales/inciertos: {partial_n}, errores: {err_n})"
        )
    return 0


def cmd_resume(args: argparse.Namespace, redactor: SecretRedactor) -> int:
    if not args.data_dir.exists():
        print(f"El directorio {args.data_dir} no existe aún; no hay tareas por reanudar.")
        return 0

    candidates: list[dict[str, Any]] = []
    for spath in sorted(args.data_dir.rglob("state.json")):
        st = json.loads(spath.read_text(encoding="utf-8"))
        if st.get("status") in {"in_progress", "interrupted", "failed"}:
            if args.task_id and st.get("task_id") != args.task_id:
                continue
            st["task_dir"] = str(spath.parent)
            candidates.append(st)

    if not candidates:
        print("No se encontraron tareas interrumpidas o fallidas para reanudar.")
        return 0

    if args.dry_run:
        print(f"Simulación (--dry-run): {len(candidates)} tarea(s) serían reanudadas:")
        for c in candidates:
            print(
                f"  - {c['task_id']} (estado={c['status']}, páginas={c.get('pages_fetched', 0)})"
            )
        return 0

    client = _build_client_from_args(args, redactor)
    for task in candidates:
        print(
            f"[REANUDANDO] {task['task_id']} desde página {int(task.get('pages_fetched', 0)) + 1}..."
        )
        res = execute_task(
            client=client,
            task=task,
            per_page=int(task.get("per_page", args.per_page)),
            redactor=redactor,
            force=False,
        )
        print(
            f"[OK] {task['task_id']}: {res.get('pages_fetched')} página(s), "
            f"{res.get('rows_fetched')} fila(s) -> {res.get('parquet_path')}"
        )
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    targets: list[Path] = []
    if args.paths:
        targets.extend(Path(p) for p in args.paths)
    else:
        if args.data_dir.exists():
            targets.append(args.data_dir)
        if args.include_historical:
            targets.extend(Path(p) for p in args.historical_dirs)

    summary = verify_controlled_or_historical(targets)
    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 1 if summary["errors"] else 0

    print(
        f"Archivos verificados: {summary['files_checked']} | Errores: {summary['errors']}"
    )
    for rep in summary["reports"]:
        if not rep.get("ok"):
            print(f"[ERROR] {rep['path']}: {rep.get('error', 'desajuste páginas/parquet')}")
        else:
            pages_info = (
                f", match_páginas={rep['pages_match']}"
                if rep["pages_rows"] is not None
                else ""
            )
            print(
                f"[OK] {rep['path']} | filas={rep['rows']} | "
                f"rango={rep['min_ts']}..{rep['max_ts']} | "
                f"dup_ts={rep['duplicate_timestamps']} | null_ts={rep['null_timestamps']}{pages_info}"
            )
    return 1 if summary["errors"] else 0


def _add_api_flags(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--base-url",
        default=DEFAULT_BASE_URL,
        help=f"URL base de la API MADES (por defecto: {DEFAULT_BASE_URL}).",
    )
    parser.add_argument(
        "--key-env",
        default=DEFAULT_KEY_ENV,
        help=f"Nombre de la variable de entorno con la API key (por defecto: {DEFAULT_KEY_ENV}).",
    )
    parser.add_argument(
        "--non-interactive",
        action="store_true",
        help="No solicitar la clave interactivamente si falta la variable de entorno.",
    )
    parser.add_argument(
        "--resolve-ip",
        default=None,
        help=(
            "IP explícita opcional (ej. 181.1.153.109) para contingencia DNS manteniendo "
            "verificación TLS y SNI contra el dominio oficial."
        ),
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=DEFAULT_DELAY_SECONDS,
        help=f"Pausa base en segundos entre páginas (por defecto: {DEFAULT_DELAY_SECONDS}).",
    )
    parser.add_argument(
        "--pause-every",
        type=int,
        default=DEFAULT_PAUSE_EVERY,
        help=f"Cada cuántas páginas insertar pausa adicional (por defecto: {DEFAULT_PAUSE_EVERY}).",
    )
    parser.add_argument(
        "--pause-seconds",
        type=float,
        default=DEFAULT_PAUSE_SECONDS,
        help=f"Duración de la pausa adicional en segundos (por defecto: {DEFAULT_PAUSE_SECONDS}).",
    )
    parser.add_argument(
        "--station-pause",
        type=float,
        default=DEFAULT_STATION_PAUSE_SECONDS,
        help=f"Pausa entre estaciones o tareas en segundos (por defecto: {DEFAULT_STATION_PAUSE_SECONDS}).",
    )
    parser.add_argument(
        "--max-requests-per-min",
        type=int,
        default=DEFAULT_MAX_REQUESTS_PER_MIN,
        help=f"Límite de ventana móvil por minuto <= 60 (por defecto: {DEFAULT_MAX_REQUESTS_PER_MIN}).",
    )
    parser.add_argument(
        "--max-retries",
        type=int,
        default=DEFAULT_MAX_RETRIES,
        help=f"Reintentos máximos ante errores transitorios o 429 (por defecto: {DEFAULT_MAX_RETRIES}).",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_TIMEOUT_SECONDS,
        help=f"Timeout HTTP por petición en segundos (por defecto: {DEFAULT_TIMEOUT_SECONDS}).",
    )
    parser.add_argument(
        "--max-calls",
        type=int,
        default=None,
        help="Límite duro de peticiones HTTP para pruebas acotadas.",
    )


def _add_storage_flags(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=DEFAULT_DATA_DIR,
        help=f"Directorio de trabajo para adquisición controlada (por defecto: {DEFAULT_DATA_DIR}).",
    )
    parser.add_argument(
        "--historical-dirs",
        nargs="*",
        default=[str(DEFAULT_HISTORICAL_ANNUAL_DIR), str(DEFAULT_HISTORICAL_PM10_DIR)],
        help="Directorios históricos de solo lectura a inspeccionar.",
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mades_download.py",
        description=(
            "Adquisición controlada, reanudable y auditable de datos observacionales "
            "de calidad del aire del MADES."
        ),
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_st = sub.add_parser("stations", help="Consultar estaciones disponibles en la API.")
    p_st.add_argument("--station", type=int, default=None, help="ID puntual de estación.")
    p_st.add_argument("--save", action="store_true", help="Guardar JSON en data-dir/metadata.")
    p_st.add_argument("--json", action="store_true", help="Imprimir respuesta JSON cruda.")
    _add_storage_flags(p_st)
    _add_api_flags(p_st)

    p_pa = sub.add_parser("parameters", help="Consultar parámetros disponibles en la API.")
    p_pa.add_argument("--save", action="store_true", help="Guardar JSON en data-dir/metadata.")
    p_pa.add_argument("--json", action="store_true", help="Imprimir respuesta JSON cruda.")
    _add_storage_flags(p_pa)
    _add_api_flags(p_pa)

    p_pl = sub.add_parser(
        "plan",
        help="Planificar adquisiciones y detectar cobertura en los Parquet históricos.",
    )
    p_pl.add_argument("--stations", nargs="+", required=True, help="IDs de estación (ej. 1 2 o 1,2).")
    p_pl.add_argument("--parameters", nargs="+", required=True, help="Parámetros (ej. pm25 pm10).")
    p_pl.add_argument("--start", default=None, help="Fecha inicial YYYY-MM-DD.")
    p_pl.add_argument("--end", default=None, help="Fecha final YYYY-MM-DD.")
    p_pl.add_argument("--year", type=int, default=None, help="Año completo (alternativa a start/end).")
    p_pl.add_argument("--month", type=int, default=None, help="Mes 1..12 junto con --year.")
    p_pl.add_argument(
        "--granularity",
        choices=["year", "month", "single"],
        default="year",
        help="Partición temporal de tareas (por defecto: year).",
    )
    p_pl.add_argument("--out", default=None, help="Guardar plan en archivo JSON.")
    p_pl.add_argument("--json", action="store_true", help="Imprimir plan en formato JSON.")
    _add_storage_flags(p_pl)

    p_dl = sub.add_parser(
        "download",
        help="Descargar series seleccionadas preservando datos crudos y estado por cursor.",
    )
    p_dl.add_argument("--plan-file", default=None, help="Archivo JSON generado por 'plan'.")
    p_dl.add_argument("--stations", nargs="+", default=None, help="IDs de estación explícitos.")
    p_dl.add_argument("--parameters", nargs="+", default=None, help="Parámetros explícitos.")
    p_dl.add_argument("--start", default=None, help="Fecha inicial YYYY-MM-DD.")
    p_dl.add_argument("--end", default=None, help="Fecha final YYYY-MM-DD.")
    p_dl.add_argument("--year", type=int, default=None, help="Año completo.")
    p_dl.add_argument("--month", type=int, default=None, help="Mes 1..12 junto con --year.")
    p_dl.add_argument(
        "--granularity",
        choices=["year", "month", "single"],
        default="year",
        help="Partición temporal de tareas (por defecto: year).",
    )
    p_dl.add_argument(
        "--per-page",
        type=int,
        default=DEFAULT_PER_PAGE,
        help=f"Registros por página 1..100 (por defecto: {DEFAULT_PER_PAGE}).",
    )
    p_dl.add_argument(
        "--include-covered",
        action="store_true",
        help="Descargar incluso ventanas con cobertura histórica completa probable.",
    )
    p_dl.add_argument(
        "--include-partial",
        action="store_true",
        help="Descargar ventanas con cobertura histórica parcial o incierta.",
    )
    p_dl.add_argument(
        "--force",
        action="store_true",
        help="Re-descargar desde la página 1 aunque exista una tarea completada.",
    )
    p_dl.add_argument(
        "--dry-run",
        action="store_true",
        help="Mostrar qué tareas se ejecutarían sin realizar peticiones HTTP.",
    )
    _add_storage_flags(p_dl)
    _add_api_flags(p_dl)

    p_ss = sub.add_parser("status", help="Consultar el estado de adquisiciones e históricos.")
    p_ss.add_argument(
        "--include-historical",
        action="store_true",
        help="Incluir resumen de archivos Parquet históricos.",
    )
    p_ss.add_argument("--json", action="store_true", help="Imprimir estado en JSON.")
    _add_storage_flags(p_ss)

    p_rs = sub.add_parser("resume", help="Reanudar adquisiciones interrumpidas o fallidas.")
    p_rs.add_argument("--task-id", default=None, help="Reanudar únicamente un task_id específico.")
    p_rs.add_argument("--per-page", type=int, default=DEFAULT_PER_PAGE, help="Registros por página.")
    p_rs.add_argument("--dry-run", action="store_true", help="Listar tareas reanudables sin llamar a la API.")
    _add_storage_flags(p_rs)
    _add_api_flags(p_rs)

    p_vf = sub.add_parser("verify", help="Verificar integridad de archivos Parquet descargados.")
    p_vf.add_argument("paths", nargs="*", help="Rutas específicas opcionales a verificar.")
    p_vf.add_argument(
        "--include-historical",
        action="store_true",
        help="Incluir los directorios históricos si no se pasan rutas explícitas.",
    )
    p_vf.add_argument("--json", action="store_true", help="Imprimir reporte en JSON.")
    _add_storage_flags(p_vf)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    redactor = SecretRedactor()

    try:
        if args.command == "stations":
            return cmd_stations(args, redactor)
        if args.command == "parameters":
            return cmd_parameters(args, redactor)
        if args.command == "plan":
            return cmd_plan(args)
        if args.command == "download":
            return cmd_download(args, redactor)
        if args.command == "status":
            return cmd_status(args)
        if args.command == "resume":
            return cmd_resume(args, redactor)
        if args.command == "verify":
            return cmd_verify(args)
        parser.error(f"Subcomando no reconocido: {args.command}")
        return 2
    except (MadesClientError, MaxCallsReachedError, ValueError) as exc:
        print(f"Error: {redactor.redact(str(exc))}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
