#!/usr/bin/env python3
"""
Bloques B1 y B2 — Evaluación CHIMERE:
- B1 (2019-2020): evaluación estrictamente sobre E01-E10 (desarrollo_completo,
  < 2020-05-01T00:00:00Z), manteniendo E11-E15 (prueba_principal) sellados.
  Contraste frente a FIUNA cubre_6 (por episodio, por estación, media de red,
  variabilidad intra-celda y relación superficie vs. columna 15 niveles).
- B2 (sep. 2024): evaluación separada frente a MADES (01-16 sep por estación y
  región) + auditoría pasiva de cobertura MADES 17-30 sep en P1.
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


def extract_chimere_local(dates_list, stations_coords):
    """Extrae PM25 nivel 1 y media vertical 15 niveles (ponderada por airm) de _out.nc en cluster."""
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
            pm = ds.variables["PM25"][:]  # (24, 15, 199, 219)
            airm = ds.variables["airm"][:]  # (24, 15, 199, 219)
            t0_file = pd.Timestamp(f"{d_str[:4]}-{d_str[4:6]}-{d_str[6:8]} 01:00:00", tz="UTC")
            times = [(t0_file + pd.Timedelta(hours=k)).strftime("%Y-%m-%d %H:%M:%S") for k in range(pm.shape[0])]
            for sid, (iy, ix) in cell_map.items():
                pm_s = pm[:, 0, iy, ix].astype(np.float64)
                pm_15 = pm[:, :, iy, ix].astype(np.float64)
                am_15 = airm[:, :, iy, ix].astype(np.float64)
                # Media ponderada por densidad molecular de aire en los 15 niveles (proxy de columna)
                pm_col = np.sum(pm_15 * am_15, axis=1) / np.sum(am_15, axis=1)
                for k, ts in enumerate(times):
                    rows.append({
                        "datetime_utc": ts, "station_id": sid, "iy": iy, "ix": ix,
                        "pm25_sfc": float(pm_s[k]), "pm25_col": float(pm_col[k]),
                    })
    return rows, cell_map


def extract_chimere_compute(dates_list, stations_coords):
    """Extrae vía SSH solo lectura los _out.nc de compute-0-0 para las fechas de E01-E07 y E09."""
    remote_script = f"""
import json, pathlib, numpy as np, netCDF4 as nc
CHIM_DIR = pathlib.Path("/opt/apps/chimere/projects/paraguay_fire_2024/08_chimere_runs_2019_2020")
stations = {stations_coords!r}
dates = {sorted(dates_list)!r}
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
        import datetime as _dt
        t0_f = _dt.datetime(int(d_str[:4]), int(d_str[4:6]), int(d_str[6:8]), 1, 0, 0)
        times = [(t0_f + _dt.timedelta(hours=k)).strftime("%Y-%m-%d %H:%M:%S") for k in range(pm.shape[0])]
        for sid, (iy, ix) in cell_map.items():
            pm_s = pm[:, 0, iy, ix].astype(np.float64)
            pm_15 = pm[:, :, iy, ix].astype(np.float64)
            am_15 = airm[:, :, iy, ix].astype(np.float64)
            pm_col = np.sum(pm_15 * am_15, axis=1) / np.sum(am_15, axis=1)
            for k, ts in enumerate(times):
                rows.append({{
                    "datetime_utc": ts, "station_id": sid, "iy": iy, "ix": ix,
                    "pm25_sfc": float(pm_s[k]), "pm25_col": float(pm_col[k]),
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


def best_lag_r(mod_ser, obs_ser, max_lag=6):
    """Lag entero en [-max_lag, +max_lag] h que maximiza r(mod(t+lag), obs(t))."""
    best_l, best_v = 0, -2.0
    for lag in range(-max_lag, max_lag + 1):
        shifted = mod_ser.shift(-lag)
        ok = shifted.notna() & obs_ser.notna()
        if ok.sum() >= 10:
            v = float(pearsonr(shifted[ok], obs_ser[ok])[0])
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

    # Operador horario §4.5.4: media de dos estados instantáneos consecutivos (h y h+1) para la hora h
    # (verificando que dt_next - dt == 1h)
    cdf["dt_next"] = cdf.groupby("station_id")["dt"].shift(-1)
    cdf["pm25_sfc_next"] = cdf.groupby("station_id")["pm25_sfc"].shift(-1)
    cdf["pm25_col_next"] = cdf.groupby("station_id")["pm25_col"].shift(-1)
    is_1h = (cdf["dt_next"] - cdf["dt"]) == pd.Timedelta(hours=1)
    cdf["pm25_sfc_h"] = np.where(is_1h, 0.5 * (cdf["pm25_sfc"] + cdf["pm25_sfc_next"]), cdf["pm25_sfc"])
    cdf["pm25_col_h"] = np.where(is_1h, 0.5 * (cdf["pm25_col"] + cdf["pm25_col_next"]), cdf["pm25_col"])
    cdf["hour_utc"] = cdf["dt"]

    # Unir con FIUNA cubre_6
    merged = pd.merge(cdf, fiuna, on=["station_id", "hour_utc"], how="inner")
    print(f"Pares horarios CHIMERE-FIUNA (E01-E10, todos): {len(merged)}")

    # Guardar serie temporal agrupada de nucleo_urbano_9 y Cerrito para figuras
    plot_series = []

    # Tabla 03: por episodio y total deduplicado (exclusión primeras 24h vs ventana completa)
    rows_t3 = []
    for modo, skip24 in [("sin_24h_iniciales", True), ("ventana_completa", False)]:
        ep_chunks = []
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
                        mod_col=("pm25_col_h", "median"),
                    )
                    g_h = g_h[g_h["n_st"] >= 5]
                else:
                    g_h = sg.set_index("hour_utc")[["pm25_obs", "pm25_sfc_h", "pm25_col_h"]].rename(
                        columns={"pm25_obs": "obs", "pm25_sfc_h": "mod_sfc", "pm25_col_h": "mod_col"}
                    )
                ms = eval_metrics(g_h["mod_sfc"].to_numpy(), g_h["obs"].to_numpy())
                mc = eval_metrics(g_h["mod_col"].to_numpy(), g_h["obs"].to_numpy())
                lag_h, r_lag = best_lag_r(g_h["mod_sfc"], g_h["obs"])
                rows_t3.append({
                    "modo": modo, "episodio": ep, "grupo": grp_name,
                    **ms, "r_col": mc["r"], "rho_col": mc["rho"], "lag_opt_h": lag_h, "r_en_lag": r_lag,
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
                    mod_col=("pm25_col_h", "median"),
                )
                g_h = g_h[g_h["n_st"] >= 5]
            else:
                g_h = sg.set_index("hour_utc")[["pm25_obs", "pm25_sfc_h", "pm25_col_h"]].rename(
                    columns={"pm25_obs": "obs", "pm25_sfc_h": "mod_sfc", "pm25_col_h": "mod_col"}
                )
            ms = eval_metrics(g_h["mod_sfc"].to_numpy(), g_h["obs"].to_numpy())
            mc = eval_metrics(g_h["mod_col"].to_numpy(), g_h["obs"].to_numpy())
            lag_h, r_lag = best_lag_r(g_h["mod_sfc"], g_h["obs"])
            rows_t3.append({
                "modo": modo, "episodio": "TOTAL_E01_E10_dedup", "grupo": grp_name,
                **ms, "r_col": mc["r"], "rho_col": mc["rho"], "lag_opt_h": lag_h, "r_en_lag": r_lag,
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
        mc = eval_metrics(sub["pm25_col_h"].to_numpy(), sub["pm25_obs"].to_numpy())
        rows_t4.append({
            "station_id": sid, "nombre": er["nombre_corto"], "clase": er["clase"],
            "celda_iy_ix": f"({iy},{ix})", **ms, "r_col": mc["r"],
        })
    t4 = pd.DataFrame(rows_t4)
    t4.to_csv(TAB_DIR / "04_chimere_fiuna_estaciones_intracelda_E01_E10.tsv", sep="\t", index=False)
    print("Guardada tabla 04:", len(t4), "filas")

    # Cuantificar variabilidad intra-celda para celdas con >= 2 estaciones simultáneas
    cell_groups = t4.groupby("celda_iy_ix")["station_id"].apply(list)
    print("Agrupación de estaciones FIUNA por celda CHIMERE (9 km):")
    for cell, sids in cell_groups.items():
        if len(sids) >= 2:
            sc = m_no24[m_no24["station_id"].isin(sids)].groupby("hour_utc")["pm25_obs"].agg(["count", "std", lambda x: x.max() - x.min()])
            sc.columns = ["cnt", "std", "rng"]
            sc = sc[sc["cnt"] >= 2]
            print(f"  celda {cell} -> estaciones {sids}: n_horas={len(sc)}, std_mediana={sc['std'].median():.2f} ug/m3, rango_mediano={sc['rng'].median():.2f} (P90={sc['rng'].quantile(0.9):.2f})")

    if plot_series:
        pd.concat(plot_series, ignore_index=True).to_parquet("/tmp/cache_chimere_fiuna_E01_E10.parquet", index=False)


def run_b2_2024_09():
    """Consolida evaluación sep. 2024: MADES 01-16 sep (estaciones y regiones) + chequeo pasivo P1."""
    st_dfs = {}
    rows_t5 = []
    for sid in range(1, 8):
        fp = MADES_2024_DIR / f"mades_chimere_pm25_station_{sid:02d}_202409.csv"
        if not fp.exists():
            continue
        df = pd.read_csv(fp)
        tcol = [c for c in df.columns if "time" in c.lower() or "date" in c.lower()][0]
        ocol = [c for c in df.columns if "obs" in c.lower() or "mades" in c.lower()][0]
        mcol = [c for c in df.columns if "chim" in c.lower() or "mod" in c.lower()][0]
        df["dt"] = pd.to_datetime(df[tcol], utc=True)
        df = df.rename(columns={ocol: "obs", mcol: "mod"})[["dt", "obs", "mod"]].dropna()
        st_dfs[sid] = df
        ms = eval_metrics(df["mod"].to_numpy(), df["obs"].to_numpy())
        rows_t5.append({
            "ambito": f"MADES_estacion_{sid:02d}", "periodo": "2024-09-01..16", **ms
        })

    # Medias regionales A/C (1-4) y CDE/Her (5-7)
    for rname, sids in [("Region_Asuncion_Central_1_4", [1, 2, 3, 4]), ("Region_CDE_Hernandarias_5_7", [5, 6, 7])]:
        parts = [st_dfs[s].assign(sid=s) for s in sids if s in st_dfs]
        if parts:
            cat = pd.concat(parts, ignore_index=True)
            g = cat.groupby("dt")[["obs", "mod"]].mean().reset_index()
            ms = eval_metrics(g["mod"].to_numpy(), g["obs"].to_numpy())
            rows_t5.append({"ambito": rname, "periodo": "2024-09-01..16", **ms})
            g.to_parquet(f"/tmp/cache_chimere_202409_{rname}.parquet", index=False)

    t5 = pd.DataFrame(rows_t5)
    t5.to_csv(TAB_DIR / "05_chimere_202409_mades_pm25.tsv", sep="\t", index=False)
    print("Guardada tabla 05 (MADES 2024-09):", len(t5), "filas")
    print(t5.to_string(index=False))

    # Verificación pasiva de cobertura real 17-30 sep 2024 en adquisición controlada P1 (sin descargar nada)
    print("\n=== Cobertura pasiva MADES pm25 en 2024-09 (adquisicion_controlada / raw) ===")
    for sid in [1, 2, 3, 5, 6, 7]:
        hits = list(pathlib.Path("/home/dbaez/tesis/data/mades").rglob(f"*pm25*2024*.parquet"))
        # filtrar por estación
        st_hits = [h for h in hits if f"station_{sid:02d}" in str(h) or f"station_{sid}/" in str(h) or f"/{sid}/" in str(h)]
        print(f"  estacion {sid}: {len(st_hits)} parquets pm25 2024 ({[h.name for h in st_hits[:3]]})")


if __name__ == "__main__":
    run_b1_e01_e10()
    run_b2_2024_09()
