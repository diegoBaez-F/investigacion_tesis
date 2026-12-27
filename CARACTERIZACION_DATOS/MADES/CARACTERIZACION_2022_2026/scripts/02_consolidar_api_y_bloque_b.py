#!/usr/bin/env python3
"""Bloque B: Consolidacion auditable sin duplicados del panel API MADES (historico + adquisicion controlada, 2023-2026)
y diagnostico de cobertura, integridad, cadencia, anomalias instrumentales y distribuciones de PM2.5 (P1).

Mantiene el panel API estrictamente separado de los libros XLS 2021-2023 y distingue tecnologia y polo geografico.
"""
from __future__ import annotations

import glob
import os
from pathlib import Path
import numpy as np
import pandas as pd
import pyarrow.parquet as pq

HIST_RAW_DIR = Path("/home/dbaez/tesis/data/mades/raw")
HIST_PM10_DIR = Path("/home/dbaez/pm25_ml_experiment/01_data_raw/mades/pm10")
CTRL_DIR = Path("/home/dbaez/tesis/data/mades/adquisicion_controlada/series")
OUT_DIR = Path(__file__).resolve().parents[1]
TAB_DIR = OUT_DIR / "tablas"
CACHE_DIR = Path(os.environ.get(
    "MADES_PRODUCT_DIR", "/home/dbaez/tesis/data/mades/productos_temporales/utc_declarado_20261226",
))

STATIONS = {
    1: ("Parque Guasú (ref.)", "Thermo Fisher", "Asunción/Central", -25.265044, -57.546559),
    2: ("Costanera de Asunción", "Oizom", "Asunción/Central", -25.272770, -57.611011),
    3: ("Villa Elisa", "Oizom", "Asunción/Central", -25.376899, -57.584752),
    4: ("Campus UNA (hist.)", "Oizom", "Asunción/Central", -25.333600, -57.513900),
    5: ("Itaipú Km 3,5 (CDE)", "Oizom", "Alto Paraná", -25.510050, -54.632652),
    6: ("Itaipú Piscicultura", "Oizom", "Alto Paraná", -25.442667, -54.628304),
    7: ("Itaipú Tati Yupi", "Oizom", "Alto Paraná", -25.367102, -54.579906),
    8: ("FIUNA (Kunak)", "Kunak AirPro", "Asunción/Central", -25.333739, -57.514110),
    9: ("Costanera Norte (Kunak)", "Kunak AirPro", "Asunción/Central", -25.277254, -57.622174),
    10: ("Parque Guasú (Kunak)", "Kunak AirPro", "Asunción/Central", -25.264727, -57.545960),
}

# Canonical scientific variable mapping (preserving exact raw alias in traceability)
VAR_CANON = {
    "pm1": "pm1",
    "pm25": "pm25",
    "pm10": "pm10",
    "co": "co",
    "no": "no",
    "no2": "no2",
    "o3": "o3",
    "so2": "so2",
    "nox": "nox",
    "temperature": "temperature",
    "relative_humidity": "relative_humidity",
    "pressure": "pressure",
    "barometic_pressure": "pressure",
    "wind_speed": "wind_speed",
    "wind_direction": "wind_direction",
    "wind_speed_max": "wind_speed_max",
    "rain": "rain",
    "rainfall": "rain",
}


def declared_utc(values) -> pd.DatetimeIndex:
    """Convierte marcas con offset explícito sin cambiar el instante declarado."""
    index = pd.DatetimeIndex(values)
    if index.tz is None:
        raise ValueError("El índice histórico carece de zona horaria")
    return index.tz_convert("UTC")


def load_hist_pair(st_id: int, raw_vars: list[str]) -> pd.DataFrame:
    frames = []
    # 1. /home/dbaez/tesis/data/mades/raw/{st_id}/*.parquet
    st_dir = HIST_RAW_DIR / str(st_id)
    if st_dir.is_dir():
        for pf in sorted(st_dir.glob("*.parquet")):
            stem_var = pf.stem.rsplit("_", 1)[0]
            if stem_var not in raw_vars:
                continue
            df = pd.read_parquet(pf)
            col = df.columns[0]
            ts_idx = declared_utc(df.index)
            s = pd.DataFrame(
                {
                    "ts_utc": ts_idx,
                    "val": pd.to_numeric(df[col], errors="coerce").astype("float64"),
                    "src": "hist",
                    "raw_var": col,
                    "archivo": str(pf),
                    "fila": np.arange(len(df)),
                }
            )
            frames.append(s)
    # 2. /home/dbaez/pm25_ml_experiment/01_data_raw/mades/pm10/station_{st_id:02d}/*.parquet
    if "pm10" in raw_vars:
        pm10_dir = HIST_PM10_DIR / f"station_{st_id:02d}"
        if pm10_dir.is_dir():
            for pf in sorted(pm10_dir.glob("*.parquet")):
                df = pd.read_parquet(pf)
                if "date_time" in df.columns and "parameter_value" in df.columns:
                    ts = declared_utc(df["date_time"])
                    val = pd.to_numeric(df["parameter_value"], errors="coerce").astype("float64")
                elif "date_time" in df.columns:
                    col = [c for c in df.columns if c != "date_time"][0]
                    ts = declared_utc(df["date_time"])
                    val = pd.to_numeric(df[col], errors="coerce").astype("float64")
                else:
                    col = df.columns[0]
                    ts = declared_utc(df.index)
                    val = pd.to_numeric(df[col], errors="coerce").astype("float64")
                frames.append(pd.DataFrame({"ts_utc": ts, "val": val, "src": "hist_pm10", "raw_var": "pm10",
                                            "archivo": str(pf), "fila": np.arange(len(df))}))
    if not frames:
        return pd.DataFrame(columns=["ts_utc", "val", "src", "raw_var"])
    return pd.concat(frames, ignore_index=True)


def load_ctrl_pair(st_id: int, raw_vars: list[str]) -> pd.DataFrame:
    frames = []
    st_dir = CTRL_DIR / f"station_{st_id:02d}"
    for rv in raw_vars:
        vdir = st_dir / rv
        if not vdir.is_dir():
            continue
        for pf in sorted(vdir.glob("*/*.parquet")):
            meta = pq.read_metadata(pf)
            if meta.num_rows == 0:
                continue
            df = pd.read_parquet(pf, columns=["date_time_raw", "parameter_value"])
            original = df["date_time_raw"]
            if not original.dropna().str.contains(r"(?:Z|[+-]\d{2}:\d{2})$", regex=True).all():
                raise ValueError(f"Marcas sin offset explícito en {pf}")
            ts = pd.to_datetime(original, format="mixed", utc=True, errors="raise")
            s = pd.DataFrame(
                {
                    "ts_utc": ts,
                    "val": pd.to_numeric(df["parameter_value"], errors="coerce").astype("float64"),
                    "src": "ctrl",
                    "raw_var": rv,
                    "archivo": str(pf),
                    "fila": np.arange(len(df)),
                }
            )
            frames.append(s)
    if not frames:
        return pd.DataFrame(columns=["ts_utc", "val", "src", "raw_var"])
    return pd.concat(frames, ignore_index=True)


def flatline_hourly(vals: np.ndarray, min_len: int = 12) -> tuple[int, int, int]:
    """Return (n_runs_ge_min, max_run_len, n_zero_runs_ge_min)."""
    n_runs = 0
    n_zero_runs = 0
    max_run = 0
    cur = 0
    prev = np.nan
    for v in vals:
        if np.isnan(v):
            if cur >= min_len:
                n_runs += 1
                if prev == 0.0:
                    n_zero_runs += 1
            if cur > max_run:
                max_run = cur
            cur = 0
            prev = np.nan
        elif cur > 0 and v == prev:
            cur += 1
        else:
            if cur >= min_len:
                n_runs += 1
                if prev == 0.0:
                    n_zero_runs += 1
            if cur > max_run:
                max_run = cur
            cur = 1
            prev = v
    if cur >= min_len:
        n_runs += 1
        if prev == 0.0:
            n_zero_runs += 1
    if cur > max_run:
        max_run = cur
    return n_runs, max_run, n_zero_runs


def max_gap_hours(ts_index: pd.DatetimeIndex) -> int:
    if len(ts_index) < 2:
        return 0
    diffs = np.diff(ts_index.view("int64")) // (3600 * 10**9)
    max_d = int(diffs.max())
    return max(0, max_d - 1)


def main() -> None:
    TAB_DIR.mkdir(parents=True, exist_ok=True)
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    # Reverse map canonical -> raw_vars
    canon_to_raws: dict[str, list[str]] = {}
    for rv, cv in VAR_CANON.items():
        canon_to_raws.setdefault(cv, []).append(rv)

    trace_rows = []
    annual_rows = []
    monthly_pm25_rows = []
    hourly_records = []
    conflicts_all = []
    relative_all = []

    for st_id in sorted(STATIONS):
        st_name, tech, polo, lat, lon = STATIONS[st_id]
        for cv in sorted(canon_to_raws):
            raw_vars = canon_to_raws[cv]
            df_h = load_hist_pair(st_id, raw_vars)
            df_c = load_ctrl_pair(st_id, raw_vars)
            if len(df_h) == 0 and len(df_c) == 0:
                continue

            n_hist = len(df_h)
            n_ctrl = len(df_c)
            df = pd.concat([x for x in (df_h, df_c) if len(x) > 0], ignore_index=True)
            raw_aliases = ",".join(sorted(df["raw_var"].unique()))
            n_null_ts = int(df["ts_utc"].isna().sum())
            n_null_val = int(df["val"].isna().sum())
            df = df.dropna(subset=["ts_utc", "val"]).copy()

            # UTC declarado. Se registran todos los valores incompatibles y se
            # excluye la marca en disputa del agregado. Solo se colapsan réplicas.
            df["src_prio"] = df["src"].map({"ctrl": 0, "hist": 1, "hist_pm10": 2})
            df = df.sort_values(["ts_utc", "src_prio"], kind="mergesort")
            dup_sub = df.loc[df.duplicated("ts_utc", keep=False)]
            extrema = dup_sub.groupby("ts_utc")["val"].agg(["min", "max"])
            spread = extrema["max"] - extrema["min"]
            conflict_times = spread.index[spread > 1e-6]
            conflict_mask = df["ts_utc"].isin(conflict_times)
            n_conflict_ts = len(conflict_times)
            max_conflict_diff = float(spread.loc[conflict_times].max()) if n_conflict_ts else 0.0
            if n_conflict_ts:
                conflicts_all.append(df.loc[conflict_mask].assign(station_id=st_id, variable=cv))
            relative_history_rows = pd.Index([], dtype="int64")
            relative_times = pd.DatetimeIndex([], tz="UTC")
            if cv == "pm10" and st_id in (5, 6, 7):
                # La ventana y la diferencia identifican las 36 lecturas cotejadas
                # por estación. La resta se usa solo en la llave de cotejo.
                start = pd.Timestamp("2024-12-01 00:00Z")
                end = pd.Timestamp("2024-12-01 03:00Z")
                delta = pd.Timedelta(hours=3)
                historic = df.loc[df.src.eq("hist_pm10") & df.ts_utc.ge(start + delta) & df.ts_utc.lt(end + delta)]
                control = df.loc[df.src.eq("ctrl") & df.ts_utc.ge(start) & df.ts_utc.lt(end)]
                matched = historic.assign(llave=historic.ts_utc - delta).merge(
                    control, left_on="llave", right_on="ts_utc", suffixes=("_hist", "_ctrl"), validate="one_to_one",
                )
                if len(matched) != 36 or not np.allclose(matched.val_hist, matched.val_ctrl, rtol=0, atol=1e-6):
                    raise ValueError(f"No se reproduce el cotejo histórico de PM10 en estación {st_id}")
                relative_all.append(matched[["ts_utc_hist", "ts_utc_ctrl", "val_hist", "val_ctrl",
                                             "archivo_hist", "fila_hist", "archivo_ctrl", "fila_ctrl"]]
                                    .assign(station_id=st_id, diferencia_h=3,
                                            copia_analitica="adquisicion_controlada",
                                            estado_historico="preservado_fuera_del_agregado"))
                relative_history_rows = historic.index
                relative_times = pd.DatetimeIndex(matched.ts_utc_ctrl)

            # Usar una sola copia analítica de cada pareja comprobada, sin
            # desplazar ninguna marca ni omitir la auditoría de conflictos.
            relative_mask = df.index.isin(relative_history_rows) & ~conflict_mask
            coherent = df.loc[~conflict_mask & ~relative_mask]
            df_u = coherent.drop_duplicates("ts_utc", keep="first").reset_index(drop=True)
            n_dup_rows = len(coherent) - len(df_u)
            relative_kept = df_u.loc[df_u["ts_utc"].isin(relative_times)]
            if len(relative_kept) != len(relative_times) or relative_kept.src.ne("ctrl").any():
                raise ValueError(f"Selección inesperada de copias de PM10 en estación {st_id}")

            n_final = len(df_u)
            if n_final == 0:
                continue

            # Cadence diagnostic
            if n_final > 1:
                dt_min = np.diff(df_u["ts_utc"].to_numpy("datetime64[s]").astype("int64")) / 60.0
                dt_pos = dt_min[dt_min > 0]
                cad_med = float(np.median(dt_pos)) if len(dt_pos) else np.nan
            else:
                cad_med = np.nan

            # Hourly support rule based on real cadence
            if np.isnan(cad_med) or cad_med >= 45.0:
                min_n_h = 1
            elif cad_med >= 8.0:
                min_n_h = 3
            else:
                min_n_h = 6

            t_first = df_u["ts_utc"].iloc[0]
            t_last = df_u["ts_utc"].iloc[-1]

            # Raw diagnostics
            vals_raw = df_u["val"].to_numpy()
            n_zeros_raw = int((vals_raw == 0.0).sum())
            n_neg_raw = int((vals_raw < 0.0).sum())

            trace_rows.append(
                {
                    "station_id": st_id,
                    "estacion": st_name,
                    "tecnologia": tech,
                    "polo": polo,
                    "variable": cv,
                    "alias_fuente": raw_aliases,
                    "filas_hist": n_hist,
                    "filas_ctrl": n_ctrl,
                    "nulos_valor": n_null_val,
                    "nulos_marca": n_null_ts,
                    "filas_validas_entrada": len(df),
                    "filas_conflictivas_en_cuarentena": int(conflict_mask.sum()),
                    "marcas_discrepancia_relativa_pm10": len(relative_kept),
                    "copias_historicas_pm10_excluidas": int(relative_mask.sum()),
                    "duplicados_ts_eliminados": n_dup_rows,
                    "conflictos_valor_ts": n_conflict_ts,
                    "max_diff_conflicto": round(max_conflict_diff, 6),
                    "filas_unicas_validas": n_final,
                    "cadencia_med_min": round(cad_med, 2) if not np.isnan(cad_med) else np.nan,
                    "min_lecturas_hora": min_n_h,
                    "inicio_utc": str(t_first),
                    "fin_utc": str(t_last),
                    "ceros_brutos": n_zeros_raw,
                    "negativos_brutos": n_neg_raw,
                    "p50_bruto": round(float(np.median(vals_raw)), 4),
                    "p95_bruto": round(float(np.quantile(vals_raw, 0.95)), 4),
                    "max_bruto": round(float(np.max(vals_raw)), 4),
                }
            )

            # Hourly UTC aggregation (left-closed [t, t+1h))
            df_u["hour_utc"] = df_u["ts_utc"].dt.floor("h")
            if cv == "wind_direction":
                rad = np.deg2rad(df_u["val"].to_numpy())
                df_u["sin_wd"] = np.sin(rad)
                df_u["cos_wd"] = np.cos(rad)
                grp = df_u.groupby("hour_utc", sort=True)
                cnt = grp["val"].count()
                s_mean = grp["sin_wd"].mean()
                c_mean = grp["cos_wd"].mean()
                ang = (np.rad2deg(np.arctan2(s_mean, c_mean)) + 360.0) % 360.0
                h_df = pd.DataFrame({"val": ang, "n_obs": cnt})
            else:
                grp = df_u.groupby("hour_utc", sort=True)
                if cv == "rain":
                    # Preserve both mean and sum (rain intensity vs accumulation check)
                    h_df = pd.DataFrame({"val": grp["val"].sum(), "val_mean": grp["val"].mean(), "n_obs": grp["val"].count()})
                else:
                    h_df = pd.DataFrame({"val": grp["val"].mean(), "n_obs": grp["val"].count()})

            h_df = h_df[h_df["n_obs"] >= min_n_h].copy()
            if len(h_df) == 0:
                continue

            discrepantes = relative_kept.groupby(relative_kept["ts_utc"].dt.floor("h")).size()
            h_df["n_discrepancia_relativa_pm10"] = discrepantes.reindex(h_df.index, fill_value=0)
            h_df["station_id"] = st_id
            h_df["variable"] = cv
            hourly_records.append(h_df[["station_id", "variable", "val", "n_obs", "n_discrepancia_relativa_pm10"]].reset_index())

            # Annual coverage & anomalies on hourly series
            h_df["anio"] = h_df.index.year
            for yr, gy in h_df.groupby("anio"):
                # Denominador de calendario UTC completo; el soporte activo se informa aparte.
                yr_start = pd.Timestamp(f"{yr}-01-01 00:00:00", tz="UTC")
                yr_end = pd.Timestamp(f"{yr}-12-31 23:00:00", tz="UTC")
                exp_cal = int((yr_end - yr_start).total_seconds() // 3600) + 1
                exp_act = int((gy.index[-1] - gy.index[0]).total_seconds() // 3600) + 1
                # Reindex over active year grid to compute hourly flatlines accurately
                grid_act = pd.date_range(gy.index[0], gy.index[-1], freq="h", tz="UTC")
                s_act = gy["val"].reindex(grid_act)
                n_fl, max_fl, n_fl0 = flatline_hourly(s_act.to_numpy(), min_len=12)
                v_arr = gy["val"].to_numpy()
                n_h = len(gy)
                annual_rows.append(
                    {
                        "station_id": st_id,
                        "estacion": st_name,
                        "tecnologia": tech,
                        "polo": polo,
                        "variable": cv,
                        "anio": int(yr),
                        "horas_validas": n_h,
                        "horas_calendario_ref": exp_cal,
                        "cobertura_cal_pct": round(100.0 * n_h / exp_cal, 2),
                        "cobertura_activa_pct": round(100.0 * n_h / exp_act, 2),
                        "hueco_max_h": max_gap_hours(gy.index),
                        "ceros_h": int((v_arr == 0.0).sum()),
                        "ceros_h_pct": round(100.0 * (v_arr == 0.0).sum() / n_h, 2),
                        "negativos_h": int((v_arr < 0.0).sum()),
                        "negativos_h_pct": round(100.0 * (v_arr < 0.0).sum() / n_h, 2),
                        "rachas_const_ge12h": n_fl,
                        "racha_const_max_h": max_fl,
                        "rachas_cero_ge12h": n_fl0,
                        "min": round(float(np.min(v_arr)), 3),
                        "p25": round(float(np.quantile(v_arr, 0.25)), 3),
                        "p50": round(float(np.median(v_arr)), 3),
                        "p75": round(float(np.quantile(v_arr, 0.75)), 3),
                        "iqr": round(float(np.quantile(v_arr, 0.75) - np.quantile(v_arr, 0.25)), 3),
                        "p90": round(float(np.quantile(v_arr, 0.90)), 3),
                        "p95": round(float(np.quantile(v_arr, 0.95)), 3),
                        "max": round(float(np.max(v_arr)), 3),
                        "media": round(float(np.mean(v_arr)), 3),
                    }
                )

            # Monthly PM2.5 coverage and medians
            if cv == "pm25":
                h_df["ym"] = h_df.index.strftime("%Y-%m")
                for ym, gm in h_df.groupby("ym"):
                    yr_m, mo_m = map(int, ym.split("-"))
                    m_start = pd.Timestamp(year=yr_m, month=mo_m, day=1, tz="UTC")
                    m_end = (m_start + pd.offsets.MonthEnd(1)).replace(hour=23)
                    n_m_cal = int((m_end - m_start).total_seconds() // 3600) + 1
                    v_m = gm["val"].to_numpy()
                    monthly_pm25_rows.append(
                        {
                            "station_id": st_id,
                            "estacion": st_name,
                            "tecnologia": tech,
                            "polo": polo,
                            "mes": ym,
                            "horas_validas": len(gm),
                            "horas_mes": n_m_cal,
                            "cobertura_pct": round(100.0 * len(gm) / n_m_cal, 2),
                            "p25": round(float(np.quantile(v_m, 0.25)), 2),
                            "p50": round(float(np.median(v_m)), 2),
                            "p75": round(float(np.quantile(v_m, 0.75)), 2),
                            "p90": round(float(np.quantile(v_m, 0.90)), 2),
                            "p95": round(float(np.quantile(v_m, 0.95)), 2),
                            "max": round(float(np.max(v_m)), 2),
                            "media": round(float(np.mean(v_m)), 2),
                            "ceros_h": int((v_m == 0.0).sum()),
                            "negativos_h": int((v_m < 0.0).sum()),
                        }
                    )

    df_trace = pd.DataFrame(trace_rows)
    df_annual = pd.DataFrame(annual_rows)
    df_mpm25 = pd.DataFrame(monthly_pm25_rows)
    df_hourly = pd.concat(hourly_records, ignore_index=True)

    # Table 08: PM2.5 distributions by station, pole, and year (2024, 2025, 2026) + pole aggregates
    pm25_h = df_hourly[df_hourly["variable"] == "pm25"].copy()
    pm25_h["anio"] = pm25_h["hour_utc"].dt.year
    pm25_h["estacion"] = pm25_h["station_id"].map(lambda s: STATIONS[s][0])
    pm25_h["tecnologia"] = pm25_h["station_id"].map(lambda s: STATIONS[s][1])
    pm25_h["polo"] = pm25_h["station_id"].map(lambda s: STATIONS[s][2])

    dist_pm25_rows = []
    # Station x Year (2024, 2025, 2026 and 2024-2026)
    for (st_id, yr), g in pm25_h[pm25_h["anio"].isin([2024, 2025, 2026])].groupby(["station_id", "anio"]):
        v = g["val"].to_numpy()
        dist_pm25_rows.append(
            {
                "nivel": "estacion_anio",
                "polo": STATIONS[st_id][2],
                "tecnologia": STATIONS[st_id][1],
                "ambito": f"Est. {st_id} {STATIONS[st_id][0]}",
                "periodo": str(yr),
                "n_horas": len(v),
                "media": round(float(np.mean(v)), 2),
                "p25": round(float(np.quantile(v, 0.25)), 2),
                "p50": round(float(np.median(v)), 2),
                "p75": round(float(np.quantile(v, 0.75)), 2),
                "iqr": round(float(np.quantile(v, 0.75) - np.quantile(v, 0.25)), 2),
                "p90": round(float(np.quantile(v, 0.90)), 2),
                "p95": round(float(np.quantile(v, 0.95)), 2),
                "max": round(float(np.max(v)), 2),
            }
        )
    # Pole x Tech x Year (hourly median across active stations in the group, preserving equal station weight)
    for (polo, tech, yr), g in pm25_h[pm25_h["anio"].isin([2024, 2025, 2026])].groupby(["polo", "tecnologia", "anio"]):
        # Station-hour pooled & hourly network median
        med_h = g.groupby("hour_utc")["val"].median().to_numpy()
        dist_pm25_rows.append(
            {
                "nivel": "polo_tecnologia_anio",
                "polo": polo,
                "tecnologia": tech,
                "ambito": f"{polo} ({tech}, med. horaria)",
                "periodo": str(yr),
                "n_horas": len(med_h),
                "media": round(float(np.mean(med_h)), 2),
                "p25": round(float(np.quantile(med_h, 0.25)), 2),
                "p50": round(float(np.median(med_h)), 2),
                "p75": round(float(np.quantile(med_h, 0.75)), 2),
                "iqr": round(float(np.quantile(med_h, 0.75) - np.quantile(med_h, 0.25)), 2),
                "p90": round(float(np.quantile(med_h, 0.90)), 2),
                "p95": round(float(np.quantile(med_h, 0.95)), 2),
                "max": round(float(np.max(med_h)), 2),
            }
        )

    df_dist_pm25 = pd.DataFrame(dist_pm25_rows)

    df_trace.to_csv(TAB_DIR / "05_api_consolidacion_trazabilidad.tsv", sep="\t", index=False)
    df_annual.to_csv(TAB_DIR / "06_api_cobertura_anual_y_anomalias.tsv", sep="\t", index=False)
    df_mpm25.to_csv(TAB_DIR / "07_api_cobertura_mensual_pm25.tsv", sep="\t", index=False)
    df_dist_pm25.to_csv(TAB_DIR / "08_api_distribuciones_pm25_polo_anio.tsv", sep="\t", index=False)

    if df_hourly.duplicated(["station_id", "variable", "hour_utc"]).any():
        raise ValueError("Producto horario con claves duplicadas")
    ledger_columns = ["station_id", "variable", "ts_utc", "val", "src", "raw_var", "archivo", "fila"]
    (pd.concat(conflicts_all)[ledger_columns] if conflicts_all else pd.DataFrame(columns=ledger_columns)).to_csv(
        TAB_DIR / "16_api_marcas_en_conflicto.tsv", sep="\t", index=False,
    )
    pd.concat(relative_all, ignore_index=True).to_csv(
        TAB_DIR / "17_api_pm10_alto_parana_discrepancia_relativa.tsv", sep="\t", index=False,
    )
    df_hourly.to_parquet(CACHE_DIR / "api_hourly.parquet", index=False)

    print("=== CONSOLIDACION API COMPLETADA ===")
    print(f"Total pares estacion-variable consolidados: {len(df_trace)}")
    print(f"Total filas hist: {df_trace['filas_hist'].sum():,}, ctrl: {df_trace['filas_ctrl'].sum():,}, unicas validas: {df_trace['filas_unicas_validas'].sum():,}")
    print(f"Total duplicados eliminados: {df_trace['duplicados_ts_eliminados'].sum():,}, conflictos de valor en solapamiento: {df_trace['conflictos_valor_ts'].sum()}")
    print(f"Total registros horarios consolidados: {len(df_hourly):,}")
    print("\n=== RESUMEN PM2.5 POR ESTACION Y ANIO (2024-2026) ===")
    print(df_dist_pm25[df_dist_pm25["nivel"] == "estacion_anio"][["ambito", "tecnologia", "polo", "periodo", "n_horas", "p50", "iqr", "p90", "p95", "max"]].to_string(index=False))
    print("\n=== ANOMALIAS DETECTADAS (negativos > 0 o ceros > 5% o flatline >= 12h) EN PM y GASES ===")
    anom = df_annual[(df_annual["variable"].isin(["pm1", "pm25", "pm10", "co", "no", "no2", "o3", "so2"])) & ((df_annual["negativos_h"] > 0) | (df_annual["ceros_h_pct"] > 5.0) | (df_annual["rachas_const_ge12h"] > 0))]
    print(anom[["station_id", "variable", "anio", "horas_validas", "ceros_h_pct", "negativos_h", "rachas_const_ge12h", "racha_const_max_h", "p50", "max"]].head(40).to_string(index=False))
    print("\n=== ESCALAS BRUTAS DE CO, NO, NO2, O3, SO2, RAIN ===")
    print(df_trace[df_trace["variable"].isin(["co", "no", "no2", "o3", "so2", "rain"])][["station_id", "tecnologia", "variable", "alias_fuente", "filas_unicas_validas", "cadencia_med_min", "p50_bruto", "p95_bruto", "max_bruto"]].to_string(index=False))


if __name__ == "__main__":
    main()
