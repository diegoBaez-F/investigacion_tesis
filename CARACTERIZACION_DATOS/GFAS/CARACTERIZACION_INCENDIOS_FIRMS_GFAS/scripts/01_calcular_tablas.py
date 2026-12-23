#!/usr/bin/env python3
"""
Caracterización de incendios y emisiones satelitales FIRMS/VIIRS (2019-2025)
y GFAS v1.2 (2019-2020 + sep. 2024) sobre soporte continental común (0,1°)
y subdominio Lambert WRF-CHIMERE.

Salida: 4 tablas TSV en tablas/ y caché compacto en /tmp/cache_incendios_plot.npz
para la generación de figuras. Solo lectura de insumos originales.
"""

import datetime
import pathlib
import numpy as np
import pandas as pd
import eccodes
import netCDF4 as nc
import rasterio
from rasterio.windows import from_bounds
from shapely.geometry import Polygon, Point
from shapely.prepared import prep
from scipy.stats import pearsonr, spearmanr

# Rutas de entrada y salida
OUT_ROOT = pathlib.Path(
    "/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/GFAS/CARACTERIZACION_INCENDIOS_FIRMS_GFAS"
)
TAB_DIR = OUT_ROOT / "tablas"
TAB_DIR.mkdir(parents=True, exist_ok=True)

PARQUET_VIIRS = pathlib.Path(
    "/home/dbaez/pm25_ml_experiment/03_data_curated/firms_viirs_snpp_curated.parquet"
)
GFAS_DIR = pathlib.Path("/home/dbaez/pm25_ml_experiment/01_data_raw/fire_external/gfas")
GFAS_2024_NC_DIR = pathlib.Path(
    "/opt/apps/chimere/projects/paraguay_fire_2024/03_data_raw/gfas/official"
)
GFAS_2024_GRIB_DIR = pathlib.Path(
    "/opt/apps/chimere/projects/paraguay_fire_2024/03_data_raw/gfas/daily"
)
LC_TIF = pathlib.Path(
    "/home/dbaez/pm25_ml_experiment/01_data_raw/landcover/landcover_static_2019_firms_domain.tif"
)
CHIMERE_SAMPLE_NC = pathlib.Path(
    "/opt/apps/chimere/projects/paraguay_fire_2024/08_chimere_runs/chim_paraguay_fnl_cams_gfas_2024091100_24_out.nc"
)
EPISODIOS_TSV = pathlib.Path(
    "/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/GFAS/OPENCODE/tablas/episodios_e01_e15.tsv"
)

# Constantes geométricas de la malla común exacta (306 x 263)
# Celdas GFAS completas dentro de VIIRS BBOX [-73.80, -36.55, -43.20, -10.16]:
# Latitud centros: -10.25 a -36.45 (263 filas, bordes -10.20 a -36.50)
# Longitud centros: -73.75 a -43.25 (306 cols, bordes -73.80 a -43.20)
N_LAT = 263
N_LON = 306
LAT_NORTH_EDGE = -10.20
LAT_SOUTH_EDGE = -36.50
LON_WEST_EDGE = -73.80
LON_EAST_EDGE = -43.20
DDEG = 0.1
R_EARTH = 6371000.0  # m

LAT_CENTERS = np.round(np.arange(-10.25, -36.50, -0.1), 2)
LON_CENTERS = np.round(np.arange(-73.75, -43.20, 0.1), 2)
assert len(LAT_CENTERS) == N_LAT and len(LON_CENTERS) == N_LON

GFAS_VARS = [
    "pm2p5fire",
    "cofire",
    "bcfire",
    "ocfire",
    "noxfire",
    "frpfire",
    "apt",
    "mami",
    "injh",
]
SPECIES_VARS = ["pm2p5fire", "cofire", "bcfire", "ocfire", "noxfire"]
HEIGHT_VARS = ["apt", "mami", "injh"]


def build_grid_and_masks():
    """Construye área esférica A_c (m2), máscara continental cont_comun y subdominio wrf_chimere."""
    # Área esférica exacta por celda: A_c = R_T^2 * dlon * (sin(phi_N) - sin(phi_S))
    dlon_rad = np.deg2rad(DDEG)
    phi_n = np.deg2rad(LAT_CENTERS + 0.05)
    phi_s = np.deg2rad(LAT_CENTERS - 0.05)
    area_row = (R_EARTH ** 2) * dlon_rad * (np.sin(phi_n) - np.sin(phi_s))
    area_m2 = np.repeat(area_row[:, None], N_LON, axis=1)

    # Máscara continental usando Copernicus LC100 2019 (clase != 200)
    # Muestreamos a 10x10 subpíxeles por celda GFAS (2630 x 3060) para rapidez y alta precisión
    with rasterio.open(LC_TIF) as src:
        win = from_bounds(
            LON_WEST_EDGE, LAT_SOUTH_EDGE, LON_EAST_EDGE, LAT_NORTH_EDGE, src.transform
        )
        sub = src.read(1, window=win, out_shape=(N_LAT * 10, N_LON * 10))
    sub_land = (sub != 200).reshape(N_LAT, 10, N_LON, 10).mean(axis=(1, 3))
    mask_cont = sub_land >= 0.5

    # Polígono Lambert real WRF-CHIMERE (219 x 199)
    with nc.Dataset(CHIMERE_SAMPLE_NC) as ds:
        nlat = ds.variables["nav_lat"][:]
        nlon = ds.variables["nav_lon"][:]
    # Contorno exterior en orden antihorario
    ring_lon = np.concatenate([nlon[0, :], nlon[1:, -1], nlon[-1, -2::-1], nlon[-2:0:-1, 0]])
    ring_lat = np.concatenate([nlat[0, :], nlat[1:, -1], nlat[-1, -2::-1], nlat[-2:0:-1, 0]])
    poly = Polygon(zip(ring_lon, ring_lat))
    prep_poly = prep(poly)

    mask_wrf = np.zeros((N_LAT, N_LON), dtype=bool)
    for i, la in enumerate(LAT_CENTERS):
        if la < nlat.min() - 0.2 or la > nlat.max() + 0.2:
            continue
        for j, lo in enumerate(LON_CENTERS):
            if lo < nlon.min() - 0.2 or lo > nlon.max() + 0.2:
                continue
            if mask_cont[i, j] and prep_poly.contains(Point(float(lo), float(la))):
                mask_wrf[i, j] = True

    print(
        f"Malla común {N_LAT}x{N_LON} ({N_LAT*N_LON} celdas) | "
        f"cont_comun={int(mask_cont.sum())} ({100*mask_cont.mean():.2f}%) | "
        f"wrf_chimere={int(mask_wrf.sum())} ({100*mask_wrf.mean():.2f}%)"
    )
    return area_m2, mask_cont, mask_wrf, (ring_lon, ring_lat)


def process_viirs(mask_cont, mask_wrf):
    """Audita y agrega FIRMS/VIIRS 2019-2025 sobre cont_comun y wrf_chimere."""
    cols = ["acq_date", "latitude", "longitude", "frp", "type", "confidence"]
    df = pd.read_parquet(PARQUET_VIIRS, columns=cols)

    # Identificar días sin filas en el parquet original (cobertura indeterminada)
    all_dates = pd.date_range("2019-01-01", "2025-12-31", freq="D")
    all_date_strs = [d.strftime("%Y-%m-%d") for d in all_dates]
    present_dates_global = set(df["acq_date"].unique())
    indet_dates = sorted(set(all_date_strs) - present_dates_global)
    print(f"VIIRS días cobertura indeterminada (sin filas en parquet): {len(indet_dates)}")

    # Filtro científico: type == 0 y FRP > 0
    df = df[(df["type"] == 0) & (df["frp"] > 0)].copy()

    # Asignación exacta a celda (row, col) de la malla común 263 x 306
    row = np.floor((LAT_NORTH_EDGE - df["latitude"].to_numpy()) / DDEG).astype(np.int32)
    col = np.floor((df["longitude"].to_numpy() - LON_WEST_EDGE) / DDEG).astype(np.int32)
    in_grid = (row >= 0) & (row < N_LAT) & (col >= 0) & (col < N_LON)
    df = df.loc[in_grid].copy()
    row = row[in_grid]
    col = col[in_grid]

    in_cont = mask_cont[row, col]
    df = df.loc[in_cont].copy()
    row = row[in_cont]
    col = col[in_cont]
    in_wrf = mask_wrf[row, col]

    df["row"] = row
    df["col"] = col
    df["in_wrf"] = in_wrf
    df["ym"] = df["acq_date"].str.slice(0, 7)
    df["year"] = df["acq_date"].str.slice(0, 4)

    # Series diarias 2019-2025 para ambos dominios (NaN en días indeterminados, 0 en días válidos sin det.)
    idx_days = pd.Index(all_date_strs, name="acq_date")
    indet_mask = idx_days.isin(indet_dates)

    def daily_series(sub_df):
        g = sub_df.groupby("acq_date")["frp"].agg(n_det="count", sv_mw="sum")
        g = g.reindex(idx_days, fill_value=0.0)
        g.loc[indet_mask, ["n_det", "sv_mw"]] = np.nan
        return g

    daily_cont = daily_series(df)
    daily_wrf = daily_series(df[df["in_wrf"]])

    # Construir Tabla 01: mensual y anual + sensibilidad confidence in {n, h}
    rows_t1 = []
    cal_df = pd.DataFrame({"acq_date": all_date_strs})
    cal_df["ym"] = cal_df["acq_date"].str.slice(0, 7)
    cal_df["year"] = cal_df["acq_date"].str.slice(0, 4)
    cal_df["is_indet"] = cal_df["acq_date"].isin(indet_dates)

    for dom_name, sub_df, dser in [
        ("cont_comun", df, daily_cont),
        ("wrf_chimere", df[df["in_wrf"]], daily_wrf),
    ]:
        # Mensual
        for ym, cgrp in cal_df.groupby("ym"):
            n_cal = len(cgrp)
            n_ind = int(cgrp["is_indet"].sum())
            n_val = n_cal - n_ind
            s_sub = sub_df[sub_df["ym"] == ym]
            d_sub = dser.loc[cgrp["acq_date"]]
            d_valid = d_sub["sv_mw"].dropna()
            rows_t1.append(
                {
                    "dominio": dom_name,
                    "agregacion": "mensual",
                    "periodo": ym,
                    "n_dias_cal": n_cal,
                    "n_dias_validos": n_val,
                    "n_dias_indet": n_ind,
                    "n_det": int(len(s_sub)),
                    "frp_mediana_MW": round(float(s_sub["frp"].median()), 3) if len(s_sub) else np.nan,
                    "frp_p90_MW": round(float(s_sub["frp"].quantile(0.90)), 3) if len(s_sub) else np.nan,
                    "sv_diaria_media_MW": round(float(d_valid.mean()), 2) if len(d_valid) else np.nan,
                    "sv_diaria_mediana_MW": round(float(d_valid.median()), 2) if len(d_valid) else np.nan,
                }
            )
        # Anual
        for yr, cgrp in cal_df.groupby("year"):
            n_cal = len(cgrp)
            n_ind = int(cgrp["is_indet"].sum())
            n_val = n_cal - n_ind
            s_sub = sub_df[sub_df["year"] == yr]
            d_sub = dser.loc[cgrp["acq_date"]]
            d_valid = d_sub["sv_mw"].dropna()
            rows_t1.append(
                {
                    "dominio": dom_name,
                    "agregacion": "anual",
                    "periodo": yr,
                    "n_dias_cal": n_cal,
                    "n_dias_validos": n_val,
                    "n_dias_indet": n_ind,
                    "n_det": int(len(s_sub)),
                    "frp_mediana_MW": round(float(s_sub["frp"].median()), 3) if len(s_sub) else np.nan,
                    "frp_p90_MW": round(float(s_sub["frp"].quantile(0.90)), 3) if len(s_sub) else np.nan,
                    "sv_diaria_media_MW": round(float(d_valid.mean()), 2) if len(d_valid) else np.nan,
                    "sv_diaria_mediana_MW": round(float(d_valid.median()), 2) if len(d_valid) else np.nan,
                }
            )
        # Total 2019-2025
        n_cal = len(cal_df)
        n_ind = int(cal_df["is_indet"].sum())
        n_val = n_cal - n_ind
        d_valid = dser["sv_mw"].dropna()
        rows_t1.append(
            {
                "dominio": dom_name,
                "agregacion": "total_2019_2025",
                "periodo": "2019-2025",
                "n_dias_cal": n_cal,
                "n_dias_validos": n_val,
                "n_dias_indet": n_ind,
                "n_det": int(len(sub_df)),
                "frp_mediana_MW": round(float(sub_df["frp"].median()), 3),
                "frp_p90_MW": round(float(sub_df["frp"].quantile(0.90)), 3),
                "sv_diaria_media_MW": round(float(d_valid.mean()), 2),
                "sv_diaria_mediana_MW": round(float(d_valid.median()), 2),
            }
        )
        # Sensibilidad confidence in {n, h} (resumen 2019-2025)
        s_nh = sub_df[sub_df["confidence"].isin(["n", "h"])]
        d_nh = daily_series(s_nh)["sv_mw"].dropna()
        rows_t1.append(
            {
                "dominio": dom_name,
                "agregacion": "sensibilidad_conf_nh",
                "periodo": "2019-2025",
                "n_dias_cal": n_cal,
                "n_dias_validos": n_val,
                "n_dias_indet": n_ind,
                "n_det": int(len(s_nh)),
                "frp_mediana_MW": round(float(s_nh["frp"].median()), 3),
                "frp_p90_MW": round(float(s_nh["frp"].quantile(0.90)), 3),
                "sv_diaria_media_MW": round(float(d_nh.mean()), 2),
                "sv_diaria_mediana_MW": round(float(d_nh.median()), 2),
            }
        )

    t1 = pd.DataFrame(rows_t1)
    t1.to_csv(TAB_DIR / "01_firms_mensual_anual_2019_2025.tsv", sep="\t", index=False)
    print("Guardada tabla 01:", len(t1), "filas")

    # Cubo celda-día VIIRS para 2019-2020 (731 x 263 x 306, float32)
    dates_1920 = pd.date_range("2019-01-01", "2020-12-31", freq="D")
    d2i = {d.strftime("%Y-%m-%d"): idx for idx, d in enumerate(dates_1920)}
    df1920 = df[df["year"].isin(["2019", "2020"])]
    sv_cube = np.zeros((len(dates_1920), N_LAT, N_LON), dtype=np.float32)
    t_idx = df1920["acq_date"].map(d2i).to_numpy(dtype=np.int32)
    r_idx = df1920["row"].to_numpy(dtype=np.int32)
    c_idx = df1920["col"].to_numpy(dtype=np.int32)
    frp_vals = df1920["frp"].to_numpy(dtype=np.float32)
    np.add.at(sv_cube, (t_idx, r_idx, c_idx), frp_vals)

    return daily_cont, daily_wrf, sv_cube, indet_dates


def load_gfas_2019_2020():
    """Lee los 24 GRIB mensuales base (2019-2020) y recorta exactamente a 263 x 306."""
    dates_1920 = pd.date_range("2019-01-01", "2020-12-31", freq="D")
    d2i = {int(d.strftime("%Y%m%d")): idx for idx, d in enumerate(dates_1920)}
    n_days = len(dates_1920)

    cubes = {v: np.zeros((n_days, N_LAT, N_LON), dtype=np.float32) for v in GFAS_VARS}
    files = sorted(GFAS_DIR.glob("2019/*.grib")) + sorted(GFAS_DIR.glob("2020/*.grib"))
    assert len(files) == 24, f"Esperados 24 GRIB, hallados {len(files)}"

    for fp in files:
        with open(fp, "rb") as f:
            while True:
                gid = eccodes.codes_grib_new_from_file(f)
                if gid is None:
                    break
                sn = eccodes.codes_get(gid, "shortName")
                if sn in cubes:
                    dt = int(eccodes.codes_get(gid, "dataDate"))
                    vals = eccodes.codes_get_values(gid).reshape(265, 310)
                    # Recorte exacto a centros lat -10.25..-36.45 (rows 1:264), lon -73.75..-43.25 (cols 2:308)
                    cubes[sn][d2i[dt]] = vals[1:264, 2:308].astype(np.float32)
                eccodes.codes_release(gid)

    print("GFAS 2019-2020 cargado: 731 días x 9 variables")
    return dates_1920, cubes


def compute_gfas_table(dates_1920, cubes, area_m2, mask_cont, mask_wrf):
    """Calcula Tabla 02 (mensual y anual 2019-2020) y series diarias GFAS."""
    # Precomputar cubos de masa diaria (kt) y potencia diaria (MW) por celda
    # M_s = 86400 * q * A_c / 1e6 [kt]; P_G = p * A_c / 1e6 [MW]
    area_f64 = area_m2.astype(np.float64)
    fac_kt = 86400.0 * area_f64 / 1e6
    fac_mw = area_f64 / 1e6

    ym_arr = np.array([d.strftime("%Y-%m") for d in dates_1920])
    yr_arr = np.array([d.strftime("%Y") for d in dates_1920])

    # Series diarias regionales para cont_comun y wrf_chimere
    gfas_daily = {}
    for dom_name, msk in [("cont_comun", mask_cont), ("wrf_chimere", mask_wrf)]:
        d = {}
        for sp in SPECIES_VARS:
            d[sp + "_kt"] = (cubes[sp][:, msk].astype(np.float64) * fac_kt[msk][None, :]).sum(axis=1)
        d["pg_mw"] = (cubes["frpfire"][:, msk].astype(np.float64) * fac_mw[msk][None, :]).sum(axis=1)
        d["n_act"] = (cubes["pm2p5fire"][:, msk] > 0).sum(axis=1)
        gfas_daily[dom_name] = pd.DataFrame(
            d, index=[d.strftime("%Y-%m-%d") for d in dates_1920]
        )

    rows_t2 = []
    for dom_name, msk in [("cont_comun", mask_cont), ("wrf_chimere", mask_wrf)]:
        n_cells_dom = int(msk.sum())
        pm_all = cubes["pm2p5fire"][:, msk].astype(np.float64) * fac_kt[msk][None, :]  # (731, n_cells)

        def summarize_slice(agreg, periodo, idx_bool):
            n_d = int(idx_bool.sum())
            dsub = gfas_daily[dom_name].iloc[idx_bool]
            pm_kt = float(dsub["pm2p5fire_kt"].sum())
            co_kt = float(dsub["cofire_kt"].sum())
            bc_kt = float(dsub["bcfire_kt"].sum())
            oc_kt = float(dsub["ocfire_kt"].sum())
            nox_kt = float(dsub["noxfire_kt"].sum())
            pg_mw = float(dsub["pg_mw"].mean())
            pct_act = 100.0 * float(dsub["n_act"].mean()) / n_cells_dom
            r_co_pm = co_kt / pm_kt if pm_kt > 0 else np.nan
            r_bc_oc = bc_kt / oc_kt if oc_kt > 0 else np.nan

            row_out = {
                "dominio": dom_name,
                "agregacion": agreg,
                "periodo": periodo,
                "n_dias": n_d,
                "pm2p5_kt": round(pm_kt, 3),
                "co_kt": round(co_kt, 2),
                "bc_kt": round(bc_kt, 3),
                "oc_kt": round(oc_kt, 3),
                "nox_kt": round(nox_kt, 3),
                "pg_media_MW": round(pg_mw, 2),
                "pct_celdas_activas_dia": round(pct_act, 3),
                "ratio_co_pm25": round(r_co_pm, 3) if np.isfinite(r_co_pm) else np.nan,
                "ratio_bc_oc": round(r_bc_oc, 4) if np.isfinite(r_bc_oc) else np.nan,
            }

            pm_slice = pm_all[idx_bool]
            fire_mask = pm_slice > 0
            n_fire = int(fire_mask.sum())
            for hv in HEIGHT_VARS:
                h_slice = cubes[hv][idx_bool][:, msk].astype(np.float64)
                valid_h = fire_mask & (h_slice > 0)
                n_vh = int(valid_h.sum())
                cob = 100.0 * n_vh / n_fire if n_fire > 0 else np.nan
                if n_vh > 0:
                    h_vals = h_slice[valid_h]
                    w_vals = pm_slice[valid_h]
                    med_h = float(np.median(h_vals))
                    wmean_h = float(np.sum(h_vals * w_vals) / np.sum(w_vals))
                else:
                    med_h, wmean_h = np.nan, np.nan
                row_out[f"{hv}_cob_cond_pct"] = round(cob, 2) if np.isfinite(cob) else np.nan
                row_out[f"{hv}_med_celda_m"] = round(med_h, 1) if np.isfinite(med_h) else np.nan
                row_out[f"{hv}_pond_masa_m"] = round(wmean_h, 1) if np.isfinite(wmean_h) else np.nan

            rows_t2.append(row_out)

        for ym in sorted(np.unique(ym_arr)):
            summarize_slice("mensual", ym, ym_arr == ym)
        for yr in ["2019", "2020"]:
            summarize_slice("anual", yr, yr_arr == yr)
        summarize_slice("total_2019_2020", "2019-2020", np.ones(len(dates_1920), dtype=bool))

    t2 = pd.DataFrame(rows_t2)
    t2.to_csv(TAB_DIR / "02_gfas_mensual_anual_2019_2020.tsv", sep="\t", index=False)
    print("Guardada tabla 02:", len(t2), "filas")
    return gfas_daily


def pair_metrics(x, y):
    """Calcula n, % ceros, Jaccard actividad/P90, Pearson y Spearman (todos y positivos)."""
    x = np.asarray(x, dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = x[ok], y[ok]
    n = len(x)
    p0x = 100.0 * np.mean(x == 0)
    p0y = 100.0 * np.mean(y == 0)
    p0b = 100.0 * np.mean((x == 0) & (y == 0))

    act_x = x > 0
    act_y = y > 0
    u_act = int(np.sum(act_x | act_y))
    j_act = float(np.sum(act_x & act_y)) / u_act if u_act > 0 else np.nan

    # Extremos P90 (sobre todos los pares válidos)
    q90x = np.percentile(x, 90)
    q90y = np.percentile(y, 90)
    ext_x = (x >= q90x) & (x > 0)
    ext_y = (y >= q90y) & (y > 0)
    u_ext = int(np.sum(ext_x | ext_y))
    j_p90 = float(np.sum(ext_x & ext_y)) / u_ext if u_ext > 0 else np.nan

    r_all = pearsonr(x, y)[0] if (np.std(x) > 0 and np.std(y) > 0) else np.nan
    rho_all = spearmanr(x, y)[0] if (np.std(x) > 0 and np.std(y) > 0) else np.nan

    pos = (x > 0) & (y > 0)
    n_pos = int(pos.sum())
    if n_pos >= 3 and np.std(x[pos]) > 0 and np.std(y[pos]) > 0:
        r_pos = pearsonr(x[pos], y[pos])[0]
        rho_pos = spearmanr(x[pos], y[pos])[0]
    else:
        r_pos, rho_pos = np.nan, np.nan

    return {
        "n": n,
        "pct_ceros_viirs": round(p0x, 2),
        "pct_ceros_gfas": round(p0y, 2),
        "pct_ambos_cero": round(p0b, 2),
        "jaccard_actividad": round(j_act, 4) if np.isfinite(j_act) else np.nan,
        "jaccard_p90": round(j_p90, 4) if np.isfinite(j_p90) else np.nan,
        "pearson_r_todos": round(float(r_all), 4) if np.isfinite(r_all) else np.nan,
        "spearman_rho_todos": round(float(rho_all), 4) if np.isfinite(rho_all) else np.nan,
        "n_positivos": n_pos,
        "pearson_r_pos": round(float(r_pos), 4) if np.isfinite(r_pos) else np.nan,
        "spearman_rho_pos": round(float(rho_pos), 4) if np.isfinite(rho_pos) else np.nan,
    }


def compute_contrast_table(dates_1920, sv_cube, cubes, daily_cont, daily_wrf, gfas_daily, area_m2, mask_cont, mask_wrf):
    """Calcula Tabla 03: contraste FIRMS vs GFAS en 4 escalas + anomalías mensuales en serie diaria."""
    area_f64 = area_m2.astype(np.float64)
    fac_kt = 86400.0 * area_f64 / 1e6
    fac_mw = area_f64 / 1e6
    d1920_strs = [d.strftime("%Y-%m-%d") for d in dates_1920]
    ym_arr = np.array([d.strftime("%Y-%m") for d in dates_1920])
    mm_arr = np.array([d.strftime("%m") for d in dates_1920])

    rows_t3 = []
    for dom_name, msk, v_daily in [
        ("cont_comun", mask_cont, daily_cont.loc[d1920_strs]),
        ("wrf_chimere", mask_wrf, daily_wrf.loc[d1920_strs]),
    ]:
        g_daily = gfas_daily[dom_name].loc[d1920_strs]
        sv_d = v_daily["sv_mw"].to_numpy(dtype=np.float64)
        pg_d = g_daily["pg_mw"].to_numpy(dtype=np.float64)
        pm_d = g_daily["pm2p5fire_kt"].to_numpy(dtype=np.float64)

        # Escala 1: celda-día (0,1°)
        x_cd = sv_cube[:, msk].ravel().astype(np.float64)
        y_pg_cd = (cubes["frpfire"][:, msk].astype(np.float64) * fac_mw[msk][None, :]).ravel()
        y_pm_cd = (cubes["pm2p5fire"][:, msk].astype(np.float64) * fac_kt[msk][None, :]).ravel()

        for par_name, y_cd, y_d in [
            ("S_V_vs_P_G", y_pg_cd, pg_d),
            ("S_V_vs_pm2p5fire", y_pm_cd, pm_d),
        ]:
            # 1. Celda-día
            m1 = pair_metrics(x_cd, y_cd)
            rows_t3.append({"dominio": dom_name, "par_variables": par_name, "escala": "celda_dia_0p1deg", **m1})

            # 2. Diario regional (731 d)
            m2 = pair_metrics(sv_d, y_d)
            rows_t3.append({"dominio": dom_name, "par_variables": par_name, "escala": "diario_regional_731d", **m2})

            # 2b. Diario regional — anomalías respecto a media de mes calendario (MM)
            sv_anom = sv_d.copy()
            y_anom = y_d.copy()
            for mm in np.unique(mm_arr):
                idx = mm_arr == mm
                sv_anom[idx] -= np.mean(sv_d[idx])
                y_anom[idx] -= np.mean(y_d[idx])
            r_an = pearsonr(sv_anom, y_anom)[0]
            rho_an = spearmanr(sv_anom, y_anom)[0]
            rows_t3.append(
                {
                    "dominio": dom_name,
                    "par_variables": par_name,
                    "escala": "diario_anomalia_mes_cal",
                    "n": len(sv_anom),
                    "pct_ceros_viirs": np.nan,
                    "pct_ceros_gfas": np.nan,
                    "pct_ambos_cero": np.nan,
                    "jaccard_actividad": np.nan,
                    "jaccard_p90": np.nan,
                    "pearson_r_todos": round(float(r_an), 4),
                    "spearman_rho_todos": round(float(rho_an), 4),
                    "n_positivos": np.nan,
                    "pearson_r_pos": np.nan,
                    "spearman_rho_pos": np.nan,
                }
            )

            # 3. Bloques no solapados de 7 días (104 bloques completos = 728 días)
            n_blk = len(sv_d) // 7
            sv_7 = sv_d[: n_blk * 7].reshape(n_blk, 7).mean(axis=1)
            y_7 = y_d[: n_blk * 7].reshape(n_blk, 7).mean(axis=1)
            m3 = pair_metrics(sv_7, y_7)
            rows_t3.append({"dominio": dom_name, "par_variables": par_name, "escala": "bloques_7d_no_solapados", **m3})

            # 4. Mensual (24 m)
            sv_m = np.array([sv_d[ym_arr == ym].mean() for ym in sorted(np.unique(ym_arr))])
            y_m = np.array([y_d[ym_arr == ym].mean() for ym in sorted(np.unique(ym_arr))])
            m4 = pair_metrics(sv_m, y_m)
            rows_t3.append({"dominio": dom_name, "par_variables": par_name, "escala": "mensual_24m", **m4})

    t3 = pd.DataFrame(rows_t3)
    t3.to_csv(TAB_DIR / "03_contraste_firms_gfas_2019_2020.tsv", sep="\t", index=False)
    print("Guardada tabla 03:", len(t3), "filas")
    return t3


def load_gfas_sep2024_and_verify():
    """Carga cams_gfas_20240901..30.nc recortado a 263 x 306 y verifica contra GRIB 01..12."""
    dates_24 = pd.date_range("2024-09-01", "2024-09-30", freq="D")
    n_d = len(dates_24)
    cubes24 = {v: np.zeros((n_d, N_LAT, N_LON), dtype=np.float32) for v in GFAS_VARS}

    # Determinar índices exactos sobre malla global 1800 x 3600
    sample_nc = GFAS_2024_NC_DIR / "cams_gfas_20240901.nc"
    with nc.Dataset(sample_nc) as ds:
        glat = ds.variables["latitude"][:]
        glon = ds.variables["longitude"][:]
    glon_180 = np.where(glon > 180.0, glon - 360.0, glon)
    i_start = int(np.where(np.isclose(glat, -10.25, atol=1e-3))[0][0])
    i_end = i_start + N_LAT
    j_start = int(np.where(np.isclose(glon_180, -73.75, atol=1e-3))[0][0])
    j_end = j_start + N_LON
    assert np.allclose(glat[i_start:i_end], LAT_CENTERS, atol=1e-3)
    assert np.allclose(glon_180[j_start:j_end], LON_CENTERS, atol=1e-3)

    for idx, dt in enumerate(dates_24):
        fp = GFAS_2024_NC_DIR / f"cams_gfas_{dt.strftime('%Y%m%d')}.nc"
        with nc.Dataset(fp) as ds:
            for v in GFAS_VARS:
                arr = ds.variables[v][0, i_start:i_end, j_start:j_end]
                arr = np.ma.filled(arr, 0.0)
                cubes24[v][idx] = arr.astype(np.float32)

    # Verificación numérica contra GRIB 2024-09-01..12
    max_abs_err = {v: 0.0 for v in ["pm2p5fire", "cofire", "frpfire", "apt", "mami"]}
    max_rel_err = {v: 0.0 for v in max_abs_err}
    for idx in range(12):
        dt = dates_24[idx]
        gp = GFAS_2024_GRIB_DIR / f"gfas_{dt.strftime('%Y%m%d')}_full_confirmed.grib"
        with open(gp, "rb") as f:
            while True:
                gid = eccodes.codes_grib_new_from_file(f)
                if gid is None:
                    break
                sn = eccodes.codes_get(gid, "shortName")
                if sn in max_abs_err:
                    gvals = eccodes.codes_get_values(gid).reshape(1800, 3600)[i_start:i_end, j_start:j_end]
                    nvals = cubes24[sn][idx]
                    diff = np.abs(nvals.astype(np.float64) - gvals.astype(np.float64))
                    mx_a = float(diff.max())
                    if mx_a > max_abs_err[sn]:
                        max_abs_err[sn] = mx_a
                    pos = gvals > 0
                    if np.any(pos):
                        mx_r = float((diff[pos] / gvals[pos]).max())
                        if mx_r > max_rel_err[sn]:
                            max_rel_err[sn] = mx_r
                eccodes.codes_release(gid)

    print("Verificación NC vs GRIB sep. 2024 (12 días):")
    for k in max_abs_err:
        print(f"  {k}: max_abs_err={max_abs_err[k]:.3e}, max_rel_err={max_rel_err[k]:.3e}")

    return dates_24, cubes24, max_abs_err, max_rel_err


def compute_episodes_table(
    dates_1920, cubes, daily_cont, daily_wrf, dates_24, cubes24, max_abs_err, max_rel_err, area_m2, mask_cont, mask_wrf
):
    """Calcula Tabla 04 para E01-E15 y 2024-09."""
    ep_df = pd.read_csv(EPISODIOS_TSV, sep="\t")
    area_f64 = area_m2.astype(np.float64)
    fac_kt = 86400.0 * area_f64 / 1e6
    fac_mw = area_f64 / 1e6
    d1920_strs = np.array([d.strftime("%Y-%m-%d") for d in dates_1920])

    rows_t4 = []
    for _, erow in ep_df.iterrows():
        ep = erow["episodio"]
        d0 = pd.Timestamp(erow["inicio"])
        d1_excl = pd.Timestamp(erow["fin_exclusivo"])
        d1_incl = d1_excl - pd.Timedelta(days=1)
        ep_dates = [d.strftime("%Y-%m-%d") for d in pd.date_range(d0, d1_incl, freq="D")]
        idx_bool = np.isin(d1920_strs, ep_dates)

        pm_cont_d = (cubes["pm2p5fire"][idx_bool][:, mask_cont].astype(np.float64) * fac_kt[mask_cont][None, :]).sum(axis=1)
        co_cont_d = (cubes["cofire"][idx_bool][:, mask_cont].astype(np.float64) * fac_kt[mask_cont][None, :]).sum(axis=1)
        pm_wrf_d = (cubes["pm2p5fire"][idx_bool][:, mask_wrf].astype(np.float64) * fac_kt[mask_wrf][None, :]).sum(axis=1)
        co_wrf_d = (cubes["cofire"][idx_bool][:, mask_wrf].astype(np.float64) * fac_kt[mask_wrf][None, :]).sum(axis=1)
        pg_cont_d = (cubes["frpfire"][idx_bool][:, mask_cont].astype(np.float64) * fac_mw[mask_cont][None, :]).sum(axis=1)
        pg_wrf_d = (cubes["frpfire"][idx_bool][:, mask_wrf].astype(np.float64) * fac_mw[mask_wrf][None, :]).sum(axis=1)

        pm_c_cell = cubes["pm2p5fire"][idx_bool][:, mask_cont].astype(np.float64) * fac_kt[mask_cont][None, :]
        mami_c = cubes["mami"][idx_bool][:, mask_cont].astype(np.float64)
        apt_c = cubes["apt"][idx_bool][:, mask_cont].astype(np.float64)
        vm = (pm_c_cell > 0) & (mami_c > 0)
        va = (pm_c_cell > 0) & (apt_c > 0)
        mami_wm = float(np.sum(mami_c[vm] * pm_c_cell[vm]) / np.sum(pm_c_cell[vm])) if np.any(vm) else np.nan
        apt_wm = float(np.sum(apt_c[va] * pm_c_cell[va]) / np.sum(pm_c_cell[va])) if np.any(va) else np.nan

        sv_c = daily_cont.loc[ep_dates, "sv_mw"].dropna()
        sv_w = daily_wrf.loc[ep_dates, "sv_mw"].dropna()

        nota = ""
        if ep in ("E03", "E04"):
            nota = "Solapamiento nominal E03/E04 en 2019-09-12"

        rows_t4.append(
            {
                "episodio": ep,
                "inicio": d0.strftime("%Y-%m-%d"),
                "fin_inclusivo": d1_incl.strftime("%Y-%m-%d"),
                "n_dias": len(ep_dates),
                "pm2p5_cont_kt": round(float(pm_cont_d.sum()), 3),
                "pm2p5_pico_dia_kt": round(float(pm_cont_d.max()), 3),
                "co_cont_kt": round(float(co_cont_d.sum()), 2),
                "co_pico_dia_kt": round(float(co_cont_d.max()), 2),
                "pct_pm2p5_wrf_chimere": round(100.0 * float(pm_wrf_d.sum()) / float(pm_cont_d.sum()), 2) if pm_cont_d.sum() > 0 else np.nan,
                "pct_co_wrf_chimere": round(100.0 * float(co_wrf_d.sum()) / float(co_cont_d.sum()), 2) if co_cont_d.sum() > 0 else np.nan,
                "pg_media_cont_MW": round(float(pg_cont_d.mean()), 2),
                "pg_media_wrf_MW": round(float(pg_wrf_d.mean()), 2),
                "sv_media_cont_MW": round(float(sv_c.mean()), 2),
                "sv_media_wrf_MW": round(float(sv_w.mean()), 2),
                "mami_pond_masa_m": round(mami_wm, 1) if np.isfinite(mami_wm) else np.nan,
                "apt_pond_masa_m": round(apt_wm, 1) if np.isfinite(apt_wm) else np.nan,
                "notas": nota,
            }
        )

    # Fila 2024-09
    d24_strs = [d.strftime("%Y-%m-%d") for d in dates_24]
    pm_cont_24 = (cubes24["pm2p5fire"][:, mask_cont].astype(np.float64) * fac_kt[mask_cont][None, :]).sum(axis=1)
    co_cont_24 = (cubes24["cofire"][:, mask_cont].astype(np.float64) * fac_kt[mask_cont][None, :]).sum(axis=1)
    pm_wrf_24 = (cubes24["pm2p5fire"][:, mask_wrf].astype(np.float64) * fac_kt[mask_wrf][None, :]).sum(axis=1)
    co_wrf_24 = (cubes24["cofire"][:, mask_wrf].astype(np.float64) * fac_kt[mask_wrf][None, :]).sum(axis=1)
    pg_cont_24 = (cubes24["frpfire"][:, mask_cont].astype(np.float64) * fac_mw[mask_cont][None, :]).sum(axis=1)
    pg_wrf_24 = (cubes24["frpfire"][:, mask_wrf].astype(np.float64) * fac_mw[mask_wrf][None, :]).sum(axis=1)

    pm_c_cell = cubes24["pm2p5fire"][:, mask_cont].astype(np.float64) * fac_kt[mask_cont][None, :]
    mami_c = cubes24["mami"][:, mask_cont].astype(np.float64)
    apt_c = cubes24["apt"][:, mask_cont].astype(np.float64)
    vm = (pm_c_cell > 0) & (mami_c > 0)
    va = (pm_c_cell > 0) & (apt_c > 0)
    mami_wm = float(np.sum(mami_c[vm] * pm_c_cell[vm]) / np.sum(pm_c_cell[vm])) if np.any(vm) else np.nan
    apt_wm = float(np.sum(apt_c[va] * pm_c_cell[va]) / np.sum(pm_c_cell[va])) if np.any(va) else np.nan

    sv_c24 = daily_cont.loc[d24_strs, "sv_mw"].dropna()
    sv_w24 = daily_wrf.loc[d24_strs, "sv_mw"].dropna()

    nota_24 = (
        f"NC vs GRIB (12 d): max_rel_err pm2p5={max_rel_err['pm2p5fire']:.2e}, "
        f"co={max_rel_err['cofire']:.2e}, frp={max_rel_err['frpfire']:.2e}; "
        f"VIIRS sin filas en 2024-09-26 (n_validos={len(sv_c24)}/30)"
    )
    rows_t4.append(
        {
            "episodio": "2024-09",
            "inicio": "2024-09-01",
            "fin_inclusivo": "2024-09-30",
            "n_dias": 30,
            "pm2p5_cont_kt": round(float(pm_cont_24.sum()), 3),
            "pm2p5_pico_dia_kt": round(float(pm_cont_24.max()), 3),
            "co_cont_kt": round(float(co_cont_24.sum()), 2),
            "co_pico_dia_kt": round(float(co_cont_24.max()), 2),
            "pct_pm2p5_wrf_chimere": round(100.0 * float(pm_wrf_24.sum()) / float(pm_cont_24.sum()), 2),
            "pct_co_wrf_chimere": round(100.0 * float(co_wrf_24.sum()) / float(co_cont_24.sum()), 2),
            "pg_media_cont_MW": round(float(pg_cont_24.mean()), 2),
            "pg_media_wrf_MW": round(float(pg_wrf_24.mean()), 2),
            "sv_media_cont_MW": round(float(sv_c24.mean()), 2),
            "sv_media_wrf_MW": round(float(sv_w24.mean()), 2),
            "mami_pond_masa_m": round(mami_wm, 1),
            "apt_pond_masa_m": round(apt_wm, 1),
            "notas": nota_24,
        }
    )

    t4 = pd.DataFrame(rows_t4)
    t4.to_csv(TAB_DIR / "04_episodios_E01_E15_y_202409.tsv", sep="\t", index=False)
    print("Guardada tabla 04:", len(t4), "filas")
    return t4


def main():
    area_m2, mask_cont, mask_wrf, (ring_lon, ring_lat) = build_grid_and_masks()
    daily_cont, daily_wrf, sv_cube, indet_dates = process_viirs(mask_cont, mask_wrf)
    dates_1920, cubes = load_gfas_2019_2020()
    gfas_daily = compute_gfas_table(dates_1920, cubes, area_m2, mask_cont, mask_wrf)
    compute_contrast_table(
        dates_1920, sv_cube, cubes, daily_cont, daily_wrf, gfas_daily, area_m2, mask_cont, mask_wrf
    )
    dates_24, cubes24, max_abs_err, max_rel_err = load_gfas_sep2024_and_verify()
    compute_episodes_table(
        dates_1920, cubes, daily_cont, daily_wrf, dates_24, cubes24, max_abs_err, max_rel_err, area_m2, mask_cont, mask_wrf
    )

    # Guardar caché compacto para figuras (mapa acumulado PM2.5 2019-2020 en t/km2 y series diarias 2019-2020)
    # Masa acumulada por celda en toneladas / km2 = (86400 * sum(q) / 1e3) * 1e6 / 1e6?
    # Nota: q [kg m-2 s-1] * 86400 [s/d] = kg m-2 d-1 = 1000 t km-2 d-1 -> * 1000 para t/km2
    pm_cum_t_km2 = cubes["pm2p5fire"].astype(np.float64).sum(axis=0) * 86400.0 * 1000.0
    pm_cum_t_km2[~mask_cont] = np.nan

    d1920_strs = [d.strftime("%Y-%m-%d") for d in dates_1920]
    np.savez_compressed(
        "/tmp/cache_incendios_plot.npz",
        lat_centers=LAT_CENTERS,
        lon_centers=LON_CENTERS,
        mask_cont=mask_cont,
        mask_wrf=mask_wrf,
        ring_lon=ring_lon,
        ring_lat=ring_lat,
        pm_cum_t_km2=pm_cum_t_km2,
        dates_1920=np.array(d1920_strs),
        sv_1920_cont=daily_cont.loc[d1920_strs, "sv_mw"].to_numpy(dtype=np.float64),
        pg_1920_cont=gfas_daily["cont_comun"].loc[d1920_strs, "pg_mw"].to_numpy(dtype=np.float64),
        pm_1920_cont=gfas_daily["cont_comun"].loc[d1920_strs, "pm2p5fire_kt"].to_numpy(dtype=np.float64),
        sv_1920_wrf=daily_wrf.loc[d1920_strs, "sv_mw"].to_numpy(dtype=np.float64),
        pg_1920_wrf=gfas_daily["wrf_chimere"].loc[d1920_strs, "pg_mw"].to_numpy(dtype=np.float64),
        indet_dates=np.array(indet_dates),
    )
    print("Caché guardado en /tmp/cache_incendios_plot.npz")


if __name__ == "__main__":
    main()
