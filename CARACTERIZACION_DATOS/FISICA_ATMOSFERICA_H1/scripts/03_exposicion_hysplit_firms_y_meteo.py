#!/usr/bin/env python3
"""Bloque 3 — Exposicion fisica HYSPLIT x FIRMS (todas las alturas) y contexto meteorologico (ERA5 y DINAC/Meteostat).

- Cruce directo HYSPLIT x FIRMS curado (SIN PyroTrack).
- Evalua ambas convenciones temporales respecto del instante de paso s = t0 + age_h:
    (a) causal_24h: deteccion en [s - 24h, s] y estrictamente <= t0;
    (b) centrada_12h: deteccion en [s - 12h, s + 12h] (diagnostico fisico retrospectivo).
- Radios 50 km y 100 km; bandas de antiguedad 0-12 h, 12-24 h, 24-48 h; ponderacion distancia/edad.
- Extrae ERA5 superficie (2019-2020) y BLH (2019-2025, 2022 ausente) y compara con DINAC/Meteostat.
- NO utiliza PM2.5.
"""
from __future__ import annotations

import os
os.environ.setdefault("OMP_NUM_THREADS", "8")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "8")
os.environ.setdefault("MKL_NUM_THREADS", "8")

from pathlib import Path
import glob
import numpy as np
import pandas as pd
import xarray as xr
from scipy.spatial import cKDTree
from scipy import stats

OUT_BASE = Path("/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FISICA_ATMOSFERICA_H1")
TAB_DIR = OUT_BASE / "tablas"
CACHE_DIR = OUT_BASE / "cache"
TAB_DIR.mkdir(parents=True, exist_ok=True)
CACHE_DIR.mkdir(parents=True, exist_ok=True)

FIRMS_PATH = Path("/home/dbaez/pm25_ml_experiment/03_data_curated/firms_viirs_snpp_curated.parquet")
HYSPLIT_PATH = Path("/home/dbaez/pm25_ml_experiment/03_data_curated/hysplit_asu_48h.parquet")
ERA5_BLH_PATH = Path("/home/dbaez/pm25_ml_experiment/03_data_curated/era5_blh_asu_hourly.parquet")
ERA5_SURF_DIR = Path("/home/dbaez/tesis/data/era5/raw/surface")
DINAC_PATH = Path("/home/dbaez/pm25_ml_experiment/03_data_curated/dinac_meteostat_asu_hourly.parquet")

ASU_LAT, ASU_LON = -25.30, -57.63
R_EARTH_KM = 6371.0088

DEV_START = pd.Timestamp("2019-04-01T00:00:00Z")
DEV_END = pd.Timestamp("2020-05-01T00:00:00Z")


def latlon_to_xyz(lat_deg: np.ndarray, lon_deg: np.ndarray) -> np.ndarray:
    la = np.radians(lat_deg)
    lo = np.radians(lon_deg)
    clat = np.cos(la)
    return np.column_stack([clat * np.cos(lo), clat * np.sin(lo), np.sin(la)])


def chord_from_km(km: float) -> float:
    return 2.0 * np.sin(km / (2.0 * R_EARTH_KM))


def compute_hysplit_firms_exposure():
    print("[3A] Calculando exposicion HYSPLIT x FIRMS (2019-2020, todas las alturas)...")
    # 1. Cargar FIRMS 2018-12-25 a 2021-01-05 (type == 0, deduplicado)
    fcols = ["datetime_utc", "latitude", "longitude", "frp", "type", "daynight", "bright_ti4"]
    firms = pd.read_parquet(FIRMS_PATH, columns=fcols)
    firms["datetime_utc"] = pd.to_datetime(firms["datetime_utc"], utc=True)
    firms = firms[(firms["type"] == 0) &
                  (firms["datetime_utc"] >= "2018-12-25T00:00:00Z") &
                  (firms["datetime_utc"] < "2021-01-05T00:00:00Z")]
    firms = firms.drop_duplicates(subset=fcols).reset_index(drop=True)
    firms["hour_idx"] = (firms["datetime_utc"].astype("int64") // 3_600_000_000_000).astype(np.int64)
    firms["day_idx"] = (firms["datetime_utc"].astype("int64") // 86_400_000_000_000).astype(np.int64)
    firms_xyz = latlon_to_xyz(firms["latitude"].to_numpy(), firms["longitude"].to_numpy())
    firms_frp = firms["frp"].to_numpy(dtype=np.float64)
    firms_h = firms["hour_idx"].to_numpy()
    print(f"  FIRMS 2019-2020 type==0 dedup: {len(firms):,} detecciones")

    # Indice por dia para construir KDTree por ventana movil de 3 dias (rapidisimo y exacto)
    day_groups = {}
    for d, idxs in firms.groupby("day_idx").indices.items():
        day_groups[int(d)] = idxs

    # 2. Cargar HYSPLIT 2019-2020 (todas las alturas)
    hy = pd.read_parquet(HYSPLIT_PATH, columns=["t0", "start_height_m", "age_h", "datetime", "latitude", "longitude"])
    hy["t0"] = pd.to_datetime(hy["t0"], utc=True)
    hy["datetime"] = pd.to_datetime(hy["datetime"], utc=True)
    hy = hy[(hy["t0"] >= "2019-01-01T00:00:00Z") & (hy["t0"] < "2021-01-01T00:00:00Z")].copy()
    heights = sorted(hy["start_height_m"].unique().tolist())
    print(f"  HYSPLIT 2019-2020: {len(hy):,} puntos, alturas={heights}")

    hy["t0_h"] = (hy["t0"].astype("int64") // 3_600_000_000_000).astype(np.int64)
    hy["s_h"] = (hy["datetime"].astype("int64") // 3_600_000_000_000).astype(np.int64)
    hy["s_day"] = (hy["datetime"].astype("int64") // 86_400_000_000_000).astype(np.int64)
    hy_xyz = latlon_to_xyz(hy["latitude"].to_numpy(), hy["longitude"].to_numpy())

    r50_chord = chord_from_km(50.0)
    r100_chord = chord_from_km(100.0)

    # Arreglos por punto de trayectoria: conteo y FRP para (causal_24h, centrada_12h) x (50km, 100km) + ponderado
    n_hy = len(hy)
    res_cols = {
        "c24_n_r50": np.zeros(n_hy, dtype=np.int32),
        "c24_frp_r50": np.zeros(n_hy, dtype=np.float64),
        "c24_n_r100": np.zeros(n_hy, dtype=np.int32),
        "c24_frp_r100": np.zeros(n_hy, dtype=np.float64),
        "c24_wfrp_r100": np.zeros(n_hy, dtype=np.float64),
        "pm12_n_r50": np.zeros(n_hy, dtype=np.int32),
        "pm12_frp_r50": np.zeros(n_hy, dtype=np.float64),
        "pm12_n_r100": np.zeros(n_hy, dtype=np.int32),
        "pm12_frp_r100": np.zeros(n_hy, dtype=np.float64),
        "pm12_wfrp_r100": np.zeros(n_hy, dtype=np.float64),
    }

    s_h_arr = hy["s_h"].to_numpy()
    t0_h_arr = hy["t0_h"].to_numpy()
    age_abs_arr = np.abs(hy["age_h"].to_numpy(dtype=np.float64))

    # Agrupar puntos HYSPLIT por s_day para consultar KDTree construido sobre [s_day-2 .. s_day+1]
    # Vectorizado 100% exacto con np.bincount (sin bucle Python sobre 2.57M puntos)
    hy_day_groups = hy.groupby("s_day").indices
    n_days = len(hy_day_groups)
    for step_d, (d_idx, pt_indices) in enumerate(sorted(hy_day_groups.items()), 1):
        cand_lists = [day_groups[k] for k in (d_idx - 2, d_idx - 1, d_idx, d_idx + 1) if k in day_groups]
        if not cand_lists:
            continue
        f_idx = np.concatenate(cand_lists)
        tree = cKDTree(firms_xyz[f_idx])
        pts_xyz = hy_xyz[pt_indices]
        nbrs_list = tree.query_ball_point(pts_xyz, r=r100_chord, workers=8)

        lengths = np.fromiter((len(x) for x in nbrs_list), dtype=np.int64, count=len(nbrs_list))
        tot_pairs = int(lengths.sum())
        if tot_pairs == 0:
            continue

        n_pts_d = len(pt_indices)
        pt_local = np.repeat(np.arange(n_pts_d, dtype=np.int64), lengths)
        f_local = np.concatenate([np.asarray(x, dtype=np.int64) for x in nbrs_list if x])

        f_h_sub = firms_h[f_idx][f_local]
        f_frp_sub = firms_frp[f_idx][f_local]
        sh_rep = s_h_arr[pt_indices][pt_local]
        t0h_rep = t0_h_arr[pt_indices][pt_local]
        dt_diff = f_h_sub - sh_rep

        # Filtrar primero por ventana temporal maxima ([-24, +12]) antes de calcular distancias exactas
        m_any = ((dt_diff >= -24) & (dt_diff <= 0) & (f_h_sub <= t0h_rep)) | ((dt_diff >= -12) & (dt_diff <= 12))
        if not np.any(m_any):
            continue

        pt_local = pt_local[m_any]
        f_local = f_local[m_any]
        f_h_sub = f_h_sub[m_any]
        f_frp_sub = f_frp_sub[m_any]
        dt_diff = dt_diff[m_any]
        t0h_rep = t0h_rep[m_any]

        diff_xyz = firms_xyz[f_idx][f_local] - pts_xyz[pt_local]
        chord = np.sqrt(np.einsum("ij,ij->i", diff_xyz, diff_xyz))
        dist_km = 2.0 * R_EARTH_KM * np.arcsin(np.clip(chord * 0.5, 0.0, 1.0))
        in_r50 = dist_km <= 50.0
        w_tot = np.exp(-dist_km / 50.0) * np.exp(-age_abs_arr[pt_indices][pt_local] / 24.0)
        wfrp = f_frp_sub * w_tot

        # (a) Causal [-24h, 0] respecto de s y estrictamente <= t0
        m_c24 = (dt_diff >= -24) & (dt_diff <= 0) & (f_h_sub <= t0h_rep)
        if np.any(m_c24):
            p_c = pt_local[m_c24]
            res_cols["c24_n_r100"][pt_indices] = np.bincount(p_c, minlength=n_pts_d)
            res_cols["c24_frp_r100"][pt_indices] = np.bincount(p_c, weights=f_frp_sub[m_c24], minlength=n_pts_d)
            res_cols["c24_wfrp_r100"][pt_indices] = np.bincount(p_c, weights=wfrp[m_c24], minlength=n_pts_d)
            m_c24_50 = m_c24 & in_r50
            if np.any(m_c24_50):
                p_c50 = pt_local[m_c24_50]
                res_cols["c24_n_r50"][pt_indices] = np.bincount(p_c50, minlength=n_pts_d)
                res_cols["c24_frp_r50"][pt_indices] = np.bincount(p_c50, weights=f_frp_sub[m_c24_50], minlength=n_pts_d)

        # (b) Centrada [-12h, +12h] respecto de s
        m_pm12 = (dt_diff >= -12) & (dt_diff <= 12)
        if np.any(m_pm12):
            p_m = pt_local[m_pm12]
            res_cols["pm12_n_r100"][pt_indices] = np.bincount(p_m, minlength=n_pts_d)
            res_cols["pm12_frp_r100"][pt_indices] = np.bincount(p_m, weights=f_frp_sub[m_pm12], minlength=n_pts_d)
            res_cols["pm12_wfrp_r100"][pt_indices] = np.bincount(p_m, weights=wfrp[m_pm12], minlength=n_pts_d)
            m_pm12_50 = m_pm12 & in_r50
            if np.any(m_pm12_50):
                p_m50 = pt_local[m_pm12_50]
                res_cols["pm12_n_r50"][pt_indices] = np.bincount(p_m50, minlength=n_pts_d)
                res_cols["pm12_frp_r50"][pt_indices] = np.bincount(p_m50, weights=f_frp_sub[m_pm12_50], minlength=n_pts_d)

        if step_d % 150 == 0 or step_d == n_days:
            print(f"    progreso HYSPLITxFIRMS: {step_d}/{n_days} dias", flush=True)

    for k, arr in res_cols.items():
        hy[k] = arr

    # Agregar por (t0, start_height_m) separando por bandas de antiguedad: 0-12h, 12-24h, 24-48h y total 0-48h
    hy["banda"] = np.select(
        [hy["age_h"] >= -12, hy["age_h"] >= -24],
        ["0_12h", "12_24h"],
        default="24_48h",
    )
    agg_cols = list(res_cols.keys())
    tot = hy.groupby(["t0", "start_height_m"])[agg_cols].sum().reset_index()

    # Bandas especificas para frp_r50, frp_r100, wfrp_r100 (ambas convenciones)
    band_piv = hy.groupby(["t0", "start_height_m", "banda"])[
        ["c24_frp_r50", "c24_frp_r100", "c24_wfrp_r100", "pm12_frp_r50", "pm12_frp_r100", "pm12_wfrp_r100"]
    ].sum().unstack("banda", fill_value=0.0)
    band_piv.columns = [f"{c}_{b}" for c, b in band_piv.columns]
    band_piv = band_piv.reset_index()

    exp_df = tot.merge(band_piv, on=["t0", "start_height_m"], how="left")
    exp_df.to_parquet(CACHE_DIR / "hysplit_firms_exposure_hourly_2019_2020.parquet", index=False)

    # Tabla resumen comparativa causal_24h vs centrada_12h por altura y periodo
    comp_rows = []
    for pname, t0_p, t1_p in [("2019_2020", pd.Timestamp("2019-01-01T00:00:00Z"), pd.Timestamp("2021-01-01T00:00:00Z")),
                              ("desarrollo_completo", DEV_START, DEV_END)]:
        sub = exp_df[(exp_df["t0"] >= t0_p) & (exp_df["t0"] < t1_p)]
        for h in heights:
            sh = sub[sub["start_height_m"] == h]
            for rad in ("r50", "r100"):
                c1 = f"c24_frp_{rad}"
                c2 = f"pm12_frp_{rad}"
                rho = float(stats.spearmanr(sh[c1], sh[c2]).statistic)
                comp_rows.append({
                    "periodo": pname,
                    "start_height_m": int(h),
                    "radio": rad,
                    "n_horas": len(sh),
                    "pct_horas_pos_c24": round(100.0 * float((sh[c1] > 0).mean()), 2),
                    "pct_horas_pos_pm12": round(100.0 * float((sh[c2] > 0).mean()), 2),
                    "frp_p50_c24": round(float(sh[c1].median()), 2),
                    "frp_p90_c24": round(float(sh[c1].quantile(0.90)), 2),
                    "frp_p90_pm12": round(float(sh[c2].quantile(0.90)), 2),
                    "spearman_c24_vs_pm12": round(rho, 4),
                    "pct_frp_0_12h_c24": round(100.0 * float(sh[f"c24_frp_{rad}_0_12h"].sum() / max(sh[c1].sum(), 1e-9)), 2),
                    "pct_frp_12_24h_c24": round(100.0 * float(sh[f"c24_frp_{rad}_12_24h"].sum() / max(sh[c1].sum(), 1e-9)), 2),
                    "pct_frp_24_48h_c24": round(100.0 * float(sh[f"c24_frp_{rad}_24_48h"].sum() / max(sh[c1].sum(), 1e-9)), 2),
                })
    pd.DataFrame(comp_rows).to_csv(TAB_DIR / "03_exposicion_hysplit_firms_resumen.tsv", sep="\t", index=False)
    print("  [3A] Exposicion HYSPLIT x FIRMS guardada.")


def extract_era5_and_dinac():
    print("[3B] Extrayendo ERA5 superficie (2019-2020), ERA5 BLH (2019-2025) y DINAC/Meteostat...")
    # 1. ERA5 superficie 2019-2020 en celda mas cercana a Asuncion (-25.30, -57.63)
    nc_files = sorted(glob.glob(str(ERA5_SURF_DIR / "era5_surface_*.nc")))
    parts = []
    era5_vars_found = None
    era5_lat = era5_lon = None
    for nf in nc_files:
        ds = xr.open_dataset(nf)
        if era5_vars_found is None:
            era5_vars_found = list(ds.data_vars)
        pt = ds.sel(latitude=ASU_LAT, longitude=ASU_LON, method="nearest")
        if era5_lat is None:
            era5_lat = float(pt["latitude"].values)
            era5_lon = float(pt["longitude"].values)
        df_m = pt.to_dataframe().reset_index()
        tcol = "valid_time" if "valid_time" in df_m.columns else "time"
        df_m["datetime_utc"] = pd.to_datetime(df_m[tcol], utc=True)
        keep = ["datetime_utc"] + [v for v in ("u10", "v10", "sp", "t2m", "blh", "d2m", "tp") if v in df_m.columns]
        parts.append(df_m[keep])
        ds.close()

    era5 = pd.concat(parts, ignore_index=True).sort_values("datetime_utc").drop_duplicates("datetime_utc").reset_index(drop=True)
    era5["era5_temp_c"] = era5["t2m"] - 273.15
    era5["era5_sp_hpa"] = era5["sp"] / 100.0
    era5["era5_wspd_ms"] = np.sqrt(era5["u10"] ** 2 + era5["v10"] ** 2)
    era5["era5_wdir_deg"] = (np.degrees(np.arctan2(-era5["u10"], -era5["v10"])) + 360.0) % 360.0
    era5 = era5.rename(columns={"blh": "era5_blh_m", "u10": "era5_u10_ms", "v10": "era5_v10_ms"})

    # 2. ERA5 BLH 2019-2025 (nota: 2022 ausente en era5_blh_asu_hourly.parquet)
    blh_all = pd.read_parquet(ERA5_BLH_PATH)
    blh_all["datetime_utc"] = pd.to_datetime(blh_all["datetime_utc"], utc=True)
    years_blh = sorted(blh_all["datetime_utc"].dt.year.unique().tolist())

    # 3. DINAC / Meteostat curado
    dinac = pd.read_parquet(DINAC_PATH)
    dinac["datetime_utc"] = pd.to_datetime(dinac["datetime_utc"], utc=True)
    dinac["dinac_wspd_ms"] = dinac["wind_speed_kmh"] / 3.6
    # Acumulados previos de precipitacion DINAC (1h, 6h, 24h) estrictamente causales
    dinac = dinac.sort_values("datetime_utc").reset_index(drop=True)
    prcp = dinac["precipitation_mm"].fillna(0.0)
    dinac["dinac_prcp_1h_mm"] = dinac["precipitation_mm"]
    dinac["dinac_prcp_6h_mm"] = prcp.rolling(6, min_periods=1).sum()
    dinac["dinac_prcp_24h_mm"] = prcp.rolling(24, min_periods=1).sum()

    # Unir ERA5 2019-2020 + DINAC 2019-2020
    meteo = era5.merge(
        dinac[["datetime_utc", "temperature_c", "dinac_wspd_ms", "wind_direction_deg",
               "pressure_hpa", "dinac_prcp_1h_mm", "dinac_prcp_6h_mm", "dinac_prcp_24h_mm",
               "has_missing_wind_direction"]],
        on="datetime_utc",
        how="outer",
    ).sort_values("datetime_utc")
    meteo_1920 = meteo[(meteo["datetime_utc"] >= "2019-01-01T00:00:00Z") & (meteo["datetime_utc"] < "2021-01-01T00:00:00Z")].copy()
    meteo_1920.to_parquet(CACHE_DIR / "meteo_era5_dinac_hourly_2019_2020.parquet", index=False)

    # Auditoria y contraste ERA5 vs DINAC/Meteostat
    contrast_rows = []
    for pname, t0_p, t1_p in [("2019_2020", pd.Timestamp("2019-01-01T00:00:00Z"), pd.Timestamp("2021-01-01T00:00:00Z")),
                              ("desarrollo_completo", DEV_START, DEV_END)]:
        sub = meteo_1920[(meteo_1920["datetime_utc"] >= t0_p) & (meteo_1920["datetime_utc"] < t1_p)]
        for label, c_e, c_d in [
            ("temperatura_C", "era5_temp_c", "temperature_c"),
            ("viento_ms", "era5_wspd_ms", "dinac_wspd_ms"),
            ("presion_hPa", "era5_sp_hpa", "pressure_hpa"),
        ]:
            ok = sub[[c_e, c_d]].dropna()
            diff = ok[c_e] - ok[c_d]
            contrast_rows.append({
                "periodo": pname,
                "variable": label,
                "n_horas_calendario": len(sub),
                "n_pares_comunes": len(ok),
                "pct_faltante_dinac": round(100.0 * float(sub[c_d].isna().mean()), 2),
                "bias_era5_menos_dinac": round(float(diff.mean()), 3),
                "mae_era5_vs_dinac": round(float(diff.abs().mean()), 3),
                "pearson_r": round(float(stats.pearsonr(ok[c_e], ok[c_d]).statistic), 4),
                "spearman_rho": round(float(stats.spearmanr(ok[c_e], ok[c_d]).statistic), 4),
            })
        # Precipitacion DINAC (nota: tp ausente en era5_surface_*.nc locales)
        pr = sub["dinac_prcp_1h_mm"]
        contrast_rows.append({
            "periodo": pname,
            "variable": "precipitacion_dinac_1h_mm (tp ausente en ERA5 local)",
            "n_horas_calendario": len(sub),
            "n_pares_comunes": int(pr.notna().sum()),
            "pct_faltante_dinac": round(100.0 * float(pr.isna().mean()), 2),
            "bias_era5_menos_dinac": np.nan,
            "mae_era5_vs_dinac": np.nan,
            "pearson_r": np.nan,
            "spearman_rho": np.nan,
        })
    pd.DataFrame(contrast_rows).to_csv(TAB_DIR / "03_contraste_era5_dinac.tsv", sep="\t", index=False)

    # Ciclo diurno y estacional de BLH, viento y precipitacion (2019-2020 y 2019-2025 para BLH)
    meteo_1920["hour_utc"] = meteo_1920["datetime_utc"].dt.hour
    meteo_1920["month"] = meteo_1920["datetime_utc"].dt.month
    meteo_1920["semestre"] = np.where(meteo_1920["month"].isin([4, 5, 6, 7, 8, 9]), "frio_abr_sep", "calido_oct_mar")
    diurno = meteo_1920.groupby(["semestre", "hour_utc"]).agg(
        n_horas=("era5_blh_m", "count"),
        blh_p50_m=("era5_blh_m", "median"),
        blh_mean_m=("era5_blh_m", "mean"),
        blh_p25_m=("era5_blh_m", lambda s: s.quantile(0.25)),
        blh_p75_m=("era5_blh_m", lambda s: s.quantile(0.75)),
        era5_wspd_p50_ms=("era5_wspd_ms", "median"),
        dinac_wspd_p50_ms=("dinac_wspd_ms", "median"),
        prcp_pct_horas_pos=("dinac_prcp_1h_mm", lambda s: 100.0 * float((s > 0).mean())),
    ).reset_index()
    diurno.to_csv(TAB_DIR / "03_meteo_ciclo_diurno_semestral_2019_2020.tsv", sep="\t", index=False)

    # Resumen mensual de BLH 2019-2025 (anotando 2022 ausente)
    blh_all["ym"] = blh_all["datetime_utc"].dt.strftime("%Y-%m")
    blh_m = blh_all.groupby("ym")["blh_m"].agg(
        n_horas="count", mean="mean", p25=lambda s: s.quantile(0.25), p50="median", p75=lambda s: s.quantile(0.75)
    ).reset_index()
    blh_m.to_csv(TAB_DIR / "03_era5_blh_mensual_2019_2025_sin2022.tsv", sep="\t", index=False)

    print(f"  [3B] ERA5 surface vars={era5_vars_found} (punto {era5_lat}, {era5_lon}); ERA5 BLH anios={years_blh} (2022 ausente).")


if __name__ == "__main__":
    compute_hysplit_firms_exposure()
    extract_era5_and_dinac()
    print("Bloque 3 COMPLETADO.")
