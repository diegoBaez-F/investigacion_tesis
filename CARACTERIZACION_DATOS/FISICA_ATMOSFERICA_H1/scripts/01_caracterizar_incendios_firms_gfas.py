#!/usr/bin/env python3
"""Bloque 1 — Caracterizacion de incendios regionales (FIRMS/VIIRS y GFAS v1.2).

Solo lectura de insumos originales; NO utiliza PyroTrack ni datos de PM2.5.
"""
from __future__ import annotations

import os
os.environ.setdefault("OMP_NUM_THREADS", "8")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "8")
os.environ.setdefault("MKL_NUM_THREADS", "8")

from pathlib import Path
import glob
import json
import numpy as np
import pandas as pd
from scipy import stats
import eccodes

OUT_BASE = Path("/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FISICA_ATMOSFERICA_H1")
TAB_DIR = OUT_BASE / "tablas"
CACHE_DIR = OUT_BASE / "cache"
TAB_DIR.mkdir(parents=True, exist_ok=True)
CACHE_DIR.mkdir(parents=True, exist_ok=True)

FIRMS_PATH = Path("/home/dbaez/pm25_ml_experiment/03_data_curated/firms_viirs_snpp_curated.parquet")
GFAS_DIR = Path("/home/dbaez/pm25_ml_experiment/01_data_raw/fire_external/gfas")

ASU_LAT, ASU_LON = -25.30, -57.63
R_EARTH_KM = 6371.0088

DEV_START = pd.Timestamp("2019-04-01T00:00:00Z")
DEV_END = pd.Timestamp("2020-05-01T00:00:00Z")

RINGS = [(0, 100, "r0_100"), (100, 250, "r100_250"), (250, 500, "r250_500"), (500, 1000, "r500_1000")]
SECTORS = ["N", "NE", "E", "SE", "S", "SO", "O", "NO"]


def haversine_km(lat1, lon1, lat2, lon2):
    la1, lo1 = np.radians(lat1), np.radians(lon1)
    la2, lo2 = np.radians(lat2), np.radians(lon2)
    dla, dlo = la2 - la1, lo2 - lo1
    a = np.sin(dla / 2.0) ** 2 + np.cos(la1) * np.cos(la2) * np.sin(dlo / 2.0) ** 2
    return 2.0 * R_EARTH_KM * np.arcsin(np.sqrt(np.clip(a, 0.0, 1.0)))


def bearing_deg(lat1, lon1, lat2, lon2):
    """Acimut desde (lat1, lon1) hacia (lat2, lon2), 0=N, 90=E."""
    la1, lo1 = np.radians(lat1), np.radians(lon1)
    la2, lo2 = np.radians(lat2), np.radians(lon2)
    dlo = lo2 - lo1
    y = np.sin(dlo) * np.cos(la2)
    x = np.cos(la1) * np.sin(la2) - np.sin(la1) * np.cos(la2) * np.cos(dlo)
    return (np.degrees(np.arctan2(y, x)) + 360.0) % 360.0


def deg_to_sector_idx(deg):
    return ((np.floor((deg + 22.5) / 45.0).astype(int)) % 8)


def analyze_firms():
    print("[1/2] Cargando FIRMS curado...")
    cols = ["datetime_utc", "latitude", "longitude", "frp", "confidence", "type", "daynight", "bright_ti4", "satellite", "instrument", "version"]
    df = pd.read_parquet(FIRMS_PATH, columns=cols)
    n_total = len(df)
    dt = pd.to_datetime(df["datetime_utc"], utc=True)
    df["datetime_utc"] = dt

    # Auditoria interna: tipos, confianza, duplicados exactos, dominio y huecos diarios
    type_counts = df["type"].value_counts(dropna=False).to_dict()
    conf_counts = df["confidence"].astype(str).value_counts(dropna=False).to_dict()
    dedup_cols = ["datetime_utc", "latitude", "longitude", "frp", "type", "daynight", "bright_ti4"]
    n_dup = int(df.duplicated(subset=dedup_cols).sum())
    if n_dup > 0:
        df = df.drop_duplicates(subset=dedup_cols).reset_index(drop=True)

    # Filtro vegetacion (type == 0)
    n_after_dedup = len(df)
    df_veg = df[df["type"] == 0].copy()
    n_veg = len(df_veg)

    # Cobertura diaria y huecos
    all_days = pd.date_range("2019-01-01", "2025-12-31", freq="D", tz="UTC")
    days_present = pd.DatetimeIndex(df_veg["datetime_utc"].dt.floor("D").unique()).sort_values()
    missing_days = all_days.difference(days_present)

    # Distancia y sector desde Asuncion
    dist = haversine_km(ASU_LAT, ASU_LON, df_veg["latitude"].to_numpy(), df_veg["longitude"].to_numpy())
    bear = bearing_deg(ASU_LAT, ASU_LON, df_veg["latitude"].to_numpy(), df_veg["longitude"].to_numpy())
    sec_idx = deg_to_sector_idx(bear)
    df_veg["dist_km"] = dist.astype(np.float32)
    df_veg["sector_idx"] = sec_idx.astype(np.int8)
    df_veg["date_utc"] = df_veg["datetime_utc"].dt.floor("D")
    df_veg["hour_utc"] = df_veg["datetime_utc"].dt.floor("h")
    df_veg["ym"] = df_veg["datetime_utc"].dt.strftime("%Y-%m")

    # Anillo
    ring_idx = np.full(len(df_veg), -1, dtype=np.int8)
    for i, (r0, r1, _) in enumerate(RINGS):
        m = (dist >= r0) & (dist < r1)
        ring_idx[m] = i
    df_veg["ring_idx"] = ring_idx

    # Auditoria resumen
    audit_rows = [
        {"metric": "n_rows_raw", "value": n_total},
        {"metric": "n_exact_duplicates_removed", "value": n_dup},
        {"metric": "n_rows_after_dedup", "value": n_after_dedup},
        {"metric": "n_rows_type0_vegetation", "value": n_veg},
        {"metric": "pct_type0_vegetation", "value": round(100.0 * n_veg / n_after_dedup, 3)},
        {"metric": "type_counts_raw", "value": json.dumps({str(k): int(v) for k, v in type_counts.items()})},
        {"metric": "confidence_counts_raw", "value": json.dumps({str(k): int(v) for k, v in conf_counts.items()})},
        {"metric": "dt_min_utc", "value": str(df_veg["datetime_utc"].min())},
        {"metric": "dt_max_utc", "value": str(df_veg["datetime_utc"].max())},
        {"metric": "lat_min", "value": round(float(df_veg["latitude"].min()), 4)},
        {"metric": "lat_max", "value": round(float(df_veg["latitude"].max()), 4)},
        {"metric": "lon_min", "value": round(float(df_veg["longitude"].min()), 4)},
        {"metric": "lon_max", "value": round(float(df_veg["longitude"].max()), 4)},
        {"metric": "calendar_days_2019_2025", "value": len(all_days)},
        {"metric": "days_with_zero_detections_type0", "value": len(missing_days)},
        {"metric": "n_within_1000km_type0", "value": int((ring_idx >= 0).sum())},
    ]
    pd.DataFrame(audit_rows).to_csv(TAB_DIR / "01_firms_auditoria.tsv", sep="\t", index=False)

    # Series diarias por anillo (2019-2025)
    df_1000 = df_veg[df_veg["ring_idx"] >= 0]
    daily_idx = pd.date_range("2019-01-01", "2025-12-31", freq="D", tz="UTC")
    daily = pd.DataFrame(index=daily_idx)
    daily.index.name = "date_utc"
    for i, (_, _, rname) in enumerate(RINGS):
        sub = df_1000[df_1000["ring_idx"] == i]
        g = sub.groupby("date_utc")["frp"].agg(["count", "sum"])
        daily[f"firms_n_{rname}"] = g["count"].reindex(daily_idx, fill_value=0).astype(int)
        daily[f"firms_frp_{rname}"] = g["sum"].reindex(daily_idx, fill_value=0.0)
    daily["firms_n_r0_1000"] = sum(daily[f"firms_n_{rn}"] for _, _, rn in RINGS)
    daily["firms_frp_r0_1000"] = sum(daily[f"firms_frp_{rn}"] for _, _, rn in RINGS)
    daily.reset_index().to_csv(TAB_DIR / "01_firms_diario_anillos_2019_2025.tsv", sep="\t", index=False)

    # Series horarias por anillo (2019-01-01 a 2020-12-31) para Bloque 4
    h_idx = pd.date_range("2019-01-01", "2020-12-31 23:00:00", freq="h", tz="UTC")
    df_1920 = df_1000[(df_1000["datetime_utc"] >= "2019-01-01T00:00:00Z") & (df_1000["datetime_utc"] < "2021-01-01T00:00:00Z")]
    hourly = pd.DataFrame(index=h_idx)
    hourly.index.name = "datetime_utc"
    for i, (_, _, rname) in enumerate(RINGS):
        sub = df_1920[df_1920["ring_idx"] == i]
        g = sub.groupby("hour_utc")["frp"].agg(["count", "sum"])
        hourly[f"firms_n_{rname}"] = g["count"].reindex(h_idx, fill_value=0).astype(int)
        hourly[f"firms_frp_{rname}"] = g["sum"].reindex(h_idx, fill_value=0.0)
    hourly.reset_index().to_parquet(CACHE_DIR / "firms_hourly_rings_2019_2020.parquet", index=False)

    # Series mensuales por anillo (2019-2025)
    monthly = daily.resample("MS").sum()
    monthly.index = monthly.index.strftime("%Y-%m")
    monthly.index.name = "ym"
    monthly.reset_index().to_csv(TAB_DIR / "01_firms_mensual_anillos_2019_2025.tsv", sep="\t", index=False)

    # Sectores cardinales x anillo para 3 periodos: 2019-2025, 2019-2020 y desarrollo_completo
    sec_rows = []
    periods = [
        ("2019_2025", pd.Timestamp("2019-01-01T00:00:00Z"), pd.Timestamp("2026-01-01T00:00:00Z")),
        ("2019_2020", pd.Timestamp("2019-01-01T00:00:00Z"), pd.Timestamp("2021-01-01T00:00:00Z")),
        ("desarrollo_completo", DEV_START, DEV_END),
    ]
    for pname, t0, t1 in periods:
        sub = df_1000[(df_1000["datetime_utc"] >= t0) & (df_1000["datetime_utc"] < t1)]
        tot_n = len(sub)
        tot_frp = float(sub["frp"].sum())
        for si, sname in enumerate(SECTORS):
            s_sub = sub[sub["sector_idx"] == si]
            for ri, (_, _, rname) in enumerate(RINGS):
                rs = s_sub[s_sub["ring_idx"] == ri]
                n_det = len(rs)
                frp_sum = float(rs["frp"].sum())
                sec_rows.append({
                    "periodo": pname,
                    "sector": sname,
                    "anillo": rname,
                    "n_detecciones": n_det,
                    "pct_detecciones_periodo": round(100.0 * n_det / tot_n, 3) if tot_n else 0.0,
                    "frp_sum_mw": round(frp_sum, 2),
                    "pct_frp_periodo": round(100.0 * frp_sum / tot_frp, 3) if tot_frp else 0.0,
                })
    pd.DataFrame(sec_rows).to_csv(TAB_DIR / "01_firms_sectores_anillos.tsv", sep="\t", index=False)

    # Grilla espacial 0.25 deg para mapa en Fig 01 (2019-2020 y desarrollo_completo)
    for pname, t0, t1 in [("2019_2020", pd.Timestamp("2019-01-01T00:00:00Z"), pd.Timestamp("2021-01-01T00:00:00Z")),
                          ("desarrollo_completo", DEV_START, DEV_END)]:
        sub = df_veg[(df_veg["datetime_utc"] >= t0) & (df_veg["datetime_utc"] < t1)]
        lat_b = np.floor(sub["latitude"].to_numpy() * 4.0) / 4.0 + 0.125
        lon_b = np.floor(sub["longitude"].to_numpy() * 4.0) / 4.0 + 0.125
        grid = pd.DataFrame({"lat": lat_b, "lon": lon_b, "frp": sub["frp"].to_numpy()}).groupby(["lat", "lon"]).agg(
            n_det=("frp", "count"), frp_sum=("frp", "sum")
        ).reset_index()
        grid.to_parquet(CACHE_DIR / f"firms_grid_025deg_{pname}.parquet", index=False)

    print(f"  FIRMS listo: raw={n_total:,}, dedup={n_after_dedup:,}, type0={n_veg:,}, <=1000km={len(df_1000):,}")
    return daily


def analyze_gfas(firms_daily: pd.DataFrame):
    print("[2/2] Leyendo GFAS v1.2 GRIB (2019-2020) con eccodes (solo lectura)...")
    grib_files = sorted(glob.glob(str(GFAS_DIR / "2019" / "*.grib"))) + sorted(glob.glob(str(GFAS_DIR / "2020" / "*.grib")))
    assert len(grib_files) == 24, f"Esperados 24 GRIB, hallados {len(grib_files)}"

    target_vars = {"pm2p5fire", "cofire", "frpfire", "apt", "mami"}
    # Precalculamos malla en el primer mensaje
    ring_masks = None
    cell_area_m2 = None
    records = {}  # date_str -> dict

    for gf in grib_files:
        with open(gf, "rb") as f:
            while True:
                gid = eccodes.codes_grib_new_from_file(f)
                if gid is None:
                    break
                try:
                    sname = eccodes.codes_get(gid, "shortName")
                    if sname not in target_vars:
                        continue
                    data_date = str(eccodes.codes_get(gid, "dataDate"))  # YYYYMMDD
                    date_iso = f"{data_date[:4]}-{data_date[4:6]}-{data_date[6:8]}"
                    vals = eccodes.codes_get_values(gid)

                    if ring_masks is None:
                        lats = eccodes.codes_get_array(gid, "latitudes")
                        lons = eccodes.codes_get_array(gid, "longitudes")
                        lons = np.where(lons > 180.0, lons - 360.0, lons)
                        dist = haversine_km(ASU_LAT, ASU_LON, lats, lons)
                        # Area aproximada de celda 0.1 x 0.1 deg en m^2
                        dlat_m = np.radians(0.1) * R_EARTH_KM * 1000.0
                        dlon_m = np.radians(0.1) * R_EARTH_KM * 1000.0 * np.cos(np.radians(lats))
                        cell_area_m2 = dlat_m * dlon_m
                        ring_masks = {}
                        for r0, r1, rname in RINGS:
                            ring_masks[rname] = (dist >= r0) & (dist < r1)
                        ring_masks["r0_1000"] = dist < 1000.0

                    rec = records.setdefault(date_iso, {"date_utc": date_iso})
                    if sname in ("pm2p5fire", "cofire"):
                        # kg m^-2 s^-1 * m^2 * 86400 s/d / 1000 kg/t = toneladas/dia
                        mass_t_day = vals * cell_area_m2 * 86.4
                        for rname, mask in ring_masks.items():
                            rec[f"gfas_{sname}_tday_{rname}"] = float(mass_t_day[mask].sum())
                    elif sname == "frpfire":
                        # W m^-2 * m^2 / 1e6 = MW integrados (promedio diario)
                        frp_mw = vals * cell_area_m2 * 1e-6
                        for rname, mask in ring_masks.items():
                            rec[f"gfas_frp_mw_{rname}"] = float(frp_mw[mask].sum())
                    elif sname in ("apt", "mami"):
                        # Promedio y P90 sobre celdas activas (> 0 m) dentro de 1000 km
                        m1000 = ring_masks["r0_1000"]
                        pos = vals[m1000]
                        pos = pos[pos > 0]
                        rec[f"gfas_{sname}_mean_m_r0_1000"] = float(pos.mean()) if len(pos) else np.nan
                        rec[f"gfas_{sname}_p90_m_r0_1000"] = float(np.quantile(pos, 0.90)) if len(pos) else np.nan
                        rec[f"gfas_{sname}_ncells_pos_r0_1000"] = int(len(pos))
                finally:
                    eccodes.codes_release(gid)

    gfas_df = pd.DataFrame(sorted(records.values(), key=lambda x: x["date_utc"]))
    gfas_df["date_utc"] = pd.to_datetime(gfas_df["date_utc"], utc=True)
    gfas_df = gfas_df.sort_values("date_utc").reset_index(drop=True)
    assert len(gfas_df) == 731, f"Esperados 731 dias GFAS, hallados {len(gfas_df)}"
    gfas_df.to_csv(TAB_DIR / "01_gfas_diario_anillos_2019_2020.tsv", sep="\t", index=False)

    # Mensual GFAS
    g_m = gfas_df.set_index("date_utc")
    sum_cols = [c for c in g_m.columns if "tday" in c or "frp_mw" in c]
    mean_cols = [c for c in g_m.columns if "_mean_m_" in c or "_p90_m_" in c]
    g_monthly = pd.concat([g_m[sum_cols].resample("MS").sum(), g_m[mean_cols].resample("MS").mean()], axis=1)
    g_monthly.index = g_monthly.index.strftime("%Y-%m")
    g_monthly.index.name = "ym"
    g_monthly.reset_index().to_csv(TAB_DIR / "01_gfas_mensual_anillos_2019_2020.tsv", sep="\t", index=False)

    # Comparacion FIRMS vs GFAS (2019-2020 y desarrollo_completo)
    merged = firms_daily.loc["2019-01-01":"2020-12-31"].reset_index().merge(gfas_df, on="date_utc", how="inner")
    assert len(merged) == 731

    corr_rows = []
    for pname, sub in [
        ("2019_2020", merged),
        ("desarrollo_completo", merged[(merged["date_utc"] >= DEV_START) & (merged["date_utc"] < DEV_END)]),
    ]:
        for scale in ("diario", "acumulado_7d"):
            s_df = sub.copy()
            if scale == "acumulado_7d":
                num_cols = [c for c in s_df.columns if c != "date_utc"]
                s_df[num_cols] = s_df[num_cols].rolling(7, min_periods=7).sum()
                s_df = s_df.dropna(subset=["firms_frp_r0_1000", "gfas_pm2p5fire_tday_r0_1000"])
            for rname in ["r0_100", "r100_250", "r250_500", "r500_1000", "r0_1000"]:
                for fvar in [f"firms_n_{rname}", f"firms_frp_{rname}"]:
                    for gvar in [f"gfas_pm2p5fire_tday_{rname}", f"gfas_cofire_tday_{rname}", f"gfas_frp_mw_{rname}"]:
                        x = s_df[fvar].to_numpy(dtype=float)
                        y = s_df[gvar].to_numpy(dtype=float)
                        r_p, p_p = stats.pearsonr(x, y) if (np.std(x) > 0 and np.std(y) > 0) else (np.nan, np.nan)
                        r_s, p_s = stats.spearmanr(x, y) if (np.std(x) > 0 and np.std(y) > 0) else (np.nan, np.nan)
                        corr_rows.append({
                            "periodo": pname,
                            "escala": scale,
                            "anillo": rname,
                            "var_firms": fvar,
                            "var_gfas": gvar,
                            "n_dias": len(s_df),
                            "pearson_r": round(float(r_p), 4) if np.isfinite(r_p) else np.nan,
                            "spearman_rho": round(float(r_s), 4) if np.isfinite(r_s) else np.nan,
                        })
    pd.DataFrame(corr_rows).to_csv(TAB_DIR / "01_correlacion_firms_gfas.tsv", sep="\t", index=False)
    print(f"  GFAS listo: 731 dias, correlaciones guardadas en 01_correlacion_firms_gfas.tsv")


if __name__ == "__main__":
    f_daily = analyze_firms()
    analyze_gfas(f_daily)
    print("Bloque 1 COMPLETADO.")
