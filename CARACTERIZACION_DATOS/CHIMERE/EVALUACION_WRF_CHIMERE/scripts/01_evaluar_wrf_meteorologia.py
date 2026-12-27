#!/usr/bin/env python3
"""
Bloque A — Verificación meteorológica homogénea WRF (2019-2020 E01-E15 y sep. 2024).
- Extrae T2, RH2, MSLP, U10/V10 rotados (COSALPHA/SINALPHA) y PBLH en Asunción (WMO 86218)
  desde cluster y compute-0-0 (solo lectura, sin copiar archivos).
- Contrasta contra dinac_meteostat_asu_hourly.parquet y era5_blh_asu_hourly.parquet
  separando explícitamente E01-E10 (desarrollo) y E11-E15 (prueba), deduplicando 2019-09-12.
- Para septiembre 2024 cuantifica las 2 correcciones respecto de ARGENCON 2026:
  (1) PSFC -> MSLP en Asunción y (2) rotación geográfica COSALPHA/SINALPHA en Asunción y MADES.
"""

import json
import pathlib
import subprocess
import numpy as np
import pandas as pd
import netCDF4 as nc
from scipy.stats import pearsonr

OUT_ROOT = pathlib.Path(__file__).resolve().parents[1]
TAB_DIR = OUT_ROOT / "tablas"
TAB_DIR.mkdir(parents=True, exist_ok=True)

EPISODIOS_TSV = pathlib.Path(
    "/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/GFAS/OPENCODE/tablas/episodios_e01_e15.tsv"
)
METEO_PARQUET = pathlib.Path(
    "/home/dbaez/pm25_ml_experiment/03_data_curated/dinac_meteostat_asu_hourly.parquet"
)
ERA5_BLH_PARQUET = pathlib.Path(
    "/home/dbaez/pm25_ml_experiment/03_data_curated/era5_blh_asu_hourly.parquet"
)
WRF_2024_DIR = pathlib.Path(
    "/opt/apps/chimere/projects/paraguay_fire_2024/06_wrf/WRF_FNL_FULL"
)
VAL_MET_2024 = pathlib.Path(
    "/opt/apps/chimere/projects/paraguay_fire_2024/04_data_processed/validation/meteorology"
)

ASU_LAT, ASU_LON = -25.2399, -57.5191  # WMO 86218 Silvio Pettirossi

# Mapeo de dónde reside cada episodio WRF (verificado en WRF UNIDAD_01)
CLUSTER_EPS = {"E08", "E09", "E10", "E11", "E12", "E13"}
COMPUTE_EPS = {"E01", "E02", "E03", "E04", "E05", "E06", "E07", "E14", "E15"}


def wrf_derived_point(ds, iy, ix):
    """Extrae serie temporal de un wrfout en (iy, ix) con variables derivadas homogéneas."""
    times_raw = ds.variables["Times"][:]
    times = ["".join(c.decode("utf-8") for c in row).replace("_", " ") for row in times_raw]
    t2 = ds.variables["T2"][:, iy, ix].astype(np.float64)  # K
    q2 = ds.variables["Q2"][:, iy, ix].astype(np.float64)  # kg/kg
    psfc = ds.variables["PSFC"][:, iy, ix].astype(np.float64)  # Pa
    u10 = ds.variables["U10"][:, iy, ix].astype(np.float64)
    v10 = ds.variables["V10"][:, iy, ix].astype(np.float64)
    cosa = ds.variables["COSALPHA"][:, iy, ix].astype(np.float64)
    sina = ds.variables["SINALPHA"][:, iy, ix].astype(np.float64)
    hgt = ds.variables["HGT"][:, iy, ix].astype(np.float64)  # m
    pblh = ds.variables["PBLH"][:, iy, ix].astype(np.float64)  # m

    # Rotación WRF -> geográfico (este, norte)
    u_earth = u10 * cosa - v10 * sina
    v_earth = u10 * sina + v10 * cosa
    wspd = np.hypot(u_earth, v_earth)
    wdir_rot = (np.rad2deg(np.arctan2(-u_earth, -v_earth)) + 360.0) % 360.0
    wdir_raw = (np.rad2deg(np.arctan2(-u10, -v10)) + 360.0) % 360.0

    # RH2 (%) usando fórmula Bolton/WRF
    t_c = t2 - 273.15
    es = 611.2 * np.exp(17.67 * t_c / (t_c + 243.5))  # Pa
    e = q2 * psfc / (0.622 + 0.378 * q2)
    rh2 = np.clip(100.0 * e / es, 0.0, 100.0)

    # MSLP (hPa): reducción hipsométrica estándar con temperatura virtual media (gamma=0.0065 K/m)
    tv = t2 * (1.0 + 0.61 * q2)
    tv_mean = tv + 0.5 * 0.0065 * hgt
    mslp_hpa = (psfc / 100.0) * np.exp(9.80665 * hgt / (287.05 * tv_mean))
    psfc_hpa = psfc / 100.0

    rows = []
    for k, ts in enumerate(times):
        rows.append(
            {
                "datetime_utc": ts,
                "t2_c": float(t_c[k]),
                "rh2_pct": float(rh2[k]),
                "psfc_hpa": float(psfc_hpa[k]),
                "mslp_hpa": float(mslp_hpa[k]),
                "wspd_ms": float(wspd[k]),
                "wdir_rot_deg": float(wdir_rot[k]),
                "u10_earth_ms": float(u_earth[k]),
                "v10_earth_ms": float(v_earth[k]),
                "wdir_raw_deg": float(wdir_raw[k]),
                "pblh_m": float(pblh[k]),
                "hgt_m": float(hgt[k]),
                "cosalpha": float(cosa[k]),
                "sinalpha": float(sina[k]),
            }
        )
    return rows


def extract_wrf_episode_local(ep_code):
    base = pathlib.Path("/opt/apps/chimere/projects/paraguay_fire_2024/06_wrf/WRF_EPISODIC_2019_2020")
    ep_dirs = sorted(base.glob(f"{ep_code}_*"))
    if not ep_dirs:
        return []
    # Preferir run/ (en E12 verificar si rebuild tiene los últimos días)
    files_by_name = {}
    for sub in ["rebuild", "run"]:
        d = ep_dirs[0] / sub
        if d.exists():
            for f in sorted(d.glob("wrfout_d01_*")):
                if f.name.endswith(".partial"):
                    continue
                files_by_name[f.name] = f
    all_rows = []
    iy = ix = None
    for fname in sorted(files_by_name):
        with nc.Dataset(files_by_name[fname]) as ds:
            if iy is None:
                xlat = ds.variables["XLAT"][0]
                xlon = ds.variables["XLONG"][0]
                d2 = (xlat - ASU_LAT) ** 2 + (xlon - ASU_LON) ** 2
                iy, ix = np.unravel_index(np.argmin(d2), d2.shape)
            all_rows.extend(wrf_derived_point(ds, iy, ix))
    return all_rows


def extract_wrf_episodes_compute(ep_codes):
    """Extrae en una sola llamada SSH solo lectura los episodios en compute-0-0."""
    remote_script = f"""
import json, pathlib, numpy as np, netCDF4 as nc
ASU_LAT, ASU_LON = {ASU_LAT}, {ASU_LON}
base = pathlib.Path("/opt/apps/chimere/projects/paraguay_fire_2024/06_wrf/WRF_EPISODIC_2019_2020")
out = {{}}
for ep in {sorted(ep_codes)!r}:
    ep_dirs = sorted(base.glob(f"{{ep}}_*"))
    if not ep_dirs:
        out[ep] = []
        continue
    files = sorted([f for f in (ep_dirs[0] / "run").glob("wrfout_d01_*") if not f.name.endswith(".partial")])
    rows = []
    iy = ix = None
    for fp in files:
        with nc.Dataset(fp) as ds:
            if iy is None:
                xlat = ds.variables["XLAT"][0]; xlon = ds.variables["XLONG"][0]
                iy, ix = np.unravel_index(np.argmin((xlat - ASU_LAT)**2 + (xlon - ASU_LON)**2), xlat.shape)
            times_raw = ds.variables["Times"][:]
            times = ["".join(c.decode("utf-8") for c in row).replace("_", " ") for row in times_raw]
            t2 = ds.variables["T2"][:, iy, ix].astype(np.float64)
            q2 = ds.variables["Q2"][:, iy, ix].astype(np.float64)
            psfc = ds.variables["PSFC"][:, iy, ix].astype(np.float64)
            u10 = ds.variables["U10"][:, iy, ix].astype(np.float64)
            v10 = ds.variables["V10"][:, iy, ix].astype(np.float64)
            cosa = ds.variables["COSALPHA"][:, iy, ix].astype(np.float64)
            sina = ds.variables["SINALPHA"][:, iy, ix].astype(np.float64)
            hgt = ds.variables["HGT"][:, iy, ix].astype(np.float64)
            pblh = ds.variables["PBLH"][:, iy, ix].astype(np.float64)
            u_e = u10*cosa - v10*sina; v_e = u10*sina + v10*cosa
            wspd = np.hypot(u_e, v_e)
            wdir_rot = (np.rad2deg(np.arctan2(-u_e, -v_e)) + 360.0) % 360.0
            wdir_raw = (np.rad2deg(np.arctan2(-u10, -v10)) + 360.0) % 360.0
            t_c = t2 - 273.15
            es = 611.2 * np.exp(17.67 * t_c / (t_c + 243.5))
            rh2 = np.clip(100.0 * (q2 * psfc / (0.622 + 0.378 * q2)) / es, 0.0, 100.0)
            tv = t2 * (1.0 + 0.61 * q2)
            mslp = (psfc / 100.0) * np.exp(9.80665 * hgt / (287.05 * (tv + 0.5*0.0065*hgt)))
            for k, ts in enumerate(times):
                rows.append({{
                    "datetime_utc": ts, "t2_c": float(t_c[k]), "rh2_pct": float(rh2[k]),
                    "psfc_hpa": float(psfc[k]/100.0), "mslp_hpa": float(mslp[k]),
                    "wspd_ms": float(wspd[k]), "wdir_rot_deg": float(wdir_rot[k]),
                "u10_earth_ms": float(u_earth[k]),
                "v10_earth_ms": float(v_earth[k]),
                    "wdir_raw_deg": float(wdir_raw[k]), "pblh_m": float(pblh[k]),
                    "hgt_m": float(hgt[k])
                }})
    out[ep] = rows
print(json.dumps(out))
"""
    res = subprocess.run(
        [
            "ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "compute-0-0",
            "/home/dbaez/env/miniconda3/envs/chimere-analysis/bin/python", "-"
        ],
        input=remote_script, capture_output=True, text=True, check=True
    )
    return json.loads(res.stdout)


def scalar_metrics(mod, obs):
    ok = np.isfinite(mod) & np.isfinite(obs)
    m, o = mod[ok], obs[ok]
    if len(m) < 3:
        return {"n": len(m), "bias": np.nan, "mae": np.nan, "rmse": np.nan, "r": np.nan}
    diff = m - o
    return {
        "n": int(len(m)),
        "bias": round(float(np.mean(diff)), 3),
        "mae": round(float(np.mean(np.abs(diff))), 3),
        "rmse": round(float(np.sqrt(np.mean(diff ** 2))), 3),
        "r": round(float(pearsonr(m, o)[0]), 4) if np.std(m) > 0 and np.std(o) > 0 else np.nan,
    }


def angular_mae(mod_deg, obs_deg, obs_wspd, calm_thr=0.5):
    ok = np.isfinite(mod_deg) & np.isfinite(obs_deg) & np.isfinite(obs_wspd) & (obs_wspd >= calm_thr)
    if ok.sum() < 3:
        return int(ok.sum()), np.nan
    d = ((mod_deg[ok] - obs_deg[ok] + 180.0) % 360.0) - 180.0
    return int(ok.sum()), round(float(np.mean(np.abs(d))), 2)


def run_2019_2020():
    ep_df = pd.read_csv(EPISODIOS_TSV, sep="\t")
    obs_met = pd.read_parquet(METEO_PARQUET)
    tcol_m = [c for c in obs_met.columns if "time" in c.lower() or "date" in c.lower()][0]
    obs_met["dt"] = pd.to_datetime(obs_met[tcol_m], utc=True)
    obs_met = obs_met.set_index("dt")

    era5 = pd.read_parquet(ERA5_BLH_PARQUET)
    tcol_e = [c for c in era5.columns if "time" in c.lower() or "date" in c.lower()][0]
    era5["dt"] = pd.to_datetime(era5[tcol_e], utc=True)
    blh_col = [c for c in era5.columns if "blh" in c.lower()][0]
    era5 = era5.set_index("dt")[blh_col]

    # Detectar nombres exactos de columnas en dinac_meteostat_asu_hourly.parquet
    print("Meteostat cols:", list(obs_met.columns))

    comp_data = extract_wrf_episodes_compute(COMPUTE_EPS)
    all_ep_dfs = []
    rows_out = []

    for _, er in ep_df.iterrows():
        ep = er["episodio"]
        d0 = pd.Timestamp(er["inicio"], tz="UTC")
        d1 = pd.Timestamp(er["fin_exclusivo"], tz="UTC")
        part = "desarrollo_E01_E10" if int(ep[1:]) <= 10 else "prueba_E11_E15"

        raw_rows = extract_wrf_episode_local(ep) if ep in CLUSTER_EPS else comp_data.get(ep, [])
        wdf = pd.DataFrame(raw_rows)
        wdf["dt"] = pd.to_datetime(wdf["datetime_utc"], utc=True)
        wdf = wdf.drop_duplicates(subset=["dt"]).sort_values("dt")
        wdf = wdf[(wdf["dt"] >= d0) & (wdf["dt"] < d1)].copy()
        wdf["episodio"] = ep
        wdf["particion"] = part

        # Unir con Meteostat y ERA5 BLH
        m = wdf.set_index("dt").join(obs_met, how="left", rsuffix="_obs").join(era5.rename("era5_blh_m"), how="left")
        all_ep_dfs.append(m.reset_index())

        tc = [c for c in obs_met.columns if "temp" in c.lower()][0]
        rh_list = [c for c in obs_met.columns if "rh" in c.lower() or "hum" in c.lower()]
        rhc = rh_list[0] if rh_list else None
        pc = [c for c in obs_met.columns if "pres" in c.lower()][0]
        wsc = [c for c in obs_met.columns if "speed" in c.lower() or "wspd" in c.lower()][0]
        wdc = [c for c in obs_met.columns if "dir" in c.lower() or "wdir" in c.lower()][0]

        obs_wspd = m[wsc].to_numpy(dtype=np.float64)
        if "kmh" in wsc.lower():
            obs_wspd = obs_wspd / 3.6

        mt = scalar_metrics(m["t2_c"].to_numpy(), m[tc].to_numpy(dtype=np.float64))
        mrh = scalar_metrics(m["rh2_pct"].to_numpy(), m[rhc].to_numpy(dtype=np.float64)) if rhc else {"n": 0, "bias": np.nan, "mae": np.nan, "rmse": np.nan, "r": np.nan}
        mp = scalar_metrics(m["mslp_hpa"].to_numpy(), m[pc].to_numpy(dtype=np.float64))
        mws = scalar_metrics(m["wspd_ms"].to_numpy(), obs_wspd)
        n_ang, mae_rot = angular_mae(m["wdir_rot_deg"].to_numpy(), m[wdc].to_numpy(dtype=np.float64), obs_wspd)
        _, mae_raw = angular_mae(m["wdir_raw_deg"].to_numpy(), m[wdc].to_numpy(dtype=np.float64), obs_wspd)
        mblh = scalar_metrics(m["pblh_m"].to_numpy(), m["era5_blh_m"].to_numpy(dtype=np.float64))

        rows_out.append({
            "grupo": ep, "particion": part, "n_horas": len(m),
            "T2_bias_C": mt["bias"], "T2_rmse_C": mt["rmse"], "T2_r": mt["r"],
            "RH2_bias_pct": mrh["bias"], "RH2_rmse_pct": mrh["rmse"], "RH2_r": mrh["r"],
            "MSLP_bias_hPa": mp["bias"], "MSLP_rmse_hPa": mp["rmse"], "MSLP_r": mp["r"],
            "WSPD_bias_ms": mws["bias"], "WSPD_rmse_ms": mws["rmse"], "WSPD_r": mws["r"],
            "WDIR_n_nocalm": n_ang, "WDIR_mae_rot_deg": mae_rot, "WDIR_mae_raw_deg": mae_raw,
            "PBLH_vs_ERA5_bias_m": mblh["bias"], "PBLH_vs_ERA5_rmse_m": mblh["rmse"], "PBLH_vs_ERA5_r": mblh["r"],
        })

    # Agregados deduplicados por timestamp (evita doble conteo 2019-09-12 entre E03 y E04)
    full = pd.concat(all_ep_dfs, ignore_index=True)
    tc = [c for c in obs_met.columns if "temp" in c.lower()][0]
    rh_list = [c for c in obs_met.columns if "rh" in c.lower() or "hum" in c.lower()]
    rhc = rh_list[0] if rh_list else None
    pc = [c for c in obs_met.columns if "pres" in c.lower()][0]
    wsc = [c for c in obs_met.columns if "speed" in c.lower() or "wspd" in c.lower()][0]
    wdc = [c for c in obs_met.columns if "dir" in c.lower() or "wdir" in c.lower()][0]

    for grp_name, sub_df in [
        ("TOTAL_E01_E10_dedup", full[full["particion"] == "desarrollo_E01_E10"].drop_duplicates(subset=["dt"])),
        ("TOTAL_E11_E15_dedup", full[full["particion"] == "prueba_E11_E15"].drop_duplicates(subset=["dt"])),
        ("TOTAL_E01_E15_dedup", full.drop_duplicates(subset=["dt"])),
    ]:
        obs_wspd = sub_df[wsc].to_numpy(dtype=np.float64)
        if "kmh" in wsc.lower():
            obs_wspd = obs_wspd / 3.6
        mt = scalar_metrics(sub_df["t2_c"].to_numpy(), sub_df[tc].to_numpy(dtype=np.float64))
        mrh = scalar_metrics(sub_df["rh2_pct"].to_numpy(), sub_df[rhc].to_numpy(dtype=np.float64)) if rhc else {"n": 0, "bias": np.nan, "mae": np.nan, "rmse": np.nan, "r": np.nan}
        mp = scalar_metrics(sub_df["mslp_hpa"].to_numpy(), sub_df[pc].to_numpy(dtype=np.float64))
        mws = scalar_metrics(sub_df["wspd_ms"].to_numpy(), obs_wspd)
        n_ang, mae_rot = angular_mae(sub_df["wdir_rot_deg"].to_numpy(), sub_df[wdc].to_numpy(dtype=np.float64), obs_wspd)
        _, mae_raw = angular_mae(sub_df["wdir_raw_deg"].to_numpy(), sub_df[wdc].to_numpy(dtype=np.float64), obs_wspd)
        mblh = scalar_metrics(sub_df["pblh_m"].to_numpy(), sub_df["era5_blh_m"].to_numpy(dtype=np.float64))
        rows_out.append({
            "grupo": grp_name, "particion": grp_name, "n_horas": len(sub_df),
            "T2_bias_C": mt["bias"], "T2_rmse_C": mt["rmse"], "T2_r": mt["r"],
            "RH2_bias_pct": mrh["bias"], "RH2_rmse_pct": mrh["rmse"], "RH2_r": mrh["r"],
            "MSLP_bias_hPa": mp["bias"], "MSLP_rmse_hPa": mp["rmse"], "MSLP_r": mp["r"],
            "WSPD_bias_ms": mws["bias"], "WSPD_rmse_ms": mws["rmse"], "WSPD_r": mws["r"],
            "WDIR_n_nocalm": n_ang, "WDIR_mae_rot_deg": mae_rot, "WDIR_mae_raw_deg": mae_raw,
            "PBLH_vs_ERA5_bias_m": mblh["bias"], "PBLH_vs_ERA5_rmse_m": mblh["rmse"], "PBLH_vs_ERA5_r": mblh["r"],
        })

    out_df = pd.DataFrame(rows_out)
    out_df.to_csv(TAB_DIR / "01_wrf_meteo_E01_E15.tsv", sep="\t", index=False)
    print("Guardada tabla 01_wrf_meteo_E01_E15.tsv:", len(out_df), "filas")
    print(out_df.tail(3).to_string(index=False))


def mades_wind_declared_utc(station_path, minimum=6):
    """Viento horario vectorial en UTC; `minimum` solo actúa sobre series subhorarias."""
    start = pd.Timestamp("2024-09-01 04:00Z")
    end = pd.Timestamp("2024-10-01 04:00Z")
    inputs = {}
    for name in ("wind_speed", "wind_direction"):
        series = pd.read_parquet(station_path / f"{name}_2024.parquet")[name]
        if series.index.tz is None:
            raise ValueError(f"Viento sin offset declarado en {station_path}")
        series.index = series.index.tz_convert("UTC")
        series = series.loc[(series.index >= start) & (series.index < end)].dropna()
        if not series.index.is_unique:
            raise ValueError(f"Viento con marcas repetidas en septiembre: {station_path} ({name})")
        inputs[name] = series
    native = pd.DataFrame(inputs).dropna()
    angle = np.deg2rad(native["wind_direction"])
    speed = native["wind_speed"] / 3.6
    vectors = pd.DataFrame({"u": -speed * np.sin(angle), "v": -speed * np.cos(angle)})
    bins = vectors.resample("h")
    mean = bins.mean().dropna()
    if vectors.index.to_series().sort_values().diff().median() < pd.Timedelta(hours=1):
        mean = mean[bins.size().reindex(mean.index) >= minimum]
    return pd.DataFrame({
        "obs_wspd": np.hypot(mean.u, mean.v),
        "obs_wdir": (np.rad2deg(np.arctan2(-mean.u, -mean.v)) + 360) % 360,
        "obs_count": vectors.resample("h").size().reindex(mean.index),
    })


def run_2024_09():
    # Extraer WRF 2024-09 en Asunción (WMO 86218)
    files24 = sorted(WRF_2024_DIR.glob("wrfout_d01_2024-09-*"))
    iy = ix = None
    rows24 = []
    for fp in files24:
        with nc.Dataset(fp) as ds:
            if iy is None:
                xlat = ds.variables["XLAT"][0]
                xlon = ds.variables["XLONG"][0]
                iy, ix = np.unravel_index(np.argmin((xlat - ASU_LAT) ** 2 + (xlon - ASU_LON) ** 2), xlat.shape)
            rows24.extend(wrf_derived_point(ds, iy, ix))
    w24 = pd.DataFrame(rows24)
    w24["dt"] = pd.to_datetime(w24["datetime_utc"], utc=True)
    w24 = w24.drop_duplicates(subset=["dt"]).sort_values("dt").set_index("dt")

    # Cargar CSV de Meteostat 2024-09 usado en ARGENCON
    obs24 = pd.read_csv(VAL_MET_2024 / "meteostat_asu_wrf_202409.csv")
    tcol = [c for c in obs24.columns if "time" in c.lower() or "date" in c.lower()][0]
    obs24["dt"] = pd.to_datetime(obs24[tcol], utc=True)
    obs24 = obs24.set_index("dt")
    print("obs24 cols:", list(obs24.columns))

    era5 = pd.read_parquet(ERA5_BLH_PARQUET)
    tcol_e = [c for c in era5.columns if "time" in c.lower() or "date" in c.lower()][0]
    era5["dt"] = pd.to_datetime(era5[tcol_e], utc=True)
    blh_col = [c for c in era5.columns if "blh" in c.lower()][0]
    era5 = era5.set_index("dt")[blh_col]

    m = w24.join(obs24, how="inner", rsuffix="_obs").join(era5.rename("era5_blh_m"), how="left")

    res_rows = []
    # Presión: PSFC (ARGENCON original) vs MSLP (corregida homogénea)
    p_obs_col = [c for c in obs24.columns if "obs_press" in c.lower() or "pres" in c.lower()][0]
    for label, col in [("Presion_PSFC_ARGENCON_orig", "psfc_hpa"), ("Presion_MSLP_corregida", "mslp_hpa")]:
        mt = scalar_metrics(m[col].to_numpy(), m[p_obs_col].to_numpy(dtype=np.float64))
        res_rows.append({"sitio": "Asuncion_WMO86218", "variable": label, **mt})

    # T2 y WSPD
    t_obs_col = "obs_temperature_c"
    ws_obs_col = "obs_speed_ms"
    wd_obs_col = "obs_direction_deg"
    res_rows.append({"sitio": "Asuncion_WMO86218", "variable": "T2_C", **scalar_metrics(m["t2_c"].to_numpy(), m[t_obs_col].to_numpy(dtype=np.float64))})
    res_rows.append({"sitio": "Asuncion_WMO86218", "variable": "WSPD_ms", **scalar_metrics(m["wspd_ms"].to_numpy(), m[ws_obs_col].to_numpy(dtype=np.float64))})
    n_a, mae_raw = angular_mae(m["wdir_raw_deg"].to_numpy(), m[wd_obs_col].to_numpy(dtype=np.float64), m[ws_obs_col].to_numpy(dtype=np.float64))
    _, mae_rot = angular_mae(m["wdir_rot_deg"].to_numpy(), m[wd_obs_col].to_numpy(dtype=np.float64), m[ws_obs_col].to_numpy(dtype=np.float64))
    res_rows.append({"sitio": "Asuncion_WMO86218", "variable": "WDIR_raw_sin_rotar_deg", "n": n_a, "bias": np.nan, "mae": mae_raw, "rmse": np.nan, "r": np.nan})
    res_rows.append({"sitio": "Asuncion_WMO86218", "variable": "WDIR_rotada_COSALPHA_deg", "n": n_a, "bias": np.nan, "mae": mae_rot, "rmse": np.nan, "r": np.nan})
    res_rows.append({"sitio": "Asuncion_WMO86218", "variable": "PBLH_vs_ERA5_m", **scalar_metrics(m["pblh_m"].to_numpy(), m["era5_blh_m"].to_numpy(dtype=np.float64))})

    # Comprobar ángulo de rotación efectivo en Asunción (arccos(COSALPHA))
    alpha_deg = float(np.rad2deg(np.arctan2(m["sinalpha"].iloc[0], m["cosalpha"].iloc[0])))
    print(f"Ángulo de rotación Lambert en Asunción (WMO 86218): {alpha_deg:.3f} deg | HGT={m['hgt_m'].iloc[0]:.1f} m")

    # Se reconstruye el viento observado a partir de las marcas declaradas
    # y se empareja con WRF ya en UTC y rotado a coordenadas geográficas.
    products = OUT_ROOT / "productos" / "202409" / "viento_pares"
    products.mkdir(parents=True, exist_ok=True)
    raw = pathlib.Path("/home/dbaez/tesis/data/mades/raw")
    mades_coords = {
        "station_02": (-25.272770, -57.611011),
        "station_03": (-25.376899, -57.584752),
        "station_04": (-25.333600, -57.513900),
        "station_05": (-25.510050, -54.632652),
        "station_06": (-25.442667, -54.628304),
        "station_07": (-25.367102, -54.579906),
    }
    wrf_mades = {k: [] for k in mades_coords}
    mades_ij = {}
    for fp in files24:
        with nc.Dataset(fp) as ds:
            if not mades_ij:
                xlat = ds.variables["XLAT"][0]
                xlon = ds.variables["XLONG"][0]
                for st_name, (slat, slon) in mades_coords.items():
                    mades_ij[st_name] = np.unravel_index(np.argmin((xlat - slat) ** 2 + (xlon - slon) ** 2), xlat.shape)
            for st_name, (siy, six) in mades_ij.items():
                wrf_mades[st_name].extend(wrf_derived_point(ds, siy, six))

    for st_name, model_rows in wrf_mades.items():
        sid = int(st_name[-2:])
        obs_s = mades_wind_declared_utc(raw / str(sid))
        w_st = pd.DataFrame(model_rows)
        w_st["dt"] = pd.to_datetime(w_st["datetime_utc"], utc=True)
        w_st = w_st.drop_duplicates(subset=["dt"]).sort_values("dt").set_index("dt")

        joined = obs_s.join(w_st[["wspd_ms", "wdir_rot_deg", "u10_earth_ms", "v10_earth_ms"]], how="inner")
        joined.index.name = "time_utc"
        joined.rename(columns={"obs_wspd": "obs_speed_ms", "obs_wdir": "obs_direction_deg",
                              "wspd_ms": "wrf_speed_ms", "wdir_rot_deg": "wrf_direction_deg",
                              "u10_earth_ms": "wrf_u10_ms", "v10_earth_ms": "wrf_v10_ms"}).to_csv(
            products / f"mades_wrf_wind_{st_name}_202409.csv"
        )
        ms = scalar_metrics(joined["wspd_ms"].to_numpy(dtype=np.float64), joined["obs_wspd"].to_numpy(dtype=np.float64))
        na, mdir = angular_mae(
            joined["wdir_rot_deg"].to_numpy(dtype=np.float64),
            joined["obs_wdir"].to_numpy(dtype=np.float64),
            joined["obs_wspd"].to_numpy(dtype=np.float64),
        )
        res_rows.append({"sitio": f"MADES_{st_name}", "variable": "WSPD_ms_UTC_declarado", **ms})
        res_rows.append({"sitio": f"MADES_{st_name}", "variable": "WDIR_rotada_UTC_declarado_deg", "n": na, "bias": np.nan, "mae": mdir, "rmse": np.nan, "r": np.nan})

    out24 = pd.DataFrame(res_rows)
    out24.to_csv(TAB_DIR / "02_wrf_meteo_202409_correcciones.tsv", sep="\t", index=False)
    print("Guardada tabla 02_wrf_meteo_202409_correcciones.tsv:", len(out24), "filas")
    print(out24.to_string(index=False))


if __name__ == "__main__":
    import sys
    if "--only-202409" not in sys.argv:
        run_2019_2020()
    run_2024_09()
