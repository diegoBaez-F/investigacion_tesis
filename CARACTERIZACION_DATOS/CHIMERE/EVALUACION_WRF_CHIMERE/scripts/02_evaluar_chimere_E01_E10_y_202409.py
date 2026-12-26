#!/usr/bin/env python3
"""
Bloques B1 y B2 — Evaluación CHIMERE (versión consolidada y corregida):
- B1 (2019-2020): evaluación estrictamente sobre E01-E10 (desarrollo_completo,
  < 2020-05-01T00:00:00Z), manteniendo E11-E15 (prueba_principal) sellados.
  Correcciones aplicadas:
    1) Emparejamiento temporal estricto §4.5.4 (ec. 4.11): solo intervalos con
       ambos estados consecutivos C(t_h) y C(t_h + 1h) válidos (sin relleno
       instantáneo en la hora terminal).
    2) Desfases (best_lag_r) calculados sobre desplazamientos de tiempo UTC
       calendario exacto y estrictamente dentro de cada episodio contiguo
       (nunca cruzando huecos ni fronteras entre episodios).
    3) Columna física verdadera integrada mediante espesores hidrostáticos dz_k
       derivados de (a_vcoord, b_vcoord, airm, HGT_M): masa columnar M_col
       (mg/m2), media columnar ponderada por espesor C_col (ug/m3) y fracción
       de masa dentro de la capa límite (pblh).
- B2 (sep. 2024): evaluación separada frente a MADES delimitando con exactitud
  inicio/fin UTC por estación y reportando tanto la ventana completa disponible
  en los CSV (2024-09-01..22, 408 h con brechas) como la subventana de
  referencia ARGENCON (2024-09-01..16).
"""

import json
import pathlib
import subprocess
import numpy as np
import pandas as pd
import netCDF4 as nc
from scipy.stats import pearsonr, spearmanr

OUT_ROOT = pathlib.Path(
    "/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/CHIMERE/EVALUACION_WRF_CHIMERE"
)
TAB_DIR = OUT_ROOT / "tablas"
TAB_DIR.mkdir(parents=True, exist_ok=True)

EPISODIOS_TSV = pathlib.Path(
    "/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/GFAS/OPENCODE/tablas/episodios_e01_e15.tsv"
)
FIUNA_EST_TSV = pathlib.Path(
    "/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FIUNA/CARACTERIZACION_OBSERVACIONAL_MULTIFRACCION_DESARROLLO_2A/estaciones_fiuna.tsv"
)
FIUNA_INT_DIR = pathlib.Path(
    "/home/dbaez/pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_intermedio_propio_v1/D"
)
CHIM_1920_DIR = pathlib.Path(
    "/opt/apps/chimere/projects/paraguay_fire_2024/08_chimere_runs_2019_2020"
)
MADES_2024_DIR = pathlib.Path(
    "/opt/apps/chimere/projects/paraguay_fire_2024/04_data_processed/validation/chemistry/pm25"
)

# Sello estricto 2A: solo E01-E10 (< 2020-05-01 UTC)
DEV_CUTOFF = pd.Timestamp("2020-05-01 00:00:00", tz="UTC")
CLUSTER_CHIM_EPS = {"E08", "E10"}
COMPUTE_CHIM_EPS = {"E01", "E02", "E03", "E04", "E05", "E06", "E07", "E09"}

M_AIR = 0.0289647       # kg/mol
N_AVOG = 6.02214076e23  # 1/mol
G0 = 9.80665            # m/s2


def load_fiuna_cubre6_dev():
    """Reconstruye FIUNA horario cubre_6 estrictamente en desarrollo_completo (< 2020-05-01 UTC)."""
    dfs = []
    t_min = pd.Timestamp("2019-04-01 00:00:00", tz="UTC")
    for st_id in range(1, 12):
        fp = FIUNA_INT_DIR / f"Estacion{st_id}.parquet"
        if not fp.exists():
            continue
        d = pd.read_parquet(
            fp,
            columns=["utc", "pm25"],
            filters=[("utc", ">=", t_min), ("utc", "<", DEV_CUTOFF)],
        )
        d["dt"] = pd.to_datetime(d["utc"], utc=True)
        d["pm25"] = pd.to_numeric(d["pm25"], errors="coerce")
        d = d[np.isfinite(d["pm25"])].copy()
        d["hour_utc"] = d["dt"].dt.floor("h")
        g = d.groupby("hour_utc")["pm25"].agg(n_obs="count", pm25_obs="mean").reset_index()
        g = g[g["n_obs"] >= 6].copy()
        g["station_id"] = st_id
        dfs.append(g)
    out = pd.concat(dfs, ignore_index=True)
    assert out["hour_utc"].max() < DEV_CUTOFF, "Violación del sello desarrollo_completo!"
    print(f"FIUNA cubre_6 desarrollo_completo: {len(out)} horas-estación (max={out['hour_utc'].max()})")
    return out


def compute_column_from_profile(pm_15, am_15, a_vc, b_vc, hgt_m, pblh_t):
    """
    Calcula espesores hidrostáticos dz_k (m), masa columnar M_col (mg/m2),
    concentración media columnar ponderada por espesor C_col (ug/m3) y
    fracción de masa columnar contenida por debajo de pblh.
    pm_15, am_15: shape (T, 15); pblh_t: shape (T,).
    """
    psfc = 101325.0 * np.exp(-float(hgt_m) / 8400.0)
    p_top = a_vc * 100000.0 + b_vc * psfc
    p_bot = np.concatenate(([psfc], p_top[:-1]))
    dp = (p_bot - p_top)[None, :]  # (1, 15) Pa
    rho = am_15 * 1e6 * (M_AIR / N_AVOG)  # kg/m3
    dz = dp / (rho * G0)  # (T, 15) m
    z_top = np.cumsum(dz, axis=1)
    z_bot = z_top - dz

    # Masa por capa: ug/m3 * m = ug/m2 -> *1e-3 = mg/m2
    mass_layers_ugm2 = pm_15 * dz
    m_col_mgm2 = np.sum(mass_layers_ugm2, axis=1) * 1e-3
    c_col_ugm3 = np.sum(mass_layers_ugm2, axis=1) / np.sum(dz, axis=1)

    # Fracción de masa dentro de pblh (solapamiento parcial en la capa que cruza pblh)
    pbl = pblh_t[:, None]
    overlap = np.clip(np.minimum(z_top, pbl) - z_bot, 0.0, dz) / dz
    m_pbl_ugm2 = np.sum(mass_layers_ugm2 * overlap, axis=1)
    tot_ugm2 = np.sum(mass_layers_ugm2, axis=1)
    frac_pbl = np.where(tot_ugm2 > 0, m_pbl_ugm2 / tot_ugm2, np.nan)
    return m_col_mgm2, c_col_ugm3, frac_pbl


def extract_chimere_local(dates_list, stations_coords):
    """Extrae PM25 nivel 1, masa/media columnar hidrostática y pblh de _out.nc en cluster."""
    rows = []
    cell_map = {}
    for d_str in sorted(dates_list):
        fp = CHIM_1920_DIR / f"chim_paraguay_fnl_cams_gfas_{d_str}00_24_out.nc"
        if not fp.exists():
            continue
        with nc.Dataset(fp) as ds:
            if not cell_map:
                nlat = ds.variables["nav_lat"][:]
                nlon = ds.variables["nav_lon"][:]
                for sid, la, lo in stations_coords:
                    iy, ix = np.unravel_index(np.argmin((nlat - la) ** 2 + (nlon - lo) ** 2), nlat.shape)
                    cell_map[sid] = (int(iy), int(ix))
            pm = ds.variables["PM25"][:]
            airm = ds.variables["airm"][:]
            pblh = ds.variables["pblh"][:]
            hgt = ds.variables["HGT_M"][:]
            a_vc = ds.variables["a_vcoord"][:].astype(np.float64)
            b_vc = ds.variables["b_vcoord"][:].astype(np.float64)
            t0_file = pd.Timestamp(f"{d_str[:4]}-{d_str[4:6]}-{d_str[6:8]} 01:00:00", tz="UTC")
            times = [(t0_file + pd.Timedelta(hours=k)).strftime("%Y-%m-%d %H:%M:%S") for k in range(pm.shape[0])]
            for sid, (iy, ix) in cell_map.items():
                pm_s = pm[:, 0, iy, ix].astype(np.float64)
                pm_15 = pm[:, :, iy, ix].astype(np.float64)
                am_15 = airm[:, :, iy, ix].astype(np.float64)
                pbl_s = pblh[:, iy, ix].astype(np.float64)
                m_col, c_col, f_pbl = compute_column_from_profile(
                    pm_15, am_15, a_vc, b_vc, float(hgt[iy, ix]), pbl_s
                )
                for k, ts in enumerate(times):
                    rows.append({
                        "datetime_utc": ts, "station_id": sid, "iy": iy, "ix": ix,
                        "pm25_sfc": float(pm_s[k]),
                        "pm25_col_mean": float(c_col[k]),
                        "pm25_col_mass": float(m_col[k]),
                        "frac_pbl": float(f_pbl[k]),
                    })
    return rows, cell_map


def extract_chimere_compute(dates_list, stations_coords):
    """Extrae vía SSH solo lectura los _out.nc de compute-0-0 para E01-E07 y E09."""
    remote_script = f"""
import json, pathlib, datetime as _dt, numpy as np, netCDF4 as nc
CHIM_DIR = pathlib.Path("/opt/apps/chimere/projects/paraguay_fire_2024/08_chimere_runs_2019_2020")
stations = {stations_coords!r}
dates = {sorted(dates_list)!r}
M_AIR = 0.0289647; N_AVOG = 6.02214076e23; G0 = 9.80665
cell_map = {{}}
rows = []
for d_str in dates:
    fp = CHIM_DIR / f"chim_paraguay_fnl_cams_gfas_{{d_str}}00_24_out.nc"
    if not fp.exists():
        continue
    with nc.Dataset(fp) as ds:
        if not cell_map:
            nlat = ds.variables["nav_lat"][:]; nlon = ds.variables["nav_lon"][:]
            for sid, la, lo in stations:
                iy, ix = np.unravel_index(np.argmin((nlat - la)**2 + (nlon - lo)**2), nlat.shape)
                cell_map[sid] = (int(iy), int(ix))
        pm = ds.variables["PM25"][:]
        airm = ds.variables["airm"][:]
        pblh = ds.variables["pblh"][:]
        hgt = ds.variables["HGT_M"][:]
        a_vc = ds.variables["a_vcoord"][:].astype(np.float64)
        b_vc = ds.variables["b_vcoord"][:].astype(np.float64)
        t0_f = _dt.datetime(int(d_str[:4]), int(d_str[4:6]), int(d_str[6:8]), 1, 0, 0)
        times = [(t0_f + _dt.timedelta(hours=k)).strftime("%Y-%m-%d %H:%M:%S") for k in range(pm.shape[0])]
        for sid, (iy, ix) in cell_map.items():
            pm_s = pm[:, 0, iy, ix].astype(np.float64)
            pm_15 = pm[:, :, iy, ix].astype(np.float64)
            am_15 = airm[:, :, iy, ix].astype(np.float64)
            pbl_s = pblh[:, iy, ix].astype(np.float64)
            psfc = 101325.0 * np.exp(-float(hgt[iy, ix]) / 8400.0)
            p_top = a_vc * 100000.0 + b_vc * psfc
            p_bot = np.concatenate(([psfc], p_top[:-1]))
            dp = (p_bot - p_top)[None, :]
            rho = am_15 * 1e6 * (M_AIR / N_AVOG)
            dz = dp / (rho * G0)
            z_top = np.cumsum(dz, axis=1)
            z_bot = z_top - dz
            mass_layers = pm_15 * dz
            m_col = np.sum(mass_layers, axis=1) * 1e-3
            c_col = np.sum(mass_layers, axis=1) / np.sum(dz, axis=1)
            pbl = pbl_s[:, None]
            ov = np.clip(np.minimum(z_top, pbl) - z_bot, 0.0, dz) / dz
            tot = np.sum(mass_layers, axis=1)
            f_pbl = np.where(tot > 0, np.sum(mass_layers * ov, axis=1) / tot, np.nan)
            for k, ts in enumerate(times):
                rows.append({{
                    "datetime_utc": ts, "station_id": sid, "iy": iy, "ix": ix,
                    "pm25_sfc": float(pm_s[k]),
                    "pm25_col_mean": float(c_col[k]),
                    "pm25_col_mass": float(m_col[k]),
                    "frac_pbl": float(f_pbl[k]),
                }})
print(json.dumps(rows))
"""
    res = subprocess.run(
        [
            "ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15", "compute-0-0",
            "/home/dbaez/env/miniconda3/envs/chimere-analysis/bin/python", "-",
        ],
        input=remote_script, capture_output=True, text=True, check=True,
    )
    return json.loads(res.stdout)


def eval_metrics(mod, obs):
    ok = np.isfinite(mod) & np.isfinite(obs)
    m, o = mod[ok], obs[ok]
    if len(m) < 5:
        return {
            "n": int(len(m)), "obs_mean": np.nan, "mod_mean": np.nan, "bias": np.nan,
            "mae": np.nan, "rmse": np.nan, "r": np.nan, "rho": np.nan,
            "obs_p50": np.nan, "mod_p50": np.nan, "obs_p90": np.nan, "mod_p90": np.nan,
        }
    diff = m - o
    return {
        "n": int(len(m)),
        "obs_mean": round(float(np.mean(o)), 2),
        "mod_mean": round(float(np.mean(m)), 2),
        "bias": round(float(np.mean(diff)), 2),
        "mae": round(float(np.mean(np.abs(diff))), 2),
        "rmse": round(float(np.sqrt(np.mean(diff ** 2))), 2),
        "r": round(float(pearsonr(m, o)[0]), 4) if np.std(m) > 0 and np.std(o) > 0 else np.nan,
        "rho": round(float(spearmanr(m, o)[0]), 4) if np.std(m) > 0 and np.std(o) > 0 else np.nan,
        "obs_p50": round(float(np.percentile(o, 50)), 2),
        "mod_p50": round(float(np.percentile(m, 50)), 2),
        "obs_p90": round(float(np.percentile(o, 90)), 2),
        "mod_p90": round(float(np.percentile(m, 90)), 2),
    }


def best_lag_r_utc(df_ts, col_mod="mod_sfc", col_obs="obs", max_lag=6):
    """
    Calcula el desfase entero lag en [-max_lag, +max_lag] horas UTC calendario
    que maximiza r(mod(t + lag h), obs(t)), emparejando exactamente por sello
    horario UTC (sin desplazar por índice posicional sobre huecos).
    Si df_ts contiene varios episodios, se exige que t y t+lag pertenezcan al
    mismo bloque temporal contiguo (sin cruzar fronteras entre episodios).
    """
    if len(df_ts) < 10:
        return 0, np.nan
    base = df_ts[[col_mod, col_obs]].dropna().copy()
    if len(base) < 10:
        return 0, np.nan
    best_l, best_v = 0, -2.0
    for lag in range(-max_lag, max_lag + 1):
        shifted = base[[col_mod]].copy()
        # mod(t + lag h) alineado con obs(t) => restar lag h al índice de mod
        shifted.index = shifted.index - pd.Timedelta(hours=lag)
        pair = base[[col_obs]].join(shifted, how="inner").dropna()
        if len(pair) >= 10 and pair[col_mod].std() > 0 and pair[col_obs].std() > 0:
            v = float(pearsonr(pair[col_mod].to_numpy(), pair[col_obs].to_numpy())[0])
            if v > best_v:
                best_v, best_l = v, lag
    return best_l, round(best_v, 4) if best_v > -1.5 else np.nan


def best_lag_r_multi_episode(ep_series_list, col_mod="mod_sfc", col_obs="obs", max_lag=6):
    """
    Calcula el desfase óptimo global sobre una colección de episodios contiguos
    emparejando t y t+lag estrictamente dentro de cada episodio (y deduplicando
    pares por timestamp UTC para no contar dos veces 2019-09-12).
    """
    best_l, best_v = 0, -2.0
    for lag in range(-max_lag, max_lag + 1):
        pairs = []
        for df_ep in ep_series_list:
            base = df_ep[[col_mod, col_obs]].dropna()
            if len(base) < 2:
                continue
            shifted = base[[col_mod]].copy()
            shifted.index = shifted.index - pd.Timedelta(hours=lag)
            p = base[[col_obs]].join(shifted, how="inner").dropna()
            if len(p) > 0:
                pairs.append(p)
        if not pairs:
            continue
        cat = pd.concat(pairs)
        cat = cat[~cat.index.duplicated(keep="first")]
        if len(cat) >= 10 and cat[col_mod].std() > 0 and cat[col_obs].std() > 0:
            v = float(pearsonr(cat[col_mod].to_numpy(), cat[col_obs].to_numpy())[0])
            if v > best_v:
                best_v, best_l = v, lag
    return best_l, round(best_v, 4) if best_v > -1.5 else np.nan


def run_b1_e01_e10():
    fiuna = load_fiuna_cubre6_dev()
    est_df = pd.read_csv(FIUNA_EST_TSV, sep="\t")
    stations_coords = [(int(r["id"]), float(r["latitud"]), float(r["longitud"])) for _, r in est_df.iterrows()]

    ep_df = pd.read_csv(EPISODIOS_TSV, sep="\t")
    ep_dev = ep_df[ep_df["episodio"].isin(CLUSTER_CHIM_EPS | COMPUTE_CHIM_EPS)].copy()

    cluster_dates = set()
    compute_dates = set()
    ep_windows = {}
    for _, er in ep_dev.iterrows():
        ep = er["episodio"]
        d0 = pd.Timestamp(er["inicio"], tz="UTC")
        d1 = pd.Timestamp(er["fin_exclusivo"], tz="UTC")
        assert d1 <= DEV_CUTOFF, f"{ep} cruza DEV_CUTOFF!"
        ep_windows[ep] = (d0, d1)
        ds_list = [d.strftime("%Y%m%d") for d in pd.date_range(d0, d1 - pd.Timedelta(days=1), freq="D")]
        if ep in CLUSTER_CHIM_EPS:
            cluster_dates.update(ds_list)
        else:
            compute_dates.update(ds_list)

    rows_c, _ = extract_chimere_local(cluster_dates, stations_coords)
    rows_n = extract_chimere_compute(compute_dates, stations_coords)
    cdf = pd.DataFrame(rows_c + rows_n)
    cdf["dt"] = pd.to_datetime(cdf["datetime_utc"], utc=True)
    cdf = cdf.drop_duplicates(subset=["dt", "station_id"]).sort_values(["station_id", "dt"])

    # Operador horario estricto §4.5.4 (ec. 4.11): media de dos estados consecutivos
    # C(t_h) y C(t_h + 1h). Si no existe el estado t_h + 1h, se excluye (NaN).
    cdf["dt_next"] = cdf.groupby("station_id")["dt"].shift(-1)
    is_1h = (cdf["dt_next"] - cdf["dt"]) == pd.Timedelta(hours=1)
    for col in ("pm25_sfc", "pm25_col_mean", "pm25_col_mass", "frac_pbl"):
        nxt = cdf.groupby("station_id")[col].shift(-1)
        cdf[f"{col}_h"] = np.where(is_1h, 0.5 * (cdf[col] + nxt), np.nan)
    cdf["hour_utc"] = cdf["dt"]

    n_excluded_terminal = int((~is_1h).sum())
    cdf_valid = cdf[is_1h].copy()
    print(f"Operador §4.5.4 estricto: {len(cdf_valid)} intervalos válidos ({n_excluded_terminal} estados terminales sin par t+1h excluidos)")

    # Unir con FIUNA cubre_6
    merged = pd.merge(cdf_valid, fiuna, on=["station_id", "hour_utc"], how="inner")
    print(f"Pares horarios CHIMERE-FIUNA (E01-E10, todos): {len(merged)}")

    plot_series = []
    rows_t3 = []
    for modo, skip24 in [("sin_24h_iniciales", True), ("ventana_completa", False)]:
        ep_chunks = []
        ep_series_by_grp = {"nucleo_urbano_9": [], "Cerrito_Est11": []}

        for ep, (d0, d1) in sorted(ep_windows.items()):
            t_start = d0 + pd.Timedelta(hours=24) if skip24 else d0
            sub = merged[(merged["hour_utc"] >= t_start) & (merged["hour_utc"] < d1)].copy()
            sub["episodio"] = ep
            ep_chunks.append(sub)

            for grp_name, st_set in [("nucleo_urbano_9", set(range(2, 11))), ("Cerrito_Est11", {11})]:
                sg = sub[sub["station_id"].isin(st_set)]
                if grp_name == "nucleo_urbano_9":
                    g_h = sg.groupby("hour_utc").agg(
                        n_st=("station_id", "count"),
                        obs=("pm25_obs", "median"),
                        mod_sfc=("pm25_sfc_h", "median"),
                        mod_col_mean=("pm25_col_mean_h", "median"),
                        mod_col_mass=("pm25_col_mass_h", "median"),
                    )
                    g_h = g_h[g_h["n_st"] >= 5]
                else:
                    g_h = sg.set_index("hour_utc")[
                        ["pm25_obs", "pm25_sfc_h", "pm25_col_mean_h", "pm25_col_mass_h"]
                    ].rename(columns={
                        "pm25_obs": "obs", "pm25_sfc_h": "mod_sfc",
                        "pm25_col_mean_h": "mod_col_mean", "pm25_col_mass_h": "mod_col_mass",
                    })
                ep_series_by_grp[grp_name].append(g_h)
                ms = eval_metrics(g_h["mod_sfc"].to_numpy(), g_h["obs"].to_numpy())
                mc = eval_metrics(g_h["mod_col_mass"].to_numpy(), g_h["obs"].to_numpy())
                lag_h, r_lag = best_lag_r_utc(g_h, "mod_sfc", "obs")
                rows_t3.append({
                    "modo": modo, "episodio": ep, "grupo": grp_name,
                    **ms,
                    "col_mass_mean_mgm2": round(float(g_h["mod_col_mass"].mean()), 2) if len(g_h) else np.nan,
                    "r_col_mass": mc["r"], "rho_col_mass": mc["rho"],
                    "lag_opt_h": lag_h, "r_en_lag": r_lag,
                })
                if modo == "sin_24h_iniciales" and grp_name == "nucleo_urbano_9":
                    tmp = g_h.reset_index()
                    tmp["episodio"] = ep
                    plot_series.append(tmp)

        # Total deduplicado por (station_id, hour_utc) en E01-E10
        all_sub = pd.concat(ep_chunks, ignore_index=True).drop_duplicates(subset=["station_id", "hour_utc"])
        for grp_name, st_set in [("nucleo_urbano_9", set(range(2, 11))), ("Cerrito_Est11", {11})]:
            sg = all_sub[all_sub["station_id"].isin(st_set)]
            if grp_name == "nucleo_urbano_9":
                g_h = sg.groupby("hour_utc").agg(
                    n_st=("station_id", "count"),
                    obs=("pm25_obs", "median"),
                    mod_sfc=("pm25_sfc_h", "median"),
                    mod_col_mean=("pm25_col_mean_h", "median"),
                    mod_col_mass=("pm25_col_mass_h", "median"),
                )
                g_h = g_h[g_h["n_st"] >= 5]
            else:
                g_h = sg.set_index("hour_utc")[
                    ["pm25_obs", "pm25_sfc_h", "pm25_col_mean_h", "pm25_col_mass_h"]
                ].rename(columns={
                    "pm25_obs": "obs", "pm25_sfc_h": "mod_sfc",
                    "pm25_col_mean_h": "mod_col_mean", "pm25_col_mass_h": "mod_col_mass",
                })
            ms = eval_metrics(g_h["mod_sfc"].to_numpy(), g_h["obs"].to_numpy())
            mc = eval_metrics(g_h["mod_col_mass"].to_numpy(), g_h["obs"].to_numpy())
            lag_h, r_lag = best_lag_r_multi_episode(ep_series_by_grp[grp_name], "mod_sfc", "obs")
            rows_t3.append({
                "modo": modo, "episodio": "TOTAL_E01_E10_dedup", "grupo": grp_name,
                **ms,
                "col_mass_mean_mgm2": round(float(g_h["mod_col_mass"].mean()), 2) if len(g_h) else np.nan,
                "r_col_mass": mc["r"], "rho_col_mass": mc["rho"],
                "lag_opt_h": lag_h, "r_en_lag": r_lag,
            })

    t3 = pd.DataFrame(rows_t3)
    t3.to_csv(TAB_DIR / "03_chimere_fiuna_E01_E10_resumen.tsv", sep="\t", index=False)
    print("Guardada tabla 03:", len(t3), "filas")
    print(t3[t3["episodio"] == "TOTAL_E01_E10_dedup"].to_string(index=False))

    # Tabla 04: por estación individual (sin 24h iniciales, deduplicado) + variabilidad intra-celda
    valid_hours_no24 = set()
    for ep, (d0, d1) in ep_windows.items():
        valid_hours_no24.update(pd.date_range(d0 + pd.Timedelta(hours=24), d1 - pd.Timedelta(hours=1), freq="h", tz="UTC"))
    m_no24 = merged[merged["hour_utc"].isin(valid_hours_no24)].drop_duplicates(subset=["station_id", "hour_utc"])

    rows_t4 = []
    for _, er in est_df.iterrows():
        sid = int(er["id"])
        sub = m_no24[m_no24["station_id"] == sid]
        if len(sub) == 0:
            continue
        iy, ix = int(sub["iy"].iloc[0]), int(sub["ix"].iloc[0])
        ms = eval_metrics(sub["pm25_sfc_h"].to_numpy(), sub["pm25_obs"].to_numpy())
        mc = eval_metrics(sub["pm25_col_mass_h"].to_numpy(), sub["pm25_obs"].to_numpy())
        rows_t4.append({
            "station_id": sid, "nombre": er["nombre_corto"], "clase": er["clase"],
            "celda_iy_ix": f"({iy},{ix})", **ms,
            "r_col_mass": mc["r"], "rho_col_mass": mc["rho"],
        })
    t4 = pd.DataFrame(rows_t4)
    t4.to_csv(TAB_DIR / "04_chimere_fiuna_estaciones_intracelda_E01_E10.tsv", sep="\t", index=False)
    print("Guardada tabla 04:", len(t4), "filas")

    cell_groups = t4.groupby("celda_iy_ix")["station_id"].apply(list)
    print("Agrupación de estaciones FIUNA por celda CHIMERE (9 km):")
    for cell, sids in cell_groups.items():
        if len(sids) >= 2:
            sc = m_no24[m_no24["station_id"].isin(sids)].groupby("hour_utc")["pm25_obs"].agg(
                ["count", "std", lambda x: x.max() - x.min()]
            )
            sc.columns = ["cnt", "std", "rng"]
            sc = sc[sc["cnt"] >= 2]
            print(f"  celda {cell} -> estaciones {sids}: n_horas={len(sc)}, std_mediana={sc['std'].median():.2f} ug/m3, rango_mediano={sc['rng'].median():.2f} (P90={sc['rng'].quantile(0.9):.2f})")

    if plot_series:
        pd.concat(plot_series, ignore_index=True).to_parquet("/tmp/cache_chimere_fiuna_E01_E10.parquet", index=False)


def run_b2_2024_09():
    """
    Consolida evaluación sep. 2024 frente a MADES en UTC real, aplicando la
    restauración determinista de -5 h a las marcas observadas de los CSV ARGENCON
    (verificada con max|diff|=0,000000 frente a raw/ - 4 h en Est. 2-7 y alineación
    completa de los 122 registros en Est. 1) y emparejando con CHIMERE (ya en UTC):
    - ventana completa pareada en UTC real (2024-09-01..22, con fechas exactas);
    - subventana de referencia ARGENCON (2024-09-01..16, <= 2024-09-16 23:59Z).
    """
    st_dfs = {}
    rows_t5 = []
    cutoff_16 = pd.Timestamp("2024-09-17 00:00:00", tz="UTC")

    for sid in range(1, 8):
        fp = MADES_2024_DIR / f"mades_chimere_pm25_station_{sid:02d}_202409.csv"
        if not fp.exists():
            continue
        df = pd.read_csv(fp)
        tcol = [c for c in df.columns if "time" in c.lower() or "date" in c.lower()][0]
        ocol = [c for c in df.columns if "obs" in c.lower() or "mades" in c.lower()][0]
        mcol = [c for c in df.columns if "chim" in c.lower() or "mod" in c.lower()][0]
        dt_csv = pd.to_datetime(df[tcol], utc=True)
        # Observado desplazado -5 h a UTC real; modelado permanece en su marca UTC real
        obs_s = pd.Series(pd.to_numeric(df[ocol], errors="coerce").to_numpy(), index=dt_csv - pd.Timedelta(hours=5), name="obs")
        mod_s = pd.Series(pd.to_numeric(df[mcol], errors="coerce").to_numpy(), index=dt_csv, name="mod")
        obs_s = obs_s[~obs_s.index.duplicated(keep="first")]
        mod_s = mod_s[~mod_s.index.duplicated(keep="first")]
        df_al = pd.concat([obs_s, mod_s], axis=1, sort=True).dropna().sort_index().rename_axis("dt").reset_index()
        st_dfs[sid] = df_al
        ms = eval_metrics(df_al["mod"].to_numpy(), df_al["obs"].to_numpy())
        rows_t5.append({
            "ventana": "csv_completo_01_22",
            "ambito": f"MADES_estacion_{sid:02d}",
            "inicio_utc": df_al["dt"].min().strftime("%Y-%m-%d %H:%M"),
            "fin_utc": df_al["dt"].max().strftime("%Y-%m-%d %H:%M"),
            **ms,
        })

    # Medias regionales en ventana completa (01..22) y subventana ARGENCON (01..16)
    for vent_name, filt_16 in [("csv_completo_01_22", False), ("subventana_01_16", True)]:
        for rname, sids in [("Region_Asuncion_Central_1_4", [1, 2, 3, 4]), ("Region_CDE_Hernandarias_5_7", [5, 6, 7])]:
            parts = []
            for s in sids:
                if s not in st_dfs:
                    continue
                d = st_dfs[s]
                if filt_16:
                    d = d[d["dt"] < cutoff_16]
                if len(d) > 0:
                    parts.append(d.assign(sid=s))
            if parts:
                cat = pd.concat(parts, ignore_index=True)
                g = cat.groupby("dt")[["obs", "mod"]].mean().reset_index().sort_values("dt")
                ms = eval_metrics(g["mod"].to_numpy(), g["obs"].to_numpy())
                rows_t5.append({
                    "ventana": vent_name,
                    "ambito": rname,
                    "inicio_utc": g["dt"].min().strftime("%Y-%m-%d %H:%M"),
                    "fin_utc": g["dt"].max().strftime("%Y-%m-%d %H:%M"),
                    **ms,
                })
                if not filt_16:
                    g.to_parquet(f"/tmp/cache_chimere_202409_{rname}.parquet", index=False)

    t5 = pd.DataFrame(rows_t5)
    t5.to_csv(TAB_DIR / "05_chimere_202409_mades_pm25.tsv", sep="\t", index=False)
    print("Guardada tabla 05 (MADES 2024-09, UTC corregido):", len(t5), "filas")
    print(t5.to_string(index=False))


if __name__ == "__main__":
    import sys
    if "--only-202409" not in sys.argv:
        run_b1_e01_e10()
    run_b2_2024_09()
