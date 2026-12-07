#!/usr/bin/env python3
"""Pruebas unitarias y de integración local para mades_download.py."""

from __future__ import annotations

from datetime import date, timedelta
import gzip
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import io
import json
import os
from pathlib import Path
import tempfile
import threading
import unittest
from urllib.parse import parse_qs, urlparse

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

import mades_download as md


class FakeClock:
    """Reloj determinista para probar el limitador de frecuencia sin esperas reales."""

    def __init__(self) -> None:
        self.now = 1000.0
        self.sleeps: list[float] = []

    def monotonic(self) -> float:
        return self.now

    def sleep(self, seconds: float) -> None:
        self.sleeps.append(seconds)
        self.now += seconds


class MockMadesHandler(BaseHTTPRequestHandler):
    """Servidor HTTP local que reproduce las peculiaridades de la API del MADES."""

    protocol_version = "HTTP/1.1"

    def log_message(self, format: str, *args: object) -> None:
        return

    def _send_json(self, code: int, payload: object, headers: dict[str, str] | None = None) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        if headers:
            for k, v in headers.items():
                self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        server = self.server
        api_key = self.headers.get("X-Api-Key")
        parsed = urlparse(self.path)
        qs = parse_qs(parsed.query)
        server.requests_log.append(
            {
                "path": parsed.path,
                "query": qs,
                "api_key": api_key,
            }
        )

        if api_key != server.expected_key:
            self._send_json(401, {"error": f"unauthorized key={api_key}"})
            return

        if server.transient_429_once:
            server.transient_429_once = False
            self._send_json(429, {"error": "rate limit"}, headers={"Retry-After": "0.01"})
            return

        if parsed.path == "/api/v1/stations":
            self._send_json(
                200,
                {
                    "data": [
                        {"id": 1, "name": "FIUNA", "status": "active"},
                        {"id": 2, "name": "MADES Central", "status": "active"},
                    ]
                },
            )
            return

        if parsed.path == "/api/v1/parameters":
            self._send_json(
                200,
                {
                    "data": [
                        {"name": "pm25", "unit": "ug/m3", "description": "Material particulado 2.5"},
                        {"name": "pm10", "unit": "ug/m3", "description": "Material particulado 10"},
                    ]
                },
            )
            return

        if parsed.path == "/api/v1/stations/1/data":
            cursor = qs.get("cursor", [None])[0]
            if cursor is None:
                # Página 1: devuelve links.next SIN filtros originales (comportamiento real MADES).
                self._send_json(
                    200,
                    {
                        "data": [
                            {
                                "date_time": "2024-05-02T01:00:00-03:00",
                                "parameter_name": "pm25",
                                "parameter_value": 12.5,
                                "unit": "ug/m3",
                            },
                            {
                                "date_time": "2024-05-02T00:00:00-03:00",
                                "parameter_name": "pm25",
                                "parameter_value": None,
                                "unit": "ug/m3",
                            },
                        ],
                        "links": {"next": "https://calidadaire.mades.gov.py/api/v1/stations/1/data?cursor=cur_p2"},
                    },
                    headers={"X-RateLimit-Limit": "60", "X-RateLimit-Remaining": "59"},
                )
                return

            if cursor == "cur_p2":
                # Incluye timestamp duplicado a propósito para verificar preservación cruda.
                self._send_json(
                    200,
                    {
                        "data": [
                            {
                                "date_time": "2024-05-01T23:00:00-03:00",
                                "parameter_name": "pm25",
                                "parameter_value": 18.0,
                                "unit": "ug/m3",
                            },
                            {
                                "date_time": "2024-05-01T23:00:00-03:00",
                                "parameter_name": "pm25",
                                "parameter_value": 19.2,
                                "unit": "ug/m3",
                            },
                        ],
                        "links": {"next": None},
                    },
                    headers={"X-RateLimit-Limit": "60", "X-RateLimit-Remaining": "58"},
                )
                return

        self._send_json(404, {"error": f"not found: {parsed.path}"})


class MadesDownloadTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmpdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tmpdir.name)
        self.data_dir = self.root / "controlled"
        self.hist_annual = self.root / "hist_annual"
        self.hist_pm10 = self.root / "hist_pm10"
        self.hist_annual.mkdir(parents=True)
        self.hist_pm10.mkdir(parents=True)

        self.secret_key = "SUPER_SECRET_TEST_KEY_98765"
        self.old_env = os.environ.get("MADES_API_KEY")
        os.environ["MADES_API_KEY"] = self.secret_key

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), MockMadesHandler)
        self.server.expected_key = self.secret_key
        self.server.requests_log = []
        self.server.transient_429_once = False
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.base_url = f"http://127.0.0.1:{self.server.server_port}/api/v1"

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        if self.old_env is None:
            os.environ.pop("MADES_API_KEY", None)
        else:
            os.environ["MADES_API_KEY"] = self.old_env
        self.tmpdir.cleanup()

    def _create_parquet(self, path: Path, start_date: str, periods: int, col: str = "pm25") -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        idx = pd.date_range(start_date, periods=periods, freq="h", tz="-03:00")
        idx.name = "date_time"
        df = pd.DataFrame({col: [float(i) for i in range(periods)]}, index=idx)
        pq.write_table(pa.Table.from_pandas(df), path)

    def test_requires_explicit_selection_no_full_catalog(self) -> None:
        with self.assertRaises(SystemExit) as ctx:
            md.main(["plan"])
        self.assertNotEqual(ctx.exception.code, 0)

        self.assertEqual(md.main(["download"]), 1)
        code = md.main(["download", "--start", "2024-05-01", "--end", "2024-05-02"])
        self.assertEqual(code, 1)

    def test_future_date_rejected(self) -> None:
        tomorrow = (date.today() + timedelta(days=2)).isoformat()
        with self.assertRaises(ValueError):
            md.split_date_range_into_windows(
                date.today(),
                date.fromisoformat(tomorrow),
                today=date.today(),
            )

    def test_rate_limiter_pacing_and_window(self) -> None:
        clock = FakeClock()
        limiter = md.RateLimiter(
            delay_seconds=1.1,
            pause_every=3,
            pause_seconds=10.0,
            max_requests_per_min=5,
            sleep_fn=clock.sleep,
            monotonic_fn=clock.monotonic,
        )
        for p in range(1, 7):
            limiter.wait_for_slot(is_page_step=True, page_index=p)
        # Página 2,3,4,5,6 -> delay 1.1; página 4 (después de 3 páginas) -> +10.0; límite 5/min activa espera adicional.
        self.assertIn(1.1, clock.sleeps)
        self.assertIn(10.0, clock.sleeps)
        self.assertGreater(sum(clock.sleeps), 50.0)

    def test_stations_and_parameters_cli_and_metadata_save(self) -> None:
        code_s = md.main(
            [
                "stations",
                "--base-url",
                self.base_url,
                "--data-dir",
                str(self.data_dir),
                "--delay",
                "0",
                "--save",
                "--non-interactive",
            ]
        )
        code_p = md.main(
            [
                "parameters",
                "--base-url",
                self.base_url,
                "--data-dir",
                str(self.data_dir),
                "--delay",
                "0",
                "--save",
                "--non-interactive",
            ]
        )
        self.assertEqual(code_s, 0)
        self.assertEqual(code_p, 0)
        self.assertTrue((self.data_dir / "metadata" / "stations.json").exists())
        self.assertTrue((self.data_dir / "metadata" / "parameters.json").exists())

    def test_pagination_preserves_filters_raw_data_and_resume(self) -> None:
        self.server.transient_429_once = True

        # Paso 1: descarga acotada con --max-calls 2 (1 intento 429 + página 1; interrumpe antes de página 2).
        code_1 = md.main(
            [
                "download",
                "--base-url",
                self.base_url,
                "--data-dir",
                str(self.data_dir),
                "--historical-dirs",
                str(self.hist_annual),
                str(self.hist_pm10),
                "--stations",
                "1",
                "--parameters",
                "pm25",
                "--start",
                "2024-05-01",
                "--end",
                "2024-05-02",
                "--granularity",
                "single",
                "--delay",
                "0",
                "--station-pause",
                "0",
                "--max-calls",
                "2",
                "--non-interactive",
            ]
        )
        self.assertEqual(code_1, 1)

        task_dir = self.data_dir / "series" / "station_01" / "pm25" / "2024-05-01_a_2024-05-02"
        state_1 = json.loads((task_dir / "state.json").read_text(encoding="utf-8"))
        self.assertEqual(state_1["status"], "interrupted")
        self.assertEqual(state_1["pages_fetched"], 1)
        self.assertEqual(state_1["next_cursor"], "cur_p2")
        # Nunca debe existir un Parquet truncado mientras la tarea está interrumpida.
        self.assertEqual(list(task_dir.glob("*.parquet")), [])

        # Paso 2: reanudar desde cur_p2 sin volver a pedir página 1.
        calls_before_resume = len(self.server.requests_log)
        code_2 = md.main(
            [
                "resume",
                "--base-url",
                self.base_url,
                "--data-dir",
                str(self.data_dir),
                "--delay",
                "0",
                "--non-interactive",
            ]
        )
        self.assertEqual(code_2, 0)
        resumed_reqs = self.server.requests_log[calls_before_resume:]
        self.assertEqual(len(resumed_reqs), 1)
        q = resumed_reqs[0]["query"]
        # Verifica que reenvía los filtros originales junto con el cursor.
        self.assertEqual(q.get("cursor"), ["cur_p2"])
        self.assertEqual(q.get("parameter_name"), ["pm25"])
        self.assertEqual(q.get("date_from"), ["2024-05-01"])
        self.assertEqual(q.get("date_to"), ["2024-05-02"])
        self.assertEqual(q.get("per_page"), ["100"])

        # Verifica estado completado y preservación cruda (4 filas: incluye nulo y timestamp duplicado).
        state_2 = json.loads((task_dir / "state.json").read_text(encoding="utf-8"))
        self.assertEqual(state_2["status"], "completed")
        self.assertEqual(state_2["rows_fetched"], 4)
        parquet_path = Path(state_2["parquet_path"])
        df = pd.read_parquet(parquet_path)
        self.assertEqual(len(df), 4)
        self.assertEqual(int(df["parameter_value"].isna().sum()), 1)
        self.assertIn("date_time_raw", df.columns)
        self.assertIn("unit", df.columns)

        # Verifica comando verify.
        code_v = md.main(["verify", "--data-dir", str(self.data_dir)])
        self.assertEqual(code_v, 0)

    def test_historical_200_recognition_complete_vs_partial(self) -> None:
        # Año completo cerrado 2023 (8760 h) -> cubierto_local_completo
        self._create_parquet(
            self.hist_annual / "1" / "pm25_2023.parquet",
            "2023-01-01 00:00:00",
            8760,
            col="pm25",
        )
        # Año 2024 truncado (solo 100 horas de enero) -> cubierto_local_parcial_o_incierto
        self._create_parquet(
            self.hist_annual / "1" / "pm25_2024.parquet",
            "2024-01-01 00:00:00",
            100,
            col="pm25",
        )
        # PM10 mensual de febrero 2026 completo (672 h) -> cubierto_local_completo
        self._create_parquet(
            self.hist_pm10 / "station_01" / "pm10_2026_02.parquet",
            "2026-02-01 00:00:00",
            672,
            col="pm10",
        )

        plan_pm25 = md.build_acquisition_plan(
            stations=[1],
            parameters=["pm25"],
            start_date=date(2023, 1, 1),
            end_date=date(2024, 12, 31),
            granularity="year",
            data_dir=self.data_dir,
            historical_dirs=[self.hist_annual, self.hist_pm10],
            today=date(2026, 6, 1),
        )
        by_year = {p["window_label"]: p for p in plan_pm25}
        self.assertEqual(by_year["2023"]["local_status"], "cubierto_local_completo")
        self.assertEqual(by_year["2023"]["recommended_action"], "omitir")
        self.assertEqual(by_year["2024"]["local_status"], "cubierto_local_parcial_o_incierto")
        self.assertEqual(by_year["2024"]["recommended_action"], "revisar_o_descargar")

        plan_pm10 = md.build_acquisition_plan(
            stations=[1],
            parameters=["pm10"],
            start_date=date(2026, 2, 1),
            end_date=date(2026, 2, 28),
            granularity="month",
            data_dir=self.data_dir,
            historical_dirs=[self.hist_annual, self.hist_pm10],
            today=date(2026, 6, 1),
        )
        self.assertEqual(plan_pm10[0]["local_status"], "cubierto_local_completo")

    def test_secret_is_never_leaked_in_errors_or_state(self) -> None:
        os.environ["MADES_API_KEY"] = "WRONG_SECRET_XYZ"
        stderr_buf = io.StringIO()
        old_stderr = os.sys.stderr
        try:
            os.sys.stderr = stderr_buf
            code = md.main(
                [
                    "stations",
                    "--base-url",
                    self.base_url,
                    "--delay",
                    "0",
                    "--non-interactive",
                ]
            )
        finally:
            os.sys.stderr = old_stderr
        self.assertEqual(code, 1)
        err_text = stderr_buf.getvalue()
        self.assertNotIn("WRONG_SECRET_XYZ", err_text)
        self.assertIn("[REDACTED]", err_text)


if __name__ == "__main__":
    unittest.main()
