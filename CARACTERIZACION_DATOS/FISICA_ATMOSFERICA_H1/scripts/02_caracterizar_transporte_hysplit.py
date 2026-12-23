#!/usr/bin/env python3
"""Bloque 2 — Climatologia y regimenes de transporte HYSPLIT 48 h (todas las alturas).

Solo lectura de hysplit_asu_48h.parquet; NO utiliza PM2.5 ni PyroTrack.
"""
from __future__ import annotations

import os
os.environ.setdefault("OMP_NUM_THREADS", "8")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "8")
os.environ.setdefault("MKL_NUM_THREADS", "8")

from pathlib import Path
import numpy as np
import pandas as pd

OUT_BASE = Path("/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FISICA_ATMOSFERICA_H1")
TAB_DIR = OUT_BASE / "tablas"
CACHE_DIR = OUT_BASE / "cache"
TAB_DIR.mkdir(parents=True, exist_ok=True)
CACHE_DIR.mkdir(parents=True, exist_ok=True)

HYSPLIT_PATH = Path("/home/dbaez/pm25_ml_experiment/03_data_curated/hysplit_asu_48h.parquet")
ASU_LAT, ASU_LON = -25.30, -57.63
R_EARTH_KM = 6371.0088

DEV_START = pd.Timestamp("2019-04-01T00:00:00Z")
DEV_END = pd.Timestamp("2020-05-01T00:00:00Z")
SECTORS = ["N", "NE", "E", "SE", "S", "SO", "O", "NO"]


def haversine_km(lat1, lon1, lat2, lon2):
    la1, lo1 = np.radians(lat1), np.radians(lon1)
    la2, lo2 = np.radians(lat2), np.radians(lon2)
    dla, dlo = la2 - la1, lo2 - lo1
    a = np.sin(dla / 2.0) ** 2 + np.cos(la1) * np.cos(la2) * np.sin(dlo / 2.0) ** 2
    return 2.0 * R_EARTH_KM * np.arcsin(np.sqrt(np.clip(a, 0.0, 1.0)))


def bearing_deg(lat1, lon1, lat2, lon2):
    la1, lo1 = np.radians(lat1), np.radians(lon1)
    la2, lo2 = np.radians(lat2), np.radians(lon2)
    dlo = lo2 - lo1
    y = np.sin(dlo) * np.cos(la2)
    x = np.cos(la1) * np.sin(la2) - np.sin(la1) * np.cos(la2) * np.cos(dlo)
    return (np.degrees(np.arctan2(y, x)) + 360.0) % 360.0


def circular_diff_deg(a, b):
    d = np.abs(a - b) % 360.0
    return np.minimum(d, 360.0 - d)


def main():
    print("[Bloque 2] Cargando HYSPLIT curado...")
    df = pd.read_parquet(
        HYSPLIT_PATH,
        columns=["t0", "start_height_m", "age_h", "latitude", "longitude", "height_m_agl", "pressure_hpa"],
    )
    df["t0"] = pd.to_datetime(df["t0"], utc=True)
    heights = sorted(df["start_height_m"].unique().tolist())
    ages = sorted(df["age_h"].unique().tolist())
    print(f"  Alturas iniciales: {heights}, pasos age_h: {len(ages)} ({ages[0]} .. {ages[-1]})")

    # 1. Cobertura anual y completitud por altura (49 puntos esperados: age 0..-48)
    df["year"] = df["t0"].dt.year
    cov_rows = []
    for yr in range(2019, 2026):
        h_cal = len(pd.date_range(f"{yr}-01-01", f"{yr}-12-31 23:00:00", freq="h", tz="UTC"))
        sub_y = df[df["year"] == yr]
        for h in heights:
            sub_h = sub_y[sub_y["start_height_m"] == h]
            cnt = sub_h.groupby("t0")["age_h"].count()
            n_t0 = len(cnt)
            n_full = int((cnt == 49).sum())
            cov_rows.append({
                "anio": yr,
                "start_height_m": int(h),
                "horas_calendario": h_cal,
                "horas_con_tdump": n_t0,
                "horas_completas_49pts": n_full,
                "horas_faltantes": h_cal - n_t0,
                "pct_completo": round(100.0 * n_full / h_cal, 2),
            })
    pd.DataFrame(cov_rows).to_csv(TAB_DIR / "02_hysplit_cobertura_anual.tsv", sep="\t", index=False)

    # 2. Metricas por trayectoria (t0, start_height_m)
    print("  Calculando longitud acumulada, desplazamiento neto, sinuosidad y sectores...")
    df = df.sort_values(["start_height_m", "t0", "age_h"], ascending=[True, True, False]).reset_index(drop=True)
    # age_h va de 0 a -48 en orden descendente (paso -1 h)
    same_traj = (df["t0"] == df["t0"].shift(1)) & (df["start_height_m"] == df["start_height_m"].shift(1))
    seg_km = np.where(
        same_traj,
        haversine_km(df["latitude"].shift(1).to_numpy(), df["longitude"].shift(1).to_numpy(),
                     df["latitude"].to_numpy(), df["longitude"].to_numpy()),
        0.0,
    )
    df["seg_km"] = seg_km.astype(np.float32)

    path_len = df.groupby(["t0", "start_height_m"], sort=False)["seg_km"].sum().rename("path_len_48h_km")
    n_pts = df.groupby(["t0", "start_height_m"], sort=False)["age_h"].count().rename("n_pts")
    z_max = df.groupby(["t0", "start_height_m"], sort=False)["height_m_agl"].max().rename("z_max_m")
    z_mean = df.groupby(["t0", "start_height_m"], sort=False)["height_m_agl"].mean().rename("z_mean_m")

    traj = pd.concat([path_len, n_pts, z_max, z_mean], axis=1).reset_index()

    # Extraer puntos clave en age = -12, -24, -48
    for age_k in (-12, -24, -48):
        sub_a = df[df["age_h"] == age_k][["t0", "start_height_m", "latitude", "longitude", "height_m_agl"]].copy()
        lbl = f"{abs(age_k)}h"
        sub_a[f"dist_{lbl}_km"] = haversine_km(ASU_LAT, ASU_LON, sub_a["latitude"].to_numpy(), sub_a["longitude"].to_numpy())
        sub_a[f"bear_{lbl}_deg"] = bearing_deg(ASU_LAT, ASU_LON, sub_a["latitude"].to_numpy(), sub_a["longitude"].to_numpy())
        sub_a[f"sector_{lbl}"] = [SECTORS[i] for i in ((np.floor((sub_a[f"bear_{lbl}_deg"].to_numpy() + 22.5) / 45.0).astype(int)) % 8)]
        sub_a = sub_a.rename(columns={"height_m_agl": f"z_{lbl}_m"})
        traj = traj.merge(sub_a[["t0", "start_height_m", f"dist_{lbl}_km", f"bear_{lbl}_deg", f"sector_{lbl}", f"z_{lbl}_m"]],
                          on=["t0", "start_height_m"], how="left")

    traj["sinuosity_48h"] = np.where(traj["dist_48h_km"] > 1.0, traj["path_len_48h_km"] / traj["dist_48h_km"], np.nan)
    traj["dz_48h_m"] = traj["z_48h_m"] - traj["start_height_m"]  # >0 indica aire que descendio hacia ASU (subsidencia)
    traj["month"] = traj["t0"].dt.month
    traj["estacion_anio"] = np.where(traj["month"].isin([7, 8, 9, 10]), "seco_quema_jul_oct", "resto_nov_jun")

    # Guardar cache compacto para Bloque 4 y figuras
    traj.to_parquet(CACHE_DIR / "hysplit_traj_metrics_2019_2025.parquet", index=False)

    # 3. Distribucion de sectores por periodo, altura y edad (-12, -24, -48)
    periods = [
        ("2019_2025", pd.Timestamp("2019-01-01T00:00:00Z"), pd.Timestamp("2026-01-01T00:00:00Z")),
        ("2019_2020", pd.Timestamp("2019-01-01T00:00:00Z"), pd.Timestamp("2021-01-01T00:00:00Z")),
        ("desarrollo_completo", DEV_START, DEV_END),
    ]
    sec_rows = []
    for pname, t0_p, t1_p in periods:
        sub_p = traj[(traj["t0"] >= t0_p) & (traj["t0"] < t1_p)]
        for est in ["anual", "seco_quema_jul_oct", "resto_nov_jun"]:
            sub_e = sub_p if est == "anual" else sub_p[sub_p["estacion_anio"] == est]
            for h in heights:
                sub_h = sub_e[sub_e["start_height_m"] == h]
                for lbl in ("12h", "24h", "48h"):
                    s_col = f"sector_{lbl}"
                    valid = sub_h[sub_h[s_col].notna()]
                    n_tot = len(valid)
                    vc = valid[s_col].value_counts()
                    for sname in SECTORS:
                        c = int(vc.get(sname, 0))
                        sec_rows.append({
                            "periodo": pname,
                            "regimen_estacional": est,
                            "start_height_m": int(h),
                            "edad": f"-{lbl}",
                            "sector": sname,
                            "n_horas": c,
                            "pct": round(100.0 * c / n_tot, 2) if n_tot else np.nan,
                        })
    pd.DataFrame(sec_rows).to_csv(TAB_DIR / "02_hysplit_sectores_alturas.tsv", sep="\t", index=False)

    # 4. Resumen de distancias, sinuosidad y evolucion vertical (subsidencia vs ascenso)
    stat_rows = []
    for pname, t0_p, t1_p in periods:
        sub_p = traj[(traj["t0"] >= t0_p) & (traj["t0"] < t1_p)]
        for est in ["anual", "seco_quema_jul_oct", "resto_nov_jun"]:
            sub_e = sub_p if est == "anual" else sub_p[sub_p["estacion_anio"] == est]
            for h in heights:
                sh = sub_e[sub_e["start_height_m"] == h]
                n_v = len(sh)
                if n_v == 0:
                    continue
                stat_rows.append({
                    "periodo": pname,
                    "regimen_estacional": est,
                    "start_height_m": int(h),
                    "n_horas": n_v,
                    "path_len_48h_p50_km": round(float(sh["path_len_48h_km"].median()), 1),
                    "path_len_48h_mean_km": round(float(sh["path_len_48h_km"].mean()), 1),
                    "dist_24h_p50_km": round(float(sh["dist_24h_km"].median()), 1),
                    "dist_48h_p50_km": round(float(sh["dist_48h_km"].median()), 1),
                    "sinuosity_48h_p50": round(float(sh["sinuosity_48h"].median()), 3),
                    "z_24h_p50_m": round(float(sh["z_24h_m"].median()), 1),
                    "z_48h_p50_m": round(float(sh["z_48h_m"].median()), 1),
                    "z_48h_p25_m": round(float(sh["z_48h_m"].quantile(0.25)), 1),
                    "z_48h_p75_m": round(float(sh["z_48h_m"].quantile(0.75)), 1),
                    "pct_subsidencia_dz_gt_200m": round(100.0 * float((sh["dz_48h_m"] > 200).mean()), 2),
                    "pct_ascenso_dz_lt_neg200m": round(100.0 * float((sh["dz_48h_m"] < -200).mean()), 2),
                })
    pd.DataFrame(stat_rows).to_csv(TAB_DIR / "02_hysplit_resumen_distancias_vertical.tsv", sep="\t", index=False)

    # 5. Perfil vertical completo (age 0..-48) por periodo y altura (para Fig 02)
    prof_rows = []
    for pname, t0_p, t1_p in [("2019_2020", pd.Timestamp("2019-01-01T00:00:00Z"), pd.Timestamp("2021-01-01T00:00:00Z")),
                              ("2019_2025", pd.Timestamp("2019-01-01T00:00:00Z"), pd.Timestamp("2026-01-01T00:00:00Z"))]:
        sub_df = df[(df["t0"] >= t0_p) & (df["t0"] < t1_p)]
        g = sub_df.groupby(["start_height_m", "age_h"])["height_m_agl"].agg(
            mean="mean",
            p25=lambda s: np.quantile(s, 0.25),
            p50="median",
            p75=lambda s: np.quantile(s, 0.75),
        ).reset_index()
        g.insert(0, "periodo", pname)
        prof_rows.append(g)
    pd.concat(prof_rows, ignore_index=True).to_csv(TAB_DIR / "02_hysplit_perfil_vertical_48h.tsv", sep="\t", index=False)

    # 6. Cizalladura vertical entre alturas (diferencia angular a -24 h y -48 h)
    shear_rows = []
    piv24 = traj.pivot(index="t0", columns="start_height_m", values="bear_24h_deg")
    piv48 = traj.pivot(index="t0", columns="start_height_m", values="bear_48h_deg")
    for pname, t0_p, t1_p in periods:
        m24 = piv24.loc[(piv24.index >= t0_p) & (piv24.index < t1_p)]
        m48 = piv48.loc[(piv48.index >= t0_p) & (piv48.index < t1_p)]
        for i in range(len(heights)):
            for j in range(i + 1, len(heights)):
                h1, h2 = heights[i], heights[j]
                d24 = circular_diff_deg(m24[h1], m24[h2]).dropna()
                d48 = circular_diff_deg(m48[h1], m48[h2]).dropna()
                shear_rows.append({
                    "periodo": pname,
                    "par_alturas": f"{int(h1)}m_vs_{int(h2)}m",
                    "n_horas": len(d24),
                    "diff_ang_24h_p50_deg": round(float(d24.median()), 1),
                    "diff_ang_24h_p90_deg": round(float(d24.quantile(0.90)), 1),
                    "pct_div_gt_45deg_24h": round(100.0 * float((d24 > 45).mean()), 2),
                    "diff_ang_48h_p50_deg": round(float(d48.median()), 1),
                    "diff_ang_48h_p90_deg": round(float(d48.quantile(0.90)), 1),
                    "pct_div_gt_45deg_48h": round(100.0 * float((d48 > 45).mean()), 2),
                })
    pd.DataFrame(shear_rows).to_csv(TAB_DIR / "02_hysplit_cizalladura_alturas.tsv", sep="\t", index=False)

    # 7. Densidad espacial 0.5 deg para Fig 02 (2019-2025 por estacion del anio y altura)
    df["estacion_anio"] = np.where(df["t0"].dt.month.isin([7, 8, 9, 10]), "seco_quema_jul_oct", "resto_nov_jun")
    lat_b = np.floor(df["latitude"].to_numpy() * 2.0) / 2.0 + 0.25
    lon_b = np.floor(df["longitude"].to_numpy() * 2.0) / 2.0 + 0.25
    dens = pd.DataFrame({
        "estacion_anio": df["estacion_anio"].to_numpy(),
        "start_height_m": df["start_height_m"].to_numpy(),
        "lat": lat_b,
        "lon": lon_b,
    }).groupby(["estacion_anio", "start_height_m", "lat", "lon"]).size().rename("n_pts").reset_index()
    dens.to_parquet(CACHE_DIR / "hysplit_density_05deg_2019_2025.parquet", index=False)

    print("Bloque 2 COMPLETADO.")


if __name__ == "__main__":
    main()
