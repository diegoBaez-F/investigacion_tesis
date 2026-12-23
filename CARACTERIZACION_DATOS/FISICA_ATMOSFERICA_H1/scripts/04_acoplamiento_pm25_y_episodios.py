#!/usr/bin/env python3
"""Bloque 4 — Acoplamiento empirico con PM2.5 horario (cubre_6) y episodios en desarrollo_completo.

SELLO DE PRUEBA ESTRICTO:
- Lectura de FIUNA fiuna_intermedio_propio_v1/D/Estacion*.parquet con filtro PyArrow
  utc >= 2019-04-01T00:00:00Z y utc < 2020-05-01T00:00:00Z.
- Asercion explicita max(inicio_utc) < 2020-05-01T00:00:00Z y max(fin_utc) <= 2020-05-01T00:00:00Z
  antes de cualquier calculo, percentil o cruce.
- Verificacion del conteo exacto publicado (96.423 horas-estacion cubre_6).
- Ningun modelo de ML ni acceso a prueba_principal (>= 2020-05-01) ni a 2021.
"""
from __future__ import annotations

import os
os.environ.setdefault("OMP_NUM_THREADS", "8")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "8")
os.environ.setdefault("MKL_NUM_THREADS", "8")

from pathlib import Path
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
from scipy import stats

OUT_BASE = Path("/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FISICA_ATMOSFERICA_H1")
TAB_DIR = OUT_BASE / "tablas"
CACHE_DIR = OUT_BASE / "cache"
TAB_DIR.mkdir(parents=True, exist_ok=True)

FIUNA_D_DIR = Path("/home/dbaez/pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_intermedio_propio_v1/D")
EPISODIOS_TSV = Path("/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/GFAS/OPENCODE/tablas/episodios_e01_e15.tsv")

DEV_START = pd.Timestamp("2019-04-01T00:00:00Z")
DEV_END = pd.Timestamp("2020-05-01T00:00:00Z")

STATIONS = [f"Estacion{i}" for i in range(1, 12)]
URBANO_9 = [f"Estacion{i}" for i in range(2, 11)]   # nucleo urbano 13 meses completos (sin Estacion1 corta ni Cerrito)
URBANO_10 = [f"Estacion{i}" for i in range(1, 11)]  # urbano incluyendo Estacion1 (solo ene-abr 2020)
CERRITO = ["Estacion11"]                             # fondo rural Cerrito


def load_fiuna_cubre6_desarrollo() -> pd.DataFrame:
    """Construye exactamente pm25_media_c6 y hum_media_c6 en desarrollo_completo sin leer >= 2020-05-01."""
    print("[4.1] Cargando FIUNA v1/D con filtro PyArrow estricto (< 2020-05-01T00:00:00Z)...")
    frames = []
    for st in STATIONS:
        fpath = FIUNA_D_DIR / f"{st}.parquet"
        tbl = pq.read_table(
            fpath,
            columns=["utc", "pm25", "hum"],
            filters=[("utc", ">=", DEV_START), ("utc", "<", DEV_END)],
        )
        d = tbl.to_pandas()
        d["utc"] = pd.to_datetime(d["utc"], utc=True)
        # ASERCION CRITICA DE SELLO DE PRUEBA
        assert d["utc"].max() < DEV_END, f"VIOLACION SELLO en {st}: {d['utc'].max()}"
        assert d["utc"].min() >= DEV_START, f"Fuera de inicio en {st}: {d['utc'].min()}"

        d["inicio_utc"] = d["utc"].dt.floor("h")
        d["pm25_num"] = pd.to_numeric(d["pm25"], errors="coerce")
        d["hum_num"] = pd.to_numeric(d["hum"], errors="coerce")

        g = d.groupby("inicio_utc", sort=True).agg(
            pm25_n=("pm25_num", lambda s: int(np.isfinite(s).sum())),
            pm25_mean=("pm25_num", "mean"),
            hum_n=("hum_num", lambda s: int(np.isfinite(s).sum())),
            hum_mean=("hum_num", "mean"),
        ).reset_index()
        g["estacion"] = st
        g["fin_utc"] = g["inicio_utc"] + pd.Timedelta(hours=1)
        g["pm25_cubre_6"] = g["pm25_n"] >= 6
        g["pm25_c6"] = np.where(g["pm25_cubre_6"], g["pm25_mean"], np.nan)
        g["hum_c6"] = np.where(g["hum_n"] >= 6, g["hum_mean"], np.nan)
        frames.append(g[["estacion", "inicio_utc", "fin_utc", "pm25_n", "pm25_cubre_6", "pm25_c6", "hum_c6"]])

    df = pd.concat(frames, ignore_index=True)
    # ASERCION GLOBAL DE SELLO DE PRUEBA
    assert df["inicio_utc"].max() < DEV_END, "VIOLACION SELLO inicio_utc"
    assert df["fin_utc"].max() <= DEV_END, "VIOLACION SELLO fin_utc"
    n_c6 = int(df["pm25_cubre_6"].sum())
    n_e1 = int(df.loc[df["estacion"] == "Estacion1", "pm25_cubre_6"].sum())
    n_n10 = n_c6 - n_e1
    print(f"  Verificacion FIUNA cubre_6 desarrollo_completo: total={n_c6:,} (nucleo_10={n_n10:,}, Estacion1={n_e1:,})")
    assert n_c6 == 96423, f"Conteo cubre_6 esperado 96423, obtenido {n_c6}"
    assert n_n10 == 93523 and n_e1 == 2900
    return df


def build_group_series(fiuna: pd.DataFrame) -> pd.DataFrame:
    """Agrega series horarias por grupo espacial (nucleo_urbano_9, urbano_10, Cerrito) y anomalias."""
    grid = pd.DataFrame({"inicio_utc": pd.date_range(DEV_START, DEV_END, freq="h", inclusive="left")})
    piv = fiuna.pivot(index="inicio_utc", columns="estacion", values="pm25_c6").reindex(grid["inicio_utc"])
    piv_h = fiuna.pivot(index="inicio_utc", columns="estacion", values="hum_c6").reindex(grid["inicio_utc"])

    out = pd.DataFrame(index=grid["inicio_utc"])
    out.index.name = "datetime_utc"
    # Mediana entre estaciones validas del grupo (exigiendo >= 5 estaciones para urbano_9/10)
    n_u9 = piv[URBANO_9].notna().sum(axis=1)
    n_u10 = piv[URBANO_10].notna().sum(axis=1)
    out["pm25_urbano9"] = np.where(n_u9 >= 5, piv[URBANO_9].median(axis=1), np.nan)
    out["n_est_urbano9"] = n_u9.astype(int)
    out["pm25_urbano10"] = np.where(n_u10 >= 5, piv[URBANO_10].median(axis=1), np.nan)
    out["n_est_urbano10"] = n_u10.astype(int)
    out["pm25_cerrito"] = piv["Estacion11"]
    out["hum_urbano9"] = piv_h[URBANO_9].median(axis=1)

    # Anomalias respecto de mediana hora_utc x semestre (calculada EXCLUSIVAMENTE en desarrollo_completo)
    out["hour_utc"] = out.index.hour
    out["semestre"] = np.where(out.index.month.isin([4, 5, 6, 7, 8, 9]), "frio_abr_sep", "calido_oct_mar")
    for col in ("pm25_urbano9", "pm25_urbano10", "pm25_cerrito"):
        med_prof = out.groupby(["semestre", "hour_utc"])[col].transform("median")
        out[f"{col}_anom"] = out[col] - med_prof
        out[f"{col}_d1h"] = out[col] - out[col].shift(1)
        out[f"{col}_d6h"] = out[col] - out[col].shift(6)

    assert out.index.max() < DEV_END
    return out.reset_index()


def spearman_pair(x, y):
    m = np.isfinite(x) & np.isfinite(y)
    n = int(m.sum())
    if n < 30 or np.std(x[m]) == 0 or np.std(y[m]) == 0:
        return n, np.nan, np.nan
    res = stats.spearmanr(x[m], y[m])
    return n, float(res.statistic), float(res.pvalue)


def main():
    fiuna = load_fiuna_cubre6_desarrollo()
    pm = build_group_series(fiuna)

    # Cargar forzantes fisicos precalculados y filtrar a desarrollo_completo
    firms_h = pd.read_parquet(CACHE_DIR / "firms_hourly_rings_2019_2020.parquet")
    firms_h["datetime_utc"] = pd.to_datetime(firms_h["datetime_utc"], utc=True)
    firms_h = firms_h.sort_values("datetime_utc").set_index("datetime_utc")
    # Acumulados causales 24 h previos de FIRMS radial (para soporte horario coherente con paso orbital)
    firms_24h = pd.DataFrame(index=firms_h.index)
    for r in ("r0_100", "r100_250", "r250_500", "r500_1000"):
        firms_24h[f"firms_frp24h_{r}"] = firms_h[f"firms_frp_{r}"].rolling(24, min_periods=1).sum()
        firms_24h[f"firms_n24h_{r}"] = firms_h[f"firms_n_{r}"].rolling(24, min_periods=1).sum()
    firms_24h["firms_frp24h_r0_1000"] = sum(firms_24h[f"firms_frp24h_{r}"] for r in ("r0_100", "r100_250", "r250_500", "r500_1000"))
    firms_24h = firms_24h.reset_index()

    meteo = pd.read_parquet(CACHE_DIR / "meteo_era5_dinac_hourly_2019_2020.parquet")
    meteo["datetime_utc"] = pd.to_datetime(meteo["datetime_utc"], utc=True)

    exp_hy = pd.read_parquet(CACHE_DIR / "hysplit_firms_exposure_hourly_2019_2020.parquet")
    exp_hy["t0"] = pd.to_datetime(exp_hy["t0"], utc=True)
    traj_m = pd.read_parquet(CACHE_DIR / "hysplit_traj_metrics_2019_2025.parquet")
    traj_m["t0"] = pd.to_datetime(traj_m["t0"], utc=True)

    gfas_d = pd.read_csv(TAB_DIR / "01_gfas_diario_anillos_2019_2020.tsv", sep="\t")
    gfas_d["date_utc"] = pd.to_datetime(gfas_d["date_utc"], utc=True)

    # Ensamblar tabla maestra horaria en desarrollo_completo
    df = pm.merge(firms_24h, on="datetime_utc", how="left").merge(meteo, on="datetime_utc", how="left")
    for h in (100, 500, 1000):
        sub_e = exp_hy[exp_hy["start_height_m"] == float(h)].drop(columns=["start_height_m"]).rename(
            columns=lambda c: c if c == "t0" else f"h{h}_{c}"
        )
        sub_t = traj_m[traj_m["start_height_m"] == float(h)][["t0", "sector_24h", "sector_48h", "path_len_48h_km", "z_24h_m", "z_48h_m", "dz_48h_m"]].rename(
            columns=lambda c: c if c == "t0" else f"h{h}_{c}"
        )
        df = df.merge(sub_e, left_on="datetime_utc", right_on="t0", how="left").drop(columns=["t0"])
        df = df.merge(sub_t, left_on="datetime_utc", right_on="t0", how="left").drop(columns=["t0"])

    # ASERCION FINAL SOBRE TABLA MAESTRA
    assert df["datetime_utc"].max() < DEV_END
    df.to_parquet(CACHE_DIR / "master_desarrollo_completo_hourly.parquet", index=False)

    # ------------------------------------------------------------------
    # 4.2 Correlaciones de Spearman (horarias, anomalias y diarias)
    # ------------------------------------------------------------------
    print("[4.2] Calculando correlaciones de Spearman (horarias, anomalias y diarias)...")
    df["date_utc"] = df["datetime_utc"].dt.floor("D")
    daily = df.groupby("date_utc").agg({
        "pm25_urbano9": "mean",
        "pm25_urbano10": "mean",
        "pm25_cerrito": "mean",
        "pm25_urbano9_anom": "mean",
        "pm25_cerrito_anom": "mean",
        "hum_urbano9": "mean",
        "firms_frp24h_r0_100": "mean",
        "firms_frp24h_r100_250": "mean",
        "firms_frp24h_r250_500": "mean",
        "firms_frp24h_r500_1000": "mean",
        "firms_frp24h_r0_1000": "mean",
        "era5_blh_m": "mean",
        "era5_wspd_ms": "mean",
        "era5_temp_c": "mean",
        "era5_sp_hpa": "mean",
        "dinac_wspd_ms": "mean",
        "temperature_c": "mean",
        "dinac_prcp_24h_mm": "mean",
        "h100_c24_frp_r50": "mean", "h100_c24_frp_r100": "mean", "h100_c24_wfrp_r100": "mean", "h100_pm12_frp_r100": "mean",
        "h500_c24_frp_r50": "mean", "h500_c24_frp_r100": "mean", "h500_c24_wfrp_r100": "mean", "h500_pm12_frp_r100": "mean",
        "h1000_c24_frp_r50": "mean", "h1000_c24_frp_r100": "mean", "h1000_c24_wfrp_r100": "mean", "h1000_pm12_frp_r100": "mean",
    }).reset_index().merge(gfas_d, on="date_utc", how="left")
    assert daily["date_utc"].max() < DEV_END

    hourly_vars = [
        ("FIRMS_radial", "firms_frp24h_r0_100"),
        ("FIRMS_radial", "firms_frp24h_r100_250"),
        ("FIRMS_radial", "firms_frp24h_r250_500"),
        ("FIRMS_radial", "firms_frp24h_r500_1000"),
        ("FIRMS_radial", "firms_frp24h_r0_1000"),
        ("ERA5", "era5_blh_m"),
        ("ERA5", "era5_wspd_ms"),
        ("ERA5", "era5_temp_c"),
        ("ERA5", "era5_sp_hpa"),
        ("FIUNA_met", "hum_urbano9"),
        ("DINAC", "dinac_wspd_ms"),
        ("DINAC", "temperature_c"),
        ("DINAC", "dinac_prcp_1h_mm"),
        ("DINAC", "dinac_prcp_6h_mm"),
        ("DINAC", "dinac_prcp_24h_mm"),
    ]
    for h in (100, 500, 1000):
        for suffix in (
            "c24_frp_r50", "c24_frp_r100", "c24_wfrp_r100",
            "pm12_frp_r50", "pm12_frp_r100", "pm12_wfrp_r100",
            "c24_frp_r100_0_12h", "c24_frp_r100_12_24h", "c24_frp_r100_24_48h",
            "path_len_48h_km", "z_48h_m", "dz_48h_m",
        ):
            hourly_vars.append((f"HYSPLIT_{h}m", f"h{h}_{suffix}"))

    corr_rows = []
    for grp, gcol, acol in [
        ("nucleo_urbano_9", "pm25_urbano9", "pm25_urbano9_anom"),
        ("urbano_10", "pm25_urbano10", "pm25_urbano10_anom"),
        ("Cerrito", "pm25_cerrito", "pm25_cerrito_anom"),
    ]:
        y_h = df[gcol].to_numpy(dtype=float)
        y_a = df[acol].to_numpy(dtype=float)
        for fam, vname in hourly_vars:
            x = df[vname].to_numpy(dtype=float)
            n_h, rho_h, _ = spearman_pair(x, y_h)
            n_a, rho_a, _ = spearman_pair(x, y_a)
            # Diario si la columna existe en daily
            if vname in daily.columns:
                n_d, rho_d, _ = spearman_pair(daily[vname].to_numpy(dtype=float), daily[gcol].to_numpy(dtype=float))
            else:
                n_d, rho_d = 0, np.nan
            corr_rows.append({
                "grupo_pm25": grp,
                "familia": fam,
                "variable": vname,
                "n_horas": n_h,
                "spearman_horario": round(rho_h, 4) if np.isfinite(rho_h) else np.nan,
                "spearman_anomalia": round(rho_a, 4) if np.isfinite(rho_a) else np.nan,
                "n_dias": n_d,
                "spearman_diario": round(rho_d, 4) if np.isfinite(rho_d) else np.nan,
            })

        # GFAS diario
        for gvar in (
            "gfas_pm2p5fire_tday_r0_100", "gfas_pm2p5fire_tday_r100_250",
            "gfas_pm2p5fire_tday_r250_500", "gfas_pm2p5fire_tday_r500_1000", "gfas_pm2p5fire_tday_r0_1000",
            "gfas_frp_mw_r0_1000",
        ):
            n_d, rho_d, _ = spearman_pair(daily[gvar].to_numpy(dtype=float), daily[gcol].to_numpy(dtype=float))
            corr_rows.append({
                "grupo_pm25": grp,
                "familia": "GFAS_diario",
                "variable": gvar,
                "n_horas": 0,
                "spearman_horario": np.nan,
                "spearman_anomalia": np.nan,
                "n_dias": n_d,
                "spearman_diario": round(rho_d, 4) if np.isfinite(rho_d) else np.nan,
            })

    pd.DataFrame(corr_rows).to_csv(TAB_DIR / "04_acoplamiento_spearman_desarrollo.tsv", sep="\t", index=False)

    # Asociacion por sector direccional HYSPLIT (-24h) para cada altura
    sec_pm_rows = []
    for h in (100, 500, 1000):
        scol = f"h{h}_sector_24h"
        for grp, gcol, acol in [("nucleo_urbano_9", "pm25_urbano9", "pm25_urbano9_anom"), ("Cerrito", "pm25_cerrito", "pm25_cerrito_anom")]:
            for sec, g in df.dropna(subset=[scol, gcol]).groupby(scol):
                sec_pm_rows.append({
                    "grupo_pm25": grp,
                    "start_height_m": h,
                    "sector_24h": sec,
                    "n_horas": len(g),
                    "pm25_p50": round(float(g[gcol].median()), 2),
                    "pm25_p90": round(float(g[gcol].quantile(0.90)), 2),
                    "anom_p50": round(float(g[acol].median()), 2),
                    "frp_ruta_p90": round(float(g[f"h{h}_c24_frp_r100"].quantile(0.90)), 1),
                    "blh_p50_m": round(float(g["era5_blh_m"].median()), 1),
                })
    pd.DataFrame(sec_pm_rows).to_csv(TAB_DIR / "04_pm25_por_sector_hysplit_desarrollo.tsv", sep="\t", index=False)

    # ------------------------------------------------------------------
    # 4.3 Analisis de regimenes (4 cuadrantes + fuego intenso sin pico)
    # ------------------------------------------------------------------
    print("[4.3] Clasificando regimenes fisicos y ascensos rapidos en desarrollo_completo...")
    reg_rows = []
    for grp, gcol, d1col, d6col in [
        ("nucleo_urbano_9", "pm25_urbano9", "pm25_urbano9_d1h", "pm25_urbano9_d6h"),
        ("Cerrito", "pm25_cerrito", "pm25_cerrito_d1h", "pm25_cerrito_d6h"),
    ]:
        sub = df.dropna(subset=[gcol, "era5_blh_m", "era5_wspd_ms", "h500_c24_wfrp_r100"]).copy()
        # Umbrales calculados EXCLUSIVAMENTE dentro de desarrollo_completo
        p90_pm = float(sub[gcol].quantile(0.90))
        p75_pm = float(sub[gcol].quantile(0.75))
        p95_d1 = float(sub[d1col].dropna().quantile(0.95))
        p95_d6 = float(sub[d6col].dropna().quantile(0.95))

        # Eje fuego-ruta: exposicion HYSPLIT 500m causal ponderada > P75 (o FIRMS 0-500km > P75)
        p75_fire = float(sub["h500_c24_wfrp_r100"].quantile(0.75))
        p90_fire = float(sub["h500_c24_wfrp_r100"].quantile(0.90))
        # Eje ventilacion: indice de ventilacion VI = BLH * wspd (m^2/s), bajo si <= P25
        sub["vent_idx"] = sub["era5_blh_m"] * sub["era5_wspd_ms"]
        p25_vent = float(sub["vent_idx"].quantile(0.25))

        fire_hi = sub["h500_c24_wfrp_r100"] > p75_fire
        vent_lo = sub["vent_idx"] <= p25_vent
        pm_hi = sub[gcol] >= p90_pm
        pm_not_hi = sub[gcol] < p75_pm
        fire_intense = sub["h500_c24_wfrp_r100"] >= p90_fire
        rise_d1 = sub[d1col] >= p95_d1
        rise_d6 = sub[d6col] >= p95_d6

        # 4 regimenes sobre horas de PM2.5 >= P90
        n_pm_hi = int(pm_hi.sum())
        c_fire_only = int((pm_hi & fire_hi & (~vent_lo)).sum())
        c_vent_only = int((pm_hi & (~fire_hi) & vent_lo).sum())
        c_both = int((pm_hi & fire_hi & vent_lo).sum())
        c_neither = int((pm_hi & (~fire_hi) & (~vent_lo)).sum())

        # Regimen (d): fuego/ruta intensa (>= P90) SIN pico superficial (< P75)
        m_no_peak = fire_intense & pm_not_hi
        m_with_peak = fire_intense & pm_hi
        sub_np = sub[m_no_peak]
        sub_wp = sub[m_with_peak]

        reg_rows.append({
            "grupo_pm25": grp,
            "n_horas_validas": len(sub),
            "p90_pm25_ugm3": round(p90_pm, 2),
            "p95_d1h_ugm3": round(p95_d1, 2),
            "p95_d6h_ugm3": round(p95_d6, 2),
            "n_horas_pm_ge_p90": n_pm_hi,
            "pct_pm90_solo_fuego_ruta": round(100.0 * c_fire_only / n_pm_hi, 2),
            "pct_pm90_solo_baja_ventilacion": round(100.0 * c_vent_only / n_pm_hi, 2),
            "pct_pm90_ambos_concurrentes": round(100.0 * c_both / n_pm_hi, 2),
            "pct_pm90_otro_sin_ambos": round(100.0 * c_neither / n_pm_hi, 2),
            "n_horas_fuego90_sin_pico_pm75": int(m_no_peak.sum()),
            "pct_fuego90_sin_pico": round(100.0 * float(m_no_peak.sum()) / max(int(fire_intense.sum()), 1), 2),
            "blh_p50_fuego90_sin_pico_m": round(float(sub_np["era5_blh_m"].median()), 1) if len(sub_np) else np.nan,
            "blh_p50_fuego90_con_pico_m": round(float(sub_wp["era5_blh_m"].median()), 1) if len(sub_wp) else np.nan,
            "wspd_p50_fuego90_sin_pico_ms": round(float(sub_np["era5_wspd_ms"].median()), 2) if len(sub_np) else np.nan,
            "wspd_p50_fuego90_con_pico_ms": round(float(sub_wp["era5_wspd_ms"].median()), 2) if len(sub_wp) else np.nan,
            "z24_h500_p50_sin_pico_m": round(float(sub_np["h500_z_24h_m"].median()), 1) if len(sub_np) else np.nan,
            "z24_h500_p50_con_pico_m": round(float(sub_wp["h500_z_24h_m"].median()), 1) if len(sub_wp) else np.nan,
            "pct_lluvia24h_fuego90_sin_pico": round(100.0 * float((sub_np["dinac_prcp_24h_mm"] > 0.5).mean()), 2) if len(sub_np) else np.nan,
            "pct_lluvia24h_fuego90_con_pico": round(100.0 * float((sub_wp["dinac_prcp_24h_mm"] > 0.5).mean()), 2) if len(sub_wp) else np.nan,
            "pct_ascenso_d1h_con_fuego_o_ventlo": round(100.0 * float((fire_hi | vent_lo)[rise_d1].mean()), 2),
            "pct_ascenso_d6h_con_fuego_o_ventlo": round(100.0 * float((fire_hi | vent_lo)[rise_d6].mean()), 2),
        })
    pd.DataFrame(reg_rows).to_csv(TAB_DIR / "04_regimenes_fisicos_desarrollo.tsv", sep="\t", index=False)

    # ------------------------------------------------------------------
    # 4.4 Fichas resumidas de episodios E01-E10 (y declaracion de E11-E15)
    # ------------------------------------------------------------------
    print("[4.4] Generando fichas comparables de episodios E01-E10...")
    eps = pd.read_csv(EPISODIOS_TSV, sep="\t")
    ep_rows = []
    for _, row in eps.iterrows():
        eid = row["episodio"]
        t0 = pd.Timestamp(row["inicio"], tz="UTC")
        t1 = pd.Timestamp(row["fin_exclusivo"], tz="UTC")
        if t0 >= DEV_END:
            ep_rows.append({
                "episodio": eid,
                "inicio_utc": row["inicio"],
                "fin_exclusivo_utc": row["fin_exclusivo"],
                "en_desarrollo_2A": "EXCLUIDO_prueba_principal",
                "n_horas_pm25_u9": 0,
            })
            continue
        assert t1 <= DEV_END, f"Episodio {eid} cruza el sello {DEV_END}"
        sub = df[(df["datetime_utc"] >= t0) & (df["datetime_utc"] < t1)]
        sub_g = gfas_d[(gfas_d["date_utc"] >= t0) & (gfas_d["date_utc"] < t1)]
        sec_dom = sub["h500_sector_24h"].mode().iloc[0] if sub["h500_sector_24h"].notna().any() else "NA"
        ep_rows.append({
            "episodio": eid,
            "inicio_utc": row["inicio"],
            "fin_exclusivo_utc": row["fin_exclusivo"],
            "en_desarrollo_2A": "INTEGRO",
            "n_horas_pm25_u9": int(sub["pm25_urbano9"].notna().sum()),
            "pm25_u9_p50": round(float(sub["pm25_urbano9"].median()), 2),
            "pm25_u9_p90": round(float(sub["pm25_urbano9"].quantile(0.90)), 2),
            "pm25_u9_max": round(float(sub["pm25_urbano9"].max()), 2),
            "pm25_cerrito_p50": round(float(sub["pm25_cerrito"].median()), 2),
            "pm25_cerrito_max": round(float(sub["pm25_cerrito"].max()), 2),
            "firms_frp24h_r0_1000_p50": round(float(sub["firms_frp24h_r0_1000"].median()), 1),
            "gfas_pm2p5_tday_r0_1000_mean": round(float(sub_g["gfas_pm2p5fire_tday_r0_1000"].mean()), 1),
            "h500_c24_frp_r100_p50": round(float(sub["h500_c24_frp_r100"].median()), 1),
            "h500_c24_frp_r100_max": round(float(sub["h500_c24_frp_r100"].max()), 1),
            "h500_sector_24h_dom": sec_dom,
            "blh_p50_m": round(float(sub["era5_blh_m"].median()), 1),
            "blh_p10_m": round(float(sub["era5_blh_m"].quantile(0.10)), 1),
            "era5_wspd_p50_ms": round(float(sub["era5_wspd_ms"].median()), 2),
            "dinac_prcp_total_mm": round(float(sub["dinac_prcp_1h_mm"].fillna(0.0).sum()), 1),
        })
    pd.DataFrame(ep_rows).to_csv(TAB_DIR / "04_fichas_episodios_E01_E10_desarrollo.tsv", sep="\t", index=False)
    print("Bloque 4 COMPLETADO.")


if __name__ == "__main__":
    main()
