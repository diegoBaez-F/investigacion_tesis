#!/usr/bin/env python3
"""Etapa 2: Contraste temporal exploratorio de las 6 hipótesis sobre soporte común.

Utiliza exclusivamente los 32 CSV originales de FIUNA (sin PM2.5 ni CHIMERE, y
sin interpolar datos faltantes) frente a DINAC/Meteostat y ERA5 de superficie.
"""

from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
import pytz
from netCDF4 import Dataset

from auditar_procedencia_y_relojes import (
    BASE_OUT,
    DINAC_2019_2020_CSV,
    DINAC_2019_2025_CSV,
    ERA5_SURFACE_DIR,
    METEOSTAT_86218_NO_MODEL,
    STATIONS_MASTER_CSV,
    TABLAS_DIR,
    read_fiuna_csv,
    resolve_fiuna_raw_dir,
)


HYPOTHESES = [
    "H_UTC+2",
    "H_UTC+3",
    "H_UTC+4",
    "H_UTC+5",
    "H_Asuncion",
    "H_Efectiva",
]

REGIMES = [
    ("R1_2019_inv", "2019-04-01", "2019-10-07"),
    ("R2_19_20_ver", "2019-10-09", "2020-03-22"),
    ("R3_2020_inv", "2020-03-24", "2020-10-01"),
    ("R4_20_21_ver", "2020-10-07", "2021-03-28"),
    ("R5_2021_inv", "2021-03-30", "2021-10-03"),
    ("R6_2021_ver", "2021-10-05", "2021-12-31"),
]


def load_dinac_references() -> dict[str, pd.DataFrame]:
    d25 = pd.read_csv(DINAC_2019_2025_CSV)
    d25["utc"] = pd.to_datetime(d25["time"])
    d25 = d25[(d25["utc"] >= "2019-01-01") & (d25["utc"] <= "2022-01-05")].set_index("utc").sort_index()
    d25["dtemp"] = d25["temp"].to_numpy() - d25["temp"].reindex(d25.index - pd.Timedelta(hours=1)).to_numpy()
    d25["dpres"] = d25["pres"].to_numpy() - d25["pres"].reindex(d25.index - pd.Timedelta(hours=1)).to_numpy()

    d20 = pd.read_csv(DINAC_2019_2020_CSV)
    d20["utc"] = pd.to_datetime(d20["time"])
    d20 = d20.set_index("utc").sort_index()
    d20["dtemp"] = d20["temp"].to_numpy() - d20["temp"].reindex(d20.index - pd.Timedelta(hours=1)).to_numpy()
    d20["dpres"] = d20["pres"].to_numpy() - d20["pres"].reindex(d20.index - pd.Timedelta(hours=1)).to_numpy()

    d_nm = pd.read_csv(METEOSTAT_86218_NO_MODEL)
    d_nm["utc"] = pd.to_datetime(d_nm["time"])
    d_nm = d_nm.set_index("utc").sort_index()
    d_nm["dtemp"] = d_nm["temp"].to_numpy() - d_nm["temp"].reindex(d_nm.index - pd.Timedelta(hours=1)).to_numpy()
    d_nm["dpres"] = d_nm["pres"].to_numpy() - d_nm["pres"].reindex(d_nm.index - pd.Timedelta(hours=1)).to_numpy()

    # Serie sinóptica homogénea cada 3 horas (00,03,06,09,12,15,18,21 UTC)
    d_syn = d25.copy()
    non_syn = (d_syn.index.hour % 3) != 0
    d_syn.loc[non_syn, ["temp", "pres", "dtemp", "dpres"]] = np.nan
    # Diferencia de 3 horas entre reportes SYNOP QFF consecutivos
    d_syn["dpres_3h"] = (
        d_syn["pres"].to_numpy() - d_syn["pres"].reindex(d_syn.index - pd.Timedelta(hours=3)).to_numpy()
    )

    return {
        "DINAC_2019_2025": d25,
        "DINAC_2019_2020": d20,
        "DINAC_NO_MODEL_19_20": d_nm,
        "DINAC_SYNOP_3H": d_syn,
    }


def load_era5_station_series() -> tuple[dict[int, pd.DataFrame], dict[int, pd.DataFrame]]:
    """Carga ERA5 2019-2020 por estación: (a) celda más cercana y (b) interpolación espacial bilineal."""
    st_meta = pd.read_csv(STATIONS_MASTER_CSV).set_index("station_id")
    with Dataset(ERA5_SURFACE_DIR / "era5_surface_2020_01.nc") as nc0:
        lats = np.asarray(nc0.variables["latitude"][:])  # decreciente: 15.0 -> -60.0
        lons = np.asarray(nc0.variables["longitude"][:])  # creciente: -90.0 -> -30.0

    # Identificar sub-caja espacial alrededor de Gran Asunción (-24.5..-25.75, -58.0..-57.0)
    lat_mask = (lats <= -24.5) & (lats >= -25.75)
    lon_mask = (lons >= -58.0) & (lons <= -57.0)
    lat_idx = np.where(lat_mask)[0]
    lon_idx = np.where(lon_mask)[0]
    sub_lats = lats[lat_idx]
    sub_lons = lons[lon_idx]

    vt_list = []
    t2m_blocks = []
    sp_blocks = []
    for nc_path in sorted(ERA5_SURFACE_DIR.glob("era5_surface_*.nc")):
        with Dataset(nc_path) as nc:
            vt = pd.to_datetime(nc.variables["valid_time"][:], unit="s", utc=False)
            t2m = np.asarray(nc.variables["t2m"][:, lat_idx[0] : lat_idx[-1] + 1, lon_idx[0] : lon_idx[-1] + 1]) - 273.15
            sp = np.asarray(nc.variables["sp"][:, lat_idx[0] : lat_idx[-1] + 1, lon_idx[0] : lon_idx[-1] + 1]) / 100.0
            vt_list.append(pd.Series(vt))
            t2m_blocks.append(t2m)
            sp_blocks.append(sp)

    full_vt = pd.Index(pd.concat(vt_list, ignore_index=True))
    full_t2m = np.concatenate(t2m_blocks, axis=0)
    full_sp = np.concatenate(sp_blocks, axis=0)

    nearest_by_st: dict[int, pd.DataFrame] = {}
    bilinear_by_st: dict[int, pd.DataFrame] = {}

    for st_num in range(1, 11):
        row = st_meta.loc[f"Estacion{st_num}"]
        slat, slon = float(row["latitude"]), float(row["longitude"])
        il = int(np.argmin(np.abs(sub_lats - slat)))
        jl = int(np.argmin(np.abs(sub_lons - slon)))

        df_near = pd.DataFrame(
            {"temp": full_t2m[:, il, jl], "pres": full_sp[:, il, jl]},
            index=full_vt,
        ).sort_index()
        df_near["dtemp"] = df_near["temp"].to_numpy() - df_near["temp"].reindex(df_near.index - pd.Timedelta(hours=1)).to_numpy()
        df_near["dpres"] = df_near["pres"].to_numpy() - df_near["pres"].reindex(df_near.index - pd.Timedelta(hours=1)).to_numpy()
        nearest_by_st[st_num] = df_near

        # Interpolación bilineal espacial (sin interpolación temporal)
        # sub_lats es decreciente (paso -0.25), sub_lons creciente (paso +0.25)
        i_north = int(np.searchsorted(-sub_lats, -slat) - 1)
        i_north = max(0, min(i_north, len(sub_lats) - 2))
        i_south = i_north + 1
        j_west = int(np.searchsorted(sub_lons, slon) - 1)
        j_west = max(0, min(j_west, len(sub_lons) - 2))
        j_east = j_west + 1

        lat_n, lat_s = sub_lats[i_north], sub_lats[i_south]
        lon_w, lon_e = sub_lons[j_west], sub_lons[j_east]
        wy = (lat_n - slat) / (lat_n - lat_s)
        wx = (slon - lon_w) / (lon_e - lon_w)

        t_bil = (
            (1 - wy) * (1 - wx) * full_t2m[:, i_north, j_west]
            + (1 - wy) * wx * full_t2m[:, i_north, j_east]
            + wy * (1 - wx) * full_t2m[:, i_south, j_west]
            + wy * wx * full_t2m[:, i_south, j_east]
        )
        p_bil = (
            (1 - wy) * (1 - wx) * full_sp[:, i_north, j_west]
            + (1 - wy) * wx * full_sp[:, i_north, j_east]
            + wy * (1 - wx) * full_sp[:, i_south, j_west]
            + wy * wx * full_sp[:, i_south, j_east]
        )
        df_bil = pd.DataFrame({"temp": t_bil, "pres": p_bil}, index=full_vt).sort_index()
        df_bil["dtemp"] = df_bil["temp"].to_numpy() - df_bil["temp"].reindex(df_bil.index - pd.Timedelta(hours=1)).to_numpy()
        df_bil["dpres"] = df_bil["pres"].to_numpy() - df_bil["pres"].reindex(df_bil.index - pd.Timedelta(hours=1)).to_numpy()
        bilinear_by_st[st_num] = df_bil

    return nearest_by_st, bilinear_by_st


def localize_america_asuncion_vec(dt_series: pd.Series) -> pd.Series:
    """Localiza en America/Asuncion descartando ambiguas e inexistentes (-> NaT UTC naive)."""
    tz_asu = pytz.timezone("America/Asuncion")
    # Vectorizado con tz_localize de Pandas (equivalente exacto a pytz is_dst=None)
    loc = dt_series.dt.tz_localize(tz_asu, ambiguous="NaT", nonexistent="NaT")
    return loc.dt.tz_convert("UTC").dt.tz_localize(None)


def build_station_hypotheses_df(
    raw_dir: Path,
    st_num: int,
    comp_df: pd.DataFrame,
    seasonal_df: pd.DataFrame,
    filter_extreme_pres: bool = True,
) -> pd.DataFrame:
    """Construye la tabla de filas crudas de una estación con las 6 marcas UTC candidatas."""
    st_name = f"Estacion{st_num}"
    parts = []
    for yr in [2019, 2020, 2021]:
        f = raw_dir / f"Datos {yr}" / f"{st_name}.csv"
        if not f.exists():
            continue
        df, _ = read_fiuna_csv(f, yr)
        df["anio_archivo"] = yr
        df["st_num"] = st_num

        # Marcas UTC para H_UTC+2..+5 y H_Asuncion
        for k in [2, 3, 4, 5]:
            df[f"H_UTC+{k}"] = df["dt_raw"] + pd.Timedelta(hours=k)
        df["H_Asuncion"] = localize_america_asuncion_vec(df["dt_raw"])

        # Construcción interna determinista de H_Efectiva:
        # 1) Restar 60 min exclusivamente en los bloques compensatorios de 24 registros
        dt_adj = df["dt_raw"].copy()
        c_sub = comp_df[(comp_df["st_num"] == st_num) & (comp_df["anio"] == yr)]
        for _, crow in c_sub.iterrows():
            m_blk = (df["csv_line"] >= int(crow["csv_line_inicio"])) & (
                df["csv_line"] <= int(crow["csv_line_fin"])
            )
            dt_adj.loc[m_blk] = dt_adj.loc[m_blk] - pd.Timedelta(minutes=60)

        # 2) Offset estacional por tramo según los saltos internos del archivo
        s_sub = seasonal_df[(seasonal_df["st_num"] == st_num) & (seasonal_df["anio"] == yr)]
        ev_lines = {r["evento"]: int(r["csv_line_nueva"]) for _, r in s_sub.iterrows()}

        offset_hours = np.full(len(df), 3, dtype=int)
        if yr == 2019:
            l_oct = ev_lines["primavera_2019"]
            offset_hours[df["csv_line"].to_numpy() < l_oct] = 4
            offset_hours[df["csv_line"].to_numpy() >= l_oct] = 3
        elif yr == 2020:
            l_mar = ev_lines["otono_2020_enmascarado"]
            l_oct = ev_lines["primavera_2020"]
            lines_arr = df["csv_line"].to_numpy()
            offset_hours[lines_arr < l_mar] = 3
            offset_hours[(lines_arr >= l_mar) & (lines_arr < l_oct)] = 4
            offset_hours[lines_arr >= l_oct] = 3
        elif yr == 2021:
            l_mar = ev_lines["otono_2021"]
            l_oct = ev_lines["primavera_2021"]
            lines_arr = df["csv_line"].to_numpy()
            offset_hours[lines_arr < l_mar] = 3
            offset_hours[(lines_arr >= l_mar) & (lines_arr < l_oct)] = 4
            offset_hours[lines_arr >= l_oct] = 3

        df["H_Efectiva"] = dt_adj + pd.to_timedelta(offset_hours, unit="h")

        if filter_extreme_pres:
            bad = (df["pres_num"] < 900.0) | (df["pres_num"] > 1060.0)
            df.loc[bad, "pres_num"] = np.nan

        keep_cols = ["st_num", "anio_archivo", "csv_line", "id_num", "dt_raw", "temp_num", "pres_num"] + HYPOTHESES
        parts.append(df[keep_cols])

    out = pd.concat(parts, ignore_index=True)
    out["obs_uid"] = np.arange(len(out))
    return out


def prepare_common_support_exact_hourly(
    st_df: pd.DataFrame,
    ref_df: pd.DataFrame,
    dedup_mode: str = "first",
) -> pd.DataFrame:
    """Construye el soporte común estricto entre las 6 hipótesis para marcas exactas :00.

    Cada observación física en marca horaria (:00) solo entra en el soporte común si:
    1) Tiene marca UTC válida y retenida (no descartada ni colisionada) en las 6 hipótesis.
    2) La serie de referencia posee valor finito en las 6 marcas UTC correspondientes.
    Para diferencias de 1h (dpres, dtemp), exige además que la lectura física 60 min
    anterior bajo cada hipótesis exista sin saltos y tenga diferencia de referencia finita.
    """
    # Para cada hipótesis h, deduplicar por marca UTC y extraer las horas en punto (:00)
    h_tables: dict[str, pd.DataFrame] = {}
    for h in HYPOTHESES:
        sub = st_df[st_df[h].notna()].copy()
        if dedup_mode == "first":
            sub = sub.drop_duplicates(subset=[h], keep="first")
        elif dedup_mode == "mean":
            agg = sub.groupby(h, as_index=False)[["temp_num", "pres_num"]].mean()
            first_meta = sub.drop_duplicates(subset=[h], keep="first")[
                [h, "obs_uid", "dt_raw", "st_num", "anio_archivo"]
            ]
            sub = first_meta.merge(agg, on=h, how="inner")
        else:
            raise ValueError(f"dedup_mode desconocido: {dedup_mode}")

        sub = sub.set_index(h).sort_index()
        # Diferencia exacta de 60 minutos dentro de la propia hipótesis h (sin interpolar!)
        prev_idx = sub.index - pd.Timedelta(hours=1)
        sub["dtemp_f"] = sub["temp_num"].to_numpy() - sub["temp_num"].reindex(prev_idx).to_numpy()
        sub["dpres_f"] = sub["pres_num"].to_numpy() - sub["pres_num"].reindex(prev_idx).to_numpy()

        # Filtrar marcas UTC exactamente en :00 minutos
        sub00 = sub[sub.index.minute == 0].copy()
        sub00["utc_h"] = sub00.index
        # Cruzar con la referencia en utc_h
        sub00["ref_temp"] = ref_df["temp"].reindex(sub00.index).to_numpy()
        sub00["ref_pres"] = ref_df["pres"].reindex(sub00.index).to_numpy()
        sub00["ref_dtemp"] = ref_df["dtemp"].reindex(sub00.index).to_numpy()
        sub00["ref_dpres"] = ref_df["dpres"].reindex(sub00.index).to_numpy()
        h_tables[h] = sub00.set_index("obs_uid")

    # Intersección exacta de obs_uid presentes en las 6 hipótesis
    common_uids = h_tables[HYPOTHESES[0]].index
    for h in HYPOTHESES[1:]:
        common_uids = common_uids.intersection(h_tables[h].index)

    base = h_tables["H_Efectiva"].loc[common_uids, ["st_num", "anio_archivo", "dt_raw", "temp_num", "pres_num"]].copy()
    for h in HYPOTHESES:
        ht = h_tables[h].loc[common_uids]
        base[f"utc_{h}"] = ht["utc_h"].to_numpy()
        base[f"dtemp_f_{h}"] = ht["dtemp_f"].to_numpy()
        base[f"dpres_f_{h}"] = ht["dpres_f"].to_numpy()
        base[f"ref_temp_{h}"] = ht["ref_temp"].to_numpy()
        base[f"ref_pres_{h}"] = ht["ref_pres"].to_numpy()
        base[f"ref_dtemp_{h}"] = ht["ref_dtemp"].to_numpy()
        base[f"ref_dpres_{h}"] = ht["ref_dpres"].to_numpy()

    # Máscaras de soporte común por tipo de variable
    valid_temp = base["temp_num"].notna().to_numpy()
    valid_pres = base["pres_num"].notna().to_numpy()
    valid_dtemp = np.ones(len(base), dtype=bool)
    valid_dpres = np.ones(len(base), dtype=bool)
    for h in HYPOTHESES:
        valid_temp &= base[f"ref_temp_{h}"].notna().to_numpy()
        valid_pres &= base[f"ref_pres_{h}"].notna().to_numpy()
        valid_dtemp &= base[f"dtemp_f_{h}"].notna().to_numpy() & base[f"ref_dtemp_{h}"].notna().to_numpy()
        valid_dpres &= base[f"dpres_f_{h}"].notna().to_numpy() & base[f"ref_dpres_{h}"].notna().to_numpy()

    base["common_temp"] = valid_temp
    base["common_pres"] = valid_pres
    base["common_dtemp"] = valid_dtemp
    base["common_dpres"] = valid_dpres
    return base.reset_index()


def compute_metrics_block(
    df_common: pd.DataFrame,
    var_kind: str,  # "pres" | "temp" | "dpres" | "dtemp"
    bootstrap_B: int = 0,
    rng_seed: int = 42,
) -> list[dict[str, object]]:
    """Calcula métricas en soporte común para las 6 hipótesis (por estación centrada si es nivel)."""
    mask_col = f"common_{var_kind}"
    sub = df_common[df_common[mask_col]].copy()
    n = len(sub)
    if n == 0:
        return []

    is_level = var_kind in {"pres", "temp"}
    f_col_fixed = f"{var_kind}_num" if is_level else None

    # Precalcular errores por fila para cada hipótesis (centrando por estación si es nivel)
    sq_errors: dict[str, np.ndarray] = {}
    metrics_by_h: dict[str, dict[str, float]] = {}

    for h in HYPOTHESES:
        if is_level:
            x = sub[f_col_fixed].to_numpy(dtype=float)
            y = sub[f"ref_{var_kind}_{h}"].to_numpy(dtype=float)
            raw_bias = float(np.mean(x - y))
            raw_rmse = float(np.sqrt(np.mean((x - y) ** 2)))
            # Anomalías centradas por estación dentro del bloque evaluado
            # (elimina el escalón barométrico de altitud / reducción SLP sin alterar fase ni amplitud)
            st_ids = sub["st_num"].to_numpy()
            xa = np.empty_like(x)
            ya = np.empty_like(y)
            for sid in np.unique(st_ids):
                m_st = st_ids == sid
                xa[m_st] = x[m_st] - np.mean(x[m_st])
                ya[m_st] = y[m_st] - np.mean(y[m_st])
            err = xa - ya
            sq_errors[h] = err ** 2
            rmse = float(np.sqrt(np.mean(sq_errors[h])))
            mae = float(np.mean(np.abs(err)))
            r_pearson = float(np.corrcoef(xa, ya)[0, 1]) if len(xa) > 2 and np.std(xa) > 0 and np.std(ya) > 0 else np.nan
            r_spearman = float(pd.Series(xa).corr(pd.Series(ya), method="spearman")) if len(xa) > 2 else np.nan
            metrics_by_h[h] = {
                "n_comun": n,
                "sesgo_crudo": round(raw_bias, 4),
                "rmse_crudo": round(raw_rmse, 4),
                "rmse_eval": round(rmse, 4),
                "mae_eval": round(mae, 4),
                "pearson_r": round(r_pearson, 4) if pd.notna(r_pearson) else np.nan,
                "spearman_rho": round(r_spearman, 4) if pd.notna(r_spearman) else np.nan,
            }
        else:
            base_v = var_kind[1:]  # "pres" o "temp"
            x = sub[f"d{base_v}_f_{h}"].to_numpy(dtype=float)
            y = sub[f"ref_d{base_v}_{h}"].to_numpy(dtype=float)
            err = x - y
            sq_errors[h] = err ** 2
            raw_bias = float(np.mean(err))
            rmse = float(np.sqrt(np.mean(sq_errors[h])))
            mae = float(np.mean(np.abs(err)))
            r_pearson = float(np.corrcoef(x, y)[0, 1]) if len(x) > 2 and np.std(x) > 0 and np.std(y) > 0 else np.nan
            r_spearman = float(pd.Series(x).corr(pd.Series(y), method="spearman")) if len(x) > 2 else np.nan
            metrics_by_h[h] = {
                "n_comun": n,
                "sesgo_crudo": round(raw_bias, 4),
                "rmse_crudo": round(rmse, 4),
                "rmse_eval": round(rmse, 4),
                "mae_eval": round(mae, 4),
                "pearson_r": round(r_pearson, 4) if pd.notna(r_pearson) else np.nan,
                "spearman_rho": round(r_spearman, 4) if pd.notna(r_spearman) else np.nan,
            }

    # Bootstrap por bloques diarios (días calendario de dt_raw) frente a H_Efectiva
    boot_ci = {h: (np.nan, np.nan, np.nan) for h in HYPOTHESES}
    if bootstrap_B > 0 and n >= 50:
        days = sub["dt_raw"].dt.floor("D").to_numpy()
        uniq_days, inv_idx = np.unique(days, return_inverse=True)
        n_days = len(uniq_days)
        if n_days >= 5:
            # Sumas de error cuadrático y conteos por día
            counts_d = np.bincount(inv_idx, minlength=n_days).astype(float)
            sums_d = {
                h: np.bincount(inv_idx, weights=sq_errors[h], minlength=n_days)
                for h in HYPOTHESES
            }
            rng = np.random.default_rng(rng_seed)
            draws = rng.integers(0, n_days, size=(bootstrap_B, n_days))
            tot_n = counts_d[draws].sum(axis=1)
            rmse_boot_ef = np.sqrt(sums_d["H_Efectiva"][draws].sum(axis=1) / tot_n)
            for h in HYPOTHESES:
                if h == "H_Efectiva":
                    boot_ci[h] = (0.0, 0.0, 1.0)
                else:
                    rmse_b = np.sqrt(sums_d[h][draws].sum(axis=1) / tot_n)
                    diff_rmse = rmse_b - rmse_boot_ef  # > 0 significa H_Efectiva tiene menor RMSE
                    lo, hi = np.percentile(diff_rmse, [2.5, 97.5])
                    win_prob = float(np.mean(diff_rmse > 0))
                    boot_ci[h] = (round(float(lo), 4), round(float(hi), 4), round(win_prob, 4))

    out_rows = []
    for h in HYPOTHESES:
        m = metrics_by_h[h]
        lo, hi, wp = boot_ci[h]
        out_rows.append(
            {
                "hipotesis": h,
                "variable": var_kind,
                **m,
                "delta_rmse_vs_efectiva": round(m["rmse_eval"] - metrics_by_h["H_Efectiva"]["rmse_eval"], 4),
                "ic95_inf_delta_rmse": lo,
                "ic95_sup_delta_rmse": hi,
                "prob_efectiva_mejor": wp,
            }
        )
    return out_rows


def evaluate_windowed_aggregation_sensitivity(
    raw_dir: Path,
    dinac_ref: pd.DataFrame,
    era5_near: dict[int, pd.DataFrame],
    comp_df: pd.DataFrame,
    seasonal_df: pd.DataFrame,
) -> pd.DataFrame:
    """Evalúa sensibilidad a: (a) :00 exacto, (b) media centrada [-30m,+25m], (c) media izquierda [00m,+55m],
    (d) media de duplicados, y (e) sin filtrar el outlier 52382.8 hPa en Estacion3 2019."""
    rows = []
    # Tomamos Estacion4 (continua 2019-2021) y Estacion3 (para comprobar el outlier de 2019)
    st4 = build_station_hypotheses_df(raw_dir, 4, comp_df, seasonal_df, filter_extreme_pres=True)
    ref_e4 = era5_near[4]

    # 1. Exact :00 first vs mean duplicates en Estacion4 vs ERA5 (2019-2020)
    for dmode in ["first", "mean"]:
        cs = prepare_common_support_exact_hourly(st4, ref_e4, dedup_mode=dmode)
        for vk in ["pres", "dpres", "temp", "dtemp"]:
            for r in compute_metrics_block(cs, vk):
                rows.append({"esquema": f"exacto_00_dedup_{dmode}_Est04_vs_ERA5", **r})

    # 2. Media horaria centrada [u-30m, u+25m] vs media izquierda [u, u+55m] en Estacion4 (R1 invierno 2019 y R2 verano 19-20)
    s4_raw = st4.drop_duplicates(subset=["dt_raw"], keep="first").set_index("dt_raw").sort_index()
    for scheme_name, shift_min in [("media_centrada_[-30m,+25m]", 30), ("media_izquierda_[00m,+55m]", 0)]:
        # Si desplazamos +30 min antes de floor('1h'), la ventana [u-30m, u+25m] cae en la etiqueta u!
        shifted_idx = s4_raw.index + pd.Timedelta(minutes=shift_min)
        tmp = s4_raw[["temp_num", "pres_num"]].copy()
        tmp.index = shifted_idx
        grp = tmp.resample("1h")
        cnt = grp.count()
        agg = grp.mean()
        agg[cnt < 9] = np.nan
        agg["dpres"] = agg["pres_num"].to_numpy() - agg["pres_num"].reindex(agg.index - pd.Timedelta(hours=1)).to_numpy()
        agg["dtemp"] = agg["temp_num"].to_numpy() - agg["temp_num"].reindex(agg.index - pd.Timedelta(hours=1)).to_numpy()

        for rname, d0, d1 in [("R1_2019_inv", "2019-04-18", "2019-10-07"), ("R2_19_20_ver", "2019-10-09", "2020-03-22")]:
            sub_a = agg.loc[d0:d1]
            # Soporte común entre +2h..+5h frente a ERA5
            for vk, fcol, ecol in [("dpres", "dpres", "dpres"), ("dtemp", "dtemp", "dtemp")]:
                valid = sub_a[fcol].notna().to_numpy()
                for k in [2, 3, 4, 5]:
                    valid &= ref_e4[ecol].reindex(sub_a.index + pd.Timedelta(hours=k)).notna().to_numpy()
                sc = sub_a[valid]
                for k in [2, 3, 4, 5]:
                    x = sc[fcol].to_numpy()
                    y = ref_e4[ecol].reindex(sc.index + pd.Timedelta(hours=k)).to_numpy()
                    rmse = float(np.sqrt(np.mean((x - y) ** 2)))
                    r_p = float(np.corrcoef(x, y)[0, 1])
                    rows.append(
                        {
                            "esquema": f"{scheme_name}_{rname}_Est04_vs_ERA5",
                            "hipotesis": f"H_UTC+{k}",
                            "variable": vk,
                            "n_comun": len(sc),
                            "sesgo_crudo": round(float(np.mean(x - y)), 4),
                            "rmse_crudo": round(rmse, 4),
                            "rmse_eval": round(rmse, 4),
                            "mae_eval": round(float(np.mean(np.abs(x - y))), 4),
                            "pearson_r": round(r_p, 4),
                            "spearman_rho": round(float(pd.Series(x).corr(pd.Series(y), method="spearman")), 4),
                            "delta_rmse_vs_efectiva": np.nan,
                            "ic95_inf_delta_rmse": np.nan,
                            "ic95_sup_delta_rmse": np.nan,
                            "prob_efectiva_mejor": np.nan,
                        }
                    )

    # 3. Sensibilidad al único outlier 52382.8 hPa en Estacion3 (2019)
    for filt_flag, tag in [(False, "sin_filtrar_52382hPa"), (True, "excluyendo_unico_52382hPa")]:
        st3 = build_station_hypotheses_df(raw_dir, 3, comp_df, seasonal_df, filter_extreme_pres=filt_flag)
        cs3 = prepare_common_support_exact_hourly(st3[st3["anio_archivo"] == 2019], dinac_ref)
        for r in compute_metrics_block(cs3, "pres"):
            rows.append({"esquema": f"Est03_2019_{tag}_vs_DINAC", **r})

    return pd.DataFrame(rows)


def evaluate_subhourly_5min_drift(
    raw_dir: Path,
    dinac_ref: pd.DataFrame,
    era5_near: dict[int, pd.DataFrame],
) -> pd.DataFrame:
    """Cuantifica en pasos exactos de 5 minutos (sin interpolar!) el desfase por estación y régimen."""
    st_5m: dict[int, pd.DataFrame] = {}
    for st_num in range(1, 11):
        parts = []
        for yr in [2019, 2020, 2021]:
            f = raw_dir / f"Datos {yr}" / f"Estacion{st_num}.csv"
            if not f.exists():
                continue
            df, _ = read_fiuna_csv(f, yr)
            bad = (df["pres_num"] < 900.0) | (df["pres_num"] > 1060.0)
            df.loc[bad, "pres_num"] = np.nan
            parts.append(df[["dt_raw", "pres_num", "temp_num"]])
        full = (
            pd.concat(parts, ignore_index=True)
            .drop_duplicates(subset=["dt_raw"], keep="first")
            .set_index("dt_raw")
            .sort_index()
        )
        full["dpres_1h"] = (
            full["pres_num"].to_numpy()
            - full["pres_num"].reindex(full.index - pd.Timedelta(minutes=60)).to_numpy()
        )
        full["dtemp_1h"] = (
            full["temp_num"].to_numpy()
            - full["temp_num"].reindex(full.index - pd.Timedelta(minutes=60)).to_numpy()
        )
        st_5m[st_num] = full

    rows = []
    s10_dp = st_5m[10]["dpres_1h"]
    for rname, d0, d1 in REGIMES:
        sub10 = s10_dp.loc[d0:d1].dropna()
        is_era_avail = d0 < "2021-01-01"
        nominal_off_min = 240 if "inv" in rname else 180

        for st_num in range(1, 11):
            sk = st_5m[st_num].loc[d0:d1]
            if len(sk["pres_num"].dropna()) < 500:
                continue

            # Desfase relativo entre estaciones respecto de Estacion10 (reloj más estable)
            best_rel_min, best_rel_r = 0, -9.0
            if st_num == 10:
                best_rel_min, best_rel_r = 0, 1.0
            else:
                subk_dp = sk["dpres_1h"].dropna()
                for m_shift in range(-60, 65, 5):
                    v10 = sub10.reindex(subk_dp.index + pd.Timedelta(minutes=m_shift)).to_numpy()
                    vk = subk_dp.to_numpy()
                    valid = ~np.isnan(v10)
                    if valid.sum() >= 300:
                        r = float(np.corrcoef(vk[valid], v10[valid])[0, 1])
                        if r > best_rel_r:
                            best_rel_r, best_rel_min = r, m_shift

            # Barrido de 5 min frente a DINAC (y ERA5 en 2019-2020) usando anomalía de presión
            best_din_m, best_din_rmse = 0, 999.0
            best_era_m, best_era_rmse = np.nan, np.nan
            for dmin in range(150, 335, 5):
                req_min = (-dmin) % 60
                sub_f = sk[sk.index.minute == req_min]
                utc_idx = sub_f.index + pd.Timedelta(minutes=dmin)
                pf = sub_f["pres_num"].to_numpy()

                pdin = dinac_ref["pres"].reindex(utc_idx).to_numpy()
                vd = ~np.isnan(pf) & ~np.isnan(pdin)
                if vd.sum() >= 150:
                    rmse_d = float(np.sqrt(np.mean(((pf[vd] - pf[vd].mean()) - (pdin[vd] - pdin[vd].mean())) ** 2)))
                    if rmse_d < best_din_rmse:
                        best_din_rmse, best_din_m = rmse_d, dmin

                if is_era_avail:
                    pera = era5_near[st_num]["pres"].reindex(utc_idx).to_numpy()
                    ve = ~np.isnan(pf) & ~np.isnan(pera)
                    if ve.sum() >= 150:
                        rmse_e = float(np.sqrt(np.mean(((pf[ve] - pf[ve].mean()) - (pera[ve] - pera[ve].mean())) ** 2)))
                        if np.isnan(best_era_rmse) or rmse_e < best_era_rmse:
                            best_era_rmse, best_era_m = rmse_e, dmin

            rows.append(
                {
                    "regimen": rname,
                    "fecha_inicio": d0,
                    "fecha_fin": d1,
                    "st_num": st_num,
                    "estacion": f"Estacion{st_num}",
                    "offset_nominal_civil_min": nominal_off_min,
                    "lag_relativo_vs_Est10_min": -best_rel_min,  # >0 significa reloj más atrasado que Est10
                    "corr_dpres_vs_Est10": round(best_rel_r, 4),
                    "optimo_dinac_min": best_din_m,
                    "atraso_sobre_nominal_dinac_min": best_din_m - nominal_off_min,
                    "rmse_panom_dinac_hpa": round(best_din_rmse, 4),
                    "optimo_era5_min": best_era_m,
                    "atraso_sobre_nominal_era5_min": (best_era_m - nominal_off_min) if pd.notna(best_era_m) else np.nan,
                    "rmse_panom_era5_hpa": round(float(best_era_rmse), 4) if pd.notna(best_era_rmse) else np.nan,
                }
            )
    return pd.DataFrame(rows)


def extract_example_aligned_series(
    st_dfs: dict[int, pd.DataFrame],
    dinac_ref: pd.DataFrame,
    era5_near: dict[int, pd.DataFrame],
) -> pd.DataFrame:
    """Extrae ventanas reales puntuales para las figuras de series alineadas."""
    records = []

    # Caso A: Bloque compensatorio del 2020-03-08 (00:00 a 10:00 UTC) en Estacion4
    # Caso B: Retroceso enmascarado del 2020-03-23 (2020-03-21 18:00 a 2020-03-24 18:00 UTC) en Estacion4
    # Caso C: Desfase escalonado de octubre 2020 (2020-10-02 00:00 a 2020-10-05 12:00 UTC) comparando Estacion9 (saltó 10-02 05:45) vs Estacion4 (saltó 10-04 15:50)
    # Caso D: Divergencia otoño 2021 (2021-03-27 18:00 a 2021-03-30 12:00 UTC) en Estacion1
    windows = [
        ("compensatorio_2020_03_08", [4], "2020-03-08 02:00:00", "2020-03-08 12:00:00"),
        ("otono_2020_enmascarado", [4], "2020-03-21 18:00:00", "2020-03-24 18:00:00"),
        ("octubre_2020_escalonado", [4, 9], "2020-10-02 00:00:00", "2020-10-05 12:00:00"),
        ("otono_2021_divergencia", [1], "2021-03-27 18:00:00", "2021-03-30 12:00:00"),
    ]

    for wname, st_list, u0, u1 in windows:
        utc_grid = pd.date_range(u0, u1, freq="1h")
        for st_num in st_list:
            sdf = st_dfs[st_num]
            # Extraer lecturas horarias (:00) bajo H_Asuncion, H_Efectiva, H_UTC+3 y H_UTC+4
            by_h = {}
            for h in ["H_UTC+3", "H_UTC+4", "H_Asuncion", "H_Efectiva"]:
                sub = sdf[sdf[h].notna()].drop_duplicates(subset=[h], keep="first").set_index(h)
                by_h[h] = sub[["pres_num", "temp_num"]].reindex(utc_grid)

            for u in utc_grid:
                era_p = float(era5_near[st_num]["pres"].get(u, np.nan)) if u.year <= 2020 else np.nan
                era_t = float(era5_near[st_num]["temp"].get(u, np.nan)) if u.year <= 2020 else np.nan
                din_p = float(dinac_ref["pres"].get(u, np.nan))
                din_t = float(dinac_ref["temp"].get(u, np.nan))
                records.append(
                    {
                        "ventana": wname,
                        "st_num": st_num,
                        "utc": str(u),
                        "dinac_pres": din_p,
                        "dinac_temp": din_t,
                        "era5_pres": era_p,
                        "era5_temp": era_t,
                        "pres_H_Efectiva": float(by_h["H_Efectiva"].loc[u, "pres_num"]),
                        "temp_H_Efectiva": float(by_h["H_Efectiva"].loc[u, "temp_num"]),
                        "pres_H_Asuncion": float(by_h["H_Asuncion"].loc[u, "pres_num"]),
                        "temp_H_Asuncion": float(by_h["H_Asuncion"].loc[u, "temp_num"]),
                        "pres_H_UTC+3": float(by_h["H_UTC+3"].loc[u, "pres_num"]),
                        "pres_H_UTC+4": float(by_h["H_UTC+4"].loc[u, "pres_num"]),
                    }
                )
    return pd.DataFrame(records)


def main() -> None:
    TABLAS_DIR.mkdir(parents=True, exist_ok=True)
    raw_dir = resolve_fiuna_raw_dir()

    comp_df = pd.read_csv(TABLAS_DIR / "bloques_compensatorios_22.tsv", sep="\t")
    seasonal_df = pd.read_csv(TABLAS_DIR / "ajustes_estacionales_red.tsv", sep="\t")

    print("1. Cargando referencias DINAC/Meteostat y ERA5...")
    dinac_refs = load_dinac_references()
    era5_near, era5_bil = load_era5_station_series()

    print("2. Construyendo tablas por estación (Estacion1..Estacion10) para las 6 hipótesis...")
    st_dfs: dict[int, pd.DataFrame] = {}
    cs_dinac25_list = []
    cs_dinac20_list = []
    cs_dinac_nm_list = []
    cs_dinac_syn_list = []
    cs_era5_near_list = []
    cs_era5_bil_list = []

    for st_num in range(1, 11):
        sdf = build_station_hypotheses_df(raw_dir, st_num, comp_df, seasonal_df, filter_extreme_pres=True)
        st_dfs[st_num] = sdf
        cs_dinac25_list.append(prepare_common_support_exact_hourly(sdf, dinac_refs["DINAC_2019_2025"]))
        sdf_19_20 = sdf[sdf["anio_archivo"].isin([2019, 2020])]
        cs_dinac20_list.append(prepare_common_support_exact_hourly(sdf_19_20, dinac_refs["DINAC_2019_2020"]))
        cs_dinac_nm_list.append(prepare_common_support_exact_hourly(sdf_19_20, dinac_refs["DINAC_NO_MODEL_19_20"]))
        cs_dinac_syn_list.append(prepare_common_support_exact_hourly(sdf, dinac_refs["DINAC_SYNOP_3H"]))
        cs_era5_near_list.append(prepare_common_support_exact_hourly(sdf_19_20, era5_near[st_num]))
        cs_era5_bil_list.append(prepare_common_support_exact_hourly(sdf_19_20, era5_bil[st_num]))

    cs_dinac25 = pd.concat(cs_dinac25_list, ignore_index=True)
    cs_dinac20 = pd.concat(cs_dinac20_list, ignore_index=True)
    cs_dinac_nm = pd.concat(cs_dinac_nm_list, ignore_index=True)
    cs_dinac_syn = pd.concat(cs_dinac_syn_list, ignore_index=True)
    cs_era5_near = pd.concat(cs_era5_near_list, ignore_index=True)
    cs_era5_bil = pd.concat(cs_era5_bil_list, ignore_index=True)

    print("3. Evaluando contraste global con intervalos bootstrap por bloques diarios...")
    global_rows = []
    datasets_global = [
        ("DINAC_2019_2021_completo", cs_dinac25, ["pres", "dpres", "temp", "dtemp"], 1000),
        ("DINAC_2019_2020_csv_original", cs_dinac20, ["pres", "dpres", "temp", "dtemp"], 500),
        ("DINAC_2019_2020_sin_modelo", cs_dinac_nm, ["pres", "dpres", "temp", "dtemp"], 500),
        ("DINAC_2019_2021_solo_SYNOP_3h", cs_dinac_syn, ["pres", "temp"], 500),
        ("ERA5_2019_2020_celda_cercana", cs_era5_near, ["pres", "dpres", "temp", "dtemp"], 1000),
        ("ERA5_2019_2020_bilineal_espacial", cs_era5_bil, ["pres", "dpres", "temp", "dtemp"], 500),
    ]
    for ref_tag, cs_df, vlist, b_iter in datasets_global:
        for vk in vlist:
            for r in compute_metrics_block(cs_df, vk, bootstrap_B=b_iter):
                global_rows.append({"referencia": ref_tag, **r})
    pd.DataFrame(global_rows).to_csv(TABLAS_DIR / "contraste_global_hipotesis.tsv", sep="\t", index=False)

    print("4. Evaluando contraste por estación y régimen estacional (R1..R6)...")
    st_reg_rows = []
    for rname, d0, d1 in REGIMES:
        for st_num in range(1, 11):
            sub_d = cs_dinac25[
                (cs_dinac25["st_num"] == st_num)
                & (cs_dinac25["dt_raw"] >= d0)
                & (cs_dinac25["dt_raw"] <= f"{d1} 23:59:59")
            ]
            for vk in ["pres", "dpres", "temp", "dtemp"]:
                for r in compute_metrics_block(sub_d, vk):
                    st_reg_rows.append({"referencia": "DINAC", "regimen": rname, "st_num": st_num, **r})
            if d0 < "2021-01-01":
                sub_e = cs_era5_near[
                    (cs_era5_near["st_num"] == st_num)
                    & (cs_era5_near["dt_raw"] >= d0)
                    & (cs_era5_near["dt_raw"] <= f"{d1} 23:59:59")
                ]
                for vk in ["pres", "dpres", "temp", "dtemp"]:
                    for r in compute_metrics_block(sub_e, vk):
                        st_reg_rows.append({"referencia": "ERA5", "regimen": rname, "st_num": st_num, **r})
    pd.DataFrame(st_reg_rows).to_csv(TABLAS_DIR / "contraste_por_estacion_regimen.tsv", sep="\t", index=False)

    print("5. Evaluando evolución mensual (33 meses: 2019-04 a 2021-12) y consenso entre estaciones...")
    monthly_rows = []
    for m in pd.period_range("2019-04", "2021-12", freq="M"):
        m_str = str(m)
        sub_md = cs_dinac25[cs_dinac25["dt_raw"].dt.to_period("M") == m]
        for vk in ["pres", "dpres", "temp", "dtemp"]:
            m_res = compute_metrics_block(sub_md, vk, bootstrap_B=300)
            # Contar en cuántas estaciones activas gana cada desplazamiento fijo (+2..+5)
            st_winners: dict[str, int] = {f"H_UTC+{k}": 0 for k in [2, 3, 4, 5]}
            active_st = 0
            for st_num in range(1, 11):
                s_st = sub_md[sub_md["st_num"] == st_num]
                st_m = [x for x in compute_metrics_block(s_st, vk) if x["hipotesis"].startswith("H_UTC+")]
                if st_m and st_m[0]["n_comun"] >= 30:
                    active_st += 1
                    best_h = min(st_m, key=lambda item: item["rmse_eval"])["hipotesis"]
                    st_winners[best_h] += 1
            for r in m_res:
                monthly_rows.append(
                    {
                        "referencia": "DINAC",
                        "mes": m_str,
                        "estaciones_evaluables": active_st,
                        "estaciones_gana_esta_hip": st_winners.get(r["hipotesis"], -1),
                        **r,
                    }
                )
        if m.year <= 2020:
            sub_me = cs_era5_near[cs_era5_near["dt_raw"].dt.to_period("M") == m]
            for vk in ["pres", "dpres", "temp", "dtemp"]:
                m_res_e = compute_metrics_block(sub_me, vk, bootstrap_B=300)
                st_winners_e: dict[str, int] = {f"H_UTC+{k}": 0 for k in [2, 3, 4, 5]}
                active_st_e = 0
                for st_num in range(1, 11):
                    s_st = sub_me[sub_me["st_num"] == st_num]
                    st_m = [x for x in compute_metrics_block(s_st, vk) if x["hipotesis"].startswith("H_UTC+")]
                    if st_m and st_m[0]["n_comun"] >= 30:
                        active_st_e += 1
                        best_h = min(st_m, key=lambda item: item["rmse_eval"])["hipotesis"]
                        st_winners_e[best_h] += 1
                for r in m_res_e:
                    monthly_rows.append(
                        {
                            "referencia": "ERA5",
                            "mes": m_str,
                            "estaciones_evaluables": active_st_e,
                            "estaciones_gana_esta_hip": st_winners_e.get(r["hipotesis"], -1),
                            **r,
                        }
                    )
    pd.DataFrame(monthly_rows).to_csv(TABLAS_DIR / "contraste_mensual_red.tsv", sep="\t", index=False)

    print("6. Evaluando ventanas previas/posteriores y ventanas críticas de divergencia...")
    focus_windows = [
        # Pre y post 14 días alrededor de cada cambio estacional y marzo-abril / octubre 2020
        ("2019_oct_pre14d", "2019-09-22 00:00", "2019-10-05 23:59", list(range(2, 11))),
        ("2019_oct_divergencia_69h", "2019-10-06 01:00", "2019-10-08 20:59", list(range(2, 11))),
        ("2019_oct_post14d", "2019-10-09 00:00", "2019-10-22 23:59", list(range(2, 11))),
        ("2020_mar08_bloque_compensatorio_2h", "2020-03-08 03:00", "2020-03-08 04:55", list(range(1, 11))),
        ("2020_mar_pre_23mar_14d", "2020-03-09 00:00", "2020-03-21 22:59", list(range(1, 11))),
        ("2020_mar_divergencia_37h", "2020-03-22 00:00", "2020-03-23 11:45", list(range(1, 11))),
        ("2020_mar_post_23mar_14d", "2020-03-23 14:00", "2020-04-06 23:59", list(range(1, 11))),
        ("2020_abr_completo", "2020-04-01 00:00", "2020-04-30 23:59", list(range(1, 11))),
        ("2020_oct_pre_02oct_10d", "2020-09-22 00:00", "2020-10-01 23:59", list(range(1, 11))),
        ("2020_oct03_est8_9_adelantadas", "2020-10-03 01:00", "2020-10-03 23:59", [8, 9]),
        ("2020_oct03_est1_7_10_aun_invierno", "2020-10-03 01:00", "2020-10-03 23:59", [1, 2, 3, 4, 5, 6, 7, 10]),
        ("2020_oct_post_05oct_14d", "2020-10-05 00:00", "2020-10-18 23:59", list(range(1, 11))),
        ("2021_mar14_bloque_compensatorio_2h", "2021-03-14 03:00", "2021-03-14 04:55", list(range(1, 11))),
        ("2021_mar_pre_27mar_12d", "2021-03-15 00:00", "2021-03-27 22:59", list(range(1, 11))),
        ("2021_mar_divergencia_44h", "2021-03-28 00:00", "2021-03-29 18:25", list(range(1, 11))),
        ("2021_abr_post_30mar_14d", "2021-03-30 00:00", "2021-04-12 23:59", list(range(1, 11))),
        ("2021_oct_pre_02oct_14d", "2021-09-19 00:00", "2021-10-02 23:59", list(range(1, 11))),
        ("2021_oct_divergencia_42h", "2021-10-03 01:00", "2021-10-04 18:15", list(range(1, 11))),
        ("2021_oct_post_05oct_14d", "2021-10-05 00:00", "2021-10-18 23:59", list(range(1, 11))),
    ]
    win_rows = []
    for wtag, t0, t1, st_subset in focus_windows:
        sub_wd = cs_dinac25[
            cs_dinac25["st_num"].isin(st_subset)
            & (cs_dinac25["dt_raw"] >= t0)
            & (cs_dinac25["dt_raw"] <= t1)
        ]
        for vk in ["pres", "dpres", "temp", "dtemp"]:
            for r in compute_metrics_block(sub_wd, vk):
                win_rows.append({"referencia": "DINAC", "ventana": wtag, "inicio_raw": t0, "fin_raw": t1, **r})
        if t0[:4] in {"2019", "2020"}:
            sub_we = cs_era5_near[
                cs_era5_near["st_num"].isin(st_subset)
                & (cs_era5_near["dt_raw"] >= t0)
                & (cs_era5_near["dt_raw"] <= t1)
            ]
            for vk in ["pres", "dpres", "temp", "dtemp"]:
                for r in compute_metrics_block(sub_we, vk):
                    win_rows.append({"referencia": "ERA5", "ventana": wtag, "inicio_raw": t0, "fin_raw": t1, **r})
    pd.DataFrame(win_rows).to_csv(TABLAS_DIR / "contraste_ventanas_cambio.tsv", sep="\t", index=False)

    print("7. Evaluando deriva subhoraria a resolución exacta de 5 min y sensibilidad...")
    drift_df = evaluate_subhourly_5min_drift(raw_dir, dinac_refs["DINAC_2019_2025"], era5_near)
    drift_df.to_csv(TABLAS_DIR / "deriva_subhoraria_5min.tsv", sep="\t", index=False)

    sens_df = evaluate_windowed_aggregation_sensitivity(
        raw_dir, dinac_refs["DINAC_2019_2025"], era5_near, comp_df, seasonal_df
    )
    sens_df.to_csv(TABLAS_DIR / "sensibilidad_agregacion_duplicados.tsv", sep="\t", index=False)

    print("8. Extrayendo series reales alineadas para visualización...")
    ex_df = extract_example_aligned_series(st_dfs, dinac_refs["DINAC_2019_2025"], era5_near)
    ex_df.to_csv(TABLAS_DIR / "series_ejemplos_alineadas.tsv", sep="\t", index=False)

    print("Evaluación completada con éxito.")


if __name__ == "__main__":
    main()
