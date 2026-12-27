#!/usr/bin/env python3
"""Bloques C, D y E: Coherencia espacial y contraste de proximidad 2026 (P2, P4),
estructura multifraccion PM1/PM2.5/PM10 (P3) y asociaciones con gases criterio,
meteorologia local, septiembre de 2024 y lluvia 2026 (P5, P6, P7).

No calibra entre redes ni imputa ausencias; separa regimenes homogeneos de CO en Oizom.
"""
from __future__ import annotations

import math
import os
from pathlib import Path
import numpy as np
import pandas as pd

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

# Primera hora del tramo de nueva escala en el UTC declarado; unidad aún abierta.
OIZOM_CO_STEP_UTC = {
    2: pd.Timestamp("2025-11-15 03:00:00", tz="UTC"),
    3: pd.Timestamp("2025-11-15 04:00:00", tz="UTC"),
    4: pd.Timestamp("2025-12-09 03:00:00", tz="UTC"),
    5: pd.Timestamp("2025-09-01 06:00:00", tz="UTC"),
    6: pd.Timestamp("2025-09-01 06:00:00", tz="UTC"),
    7: pd.Timestamp("2025-09-01 06:00:00", tz="UTC"),
}
DINAC_PARQUET = Path("/home/dbaez/pm25_ml_experiment/03_data_curated/dinac_meteostat_asu_hourly.parquet")


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2.0 * r * math.asin(math.sqrt(a))


def phase_anomaly(s: pd.Series) -> pd.Series:
    """Subtract median by (hour_utc, semester: cold Apr-Sep vs warm Oct-Mar)."""
    hr = s.index.hour
    sem = np.where(s.index.month.isin([4, 5, 6, 7, 8, 9]), 0, 1)
    df_tmp = pd.DataFrame({"val": s.values, "hr": hr, "sem": sem}, index=s.index)
    med = df_tmp.groupby(["hr", "sem"])["val"].transform("median")
    return df_tmp["val"] - med


def flag_zero_flatlines(s: pd.Series, min_len: int = 12) -> pd.Series:
    """Return boolean mask of hours belonging to consecutive zero runs >= min_len on full hourly grid."""
    if len(s) == 0:
        return pd.Series(dtype=bool)
    grid = pd.date_range(s.index.min(), s.index.max(), freq="h", tz="UTC")
    sg = s.reindex(grid)
    is_zero = (sg == 0.0).fillna(False).astype(bool).to_numpy()
    flag = np.zeros(len(is_zero), dtype=bool)
    i = 0
    n = len(is_zero)
    while i < n:
        if is_zero[i]:
            j = i
            while j < n and is_zero[j]:
                j += 1
            if j - i >= min_len:
                flag[i:j] = True
            i = j
        else:
            i += 1
    return pd.Series(flag, index=grid).reindex(s.index).fillna(False).astype(bool)


def safe_corr(x: pd.Series, y: pd.Series, method: str) -> float:
    if len(x) < 24 or x.nunique() < 2 or y.nunique() < 2:
        return np.nan
    return float(x.corr(y, method=method))


def main() -> None:
    h = pd.read_parquet(CACHE_DIR / "api_hourly.parquet")
    h["hour_utc"] = pd.to_datetime(h["hour_utc"], utc=True)

    # Wide PM2.5 table (hour_utc x station_id)
    pm25_w = h[h["variable"] == "pm25"].pivot(index="hour_utc", columns="station_id", values="val").sort_index()
    pm10_w = h[h["variable"] == "pm10"].pivot(index="hour_utc", columns="station_id", values="val").sort_index()

    # Precompute zero-flatline masks for stations with known 2026 zero-stuck episodes (Est 1, Est 2)
    zfl_pm25 = {st: flag_zero_flatlines(pm25_w[st].dropna(), min_len=12) for st in pm25_w.columns}

    # =========================================================================
    # BLOQUE C1: Coherencia espacial entre pares (P2)
    # =========================================================================
    spatial_rows = []
    windows = [
        ("2024_2025", pd.Timestamp("2024-01-01", tz="UTC"), pd.Timestamp("2026-01-01", tz="UTC")),
        ("2026", pd.Timestamp("2026-01-01", tz="UTC"), pd.Timestamp("2027-01-01", tz="UTC")),
    ]
    st_list = sorted(pm25_w.columns)
    for win_lbl, t0, t1 in windows:
        sub = pm25_w[(pm25_w.index >= t0) & (pm25_w.index < t1)]
        # Also compute clean sensitivity for 2026 (excluding Est 1 negatives/zero-flatlines and Est 2 zero-flatlines)
        sub_clean = sub.copy()
        if win_lbl == "2026":
            if 1 in sub_clean.columns:
                bad1 = (sub_clean[1] < 0) | zfl_pm25[1].reindex(sub_clean.index).fillna(False).astype(bool)
                sub_clean.loc[bad1, 1] = np.nan
            if 2 in sub_clean.columns:
                bad2 = zfl_pm25[2].reindex(sub_clean.index).fillna(False).astype(bool)
                sub_clean.loc[bad2, 2] = np.nan

        for mode_lbl, df_use in ([("todos", sub)] + ([("sin_fallas_cero_neg", sub_clean)] if win_lbl == "2026" else [])):
            # Precompute phase anomalies per station on active hours
            anoms = {st: phase_anomaly(df_use[st].dropna()) for st in st_list if df_use[st].notna().sum() >= 500}
            for i_idx, s1 in enumerate(st_list):
                for s2 in st_list[i_idx + 1 :]:
                    if s1 not in anoms or s2 not in anoms:
                        continue
                    pair = df_use[[s1, s2]].dropna()
                    if len(pair) < 500:
                        continue
                    a_pair = pd.concat([anoms[s1].rename("a1"), anoms[s2].rename("a2")], axis=1).dropna()
                    # Daily >= 18 h in both stations
                    d1 = pair[s1].groupby(pair.index.normalize()).agg(["count", "mean"])
                    d2 = pair[s2].groupby(pair.index.normalize()).agg(["count", "mean"])
                    d_both = pd.concat([d1[d1["count"] >= 18]["mean"].rename("m1"), d2[d2["count"] >= 18]["mean"].rename("m2")], axis=1).dropna()

                    p1, p2 = STATIONS[s1][2], STATIONS[s2][2]
                    cat = f"{p1} -- {p2}" if p1 == p2 else "Inter-polo"
                    dist = haversine_km(STATIONS[s1][3], STATIONS[s1][4], STATIONS[s2][3], STATIONS[s2][4])
                    spatial_rows.append(
                        {
                            "periodo": win_lbl,
                            "filtro": mode_lbl,
                            "est_a": s1,
                            "est_b": s2,
                            "nombre_a": STATIONS[s1][0],
                            "nombre_b": STATIONS[s2][0],
                            "tec_a": STATIONS[s1][1],
                            "tec_b": STATIONS[s2][1],
                            "categoria": cat,
                            "dist_km": round(dist, 2),
                            "n_horas": len(pair),
                            "spearman_nivel_h": round(safe_corr(pair[s1], pair[s2], "spearman"), 4),
                            "pearson_nivel_h": round(safe_corr(pair[s1], pair[s2], "pearson"), 4),
                            "spearman_anom_h": round(safe_corr(a_pair["a1"], a_pair["a2"], "spearman"), 4),
                            "pearson_anom_h": round(safe_corr(a_pair["a1"], a_pair["a2"], "pearson"), 4),
                            "n_dias": len(d_both),
                            "spearman_diario": round(safe_corr(d_both["m1"], d_both["m2"], "spearman"), 4) if len(d_both) >= 15 else np.nan,
                            "pearson_diario": round(safe_corr(d_both["m1"], d_both["m2"], "pearson"), 4) if len(d_both) >= 15 else np.nan,
                        }
                    )

    df_spatial = pd.DataFrame(spatial_rows)
    df_spatial.to_csv(TAB_DIR / "09_api_coherencia_espacial_pares.tsv", sep="\t", index=False)

    # =========================================================================
    # BLOQUE C2: Contraste de proximidad y tecnologias en 2026 (P4)
    # =========================================================================
    prox_pairs = [
        (1, 10, "Parque Guasú: Thermo Fisher vs. Kunak (co-ubicados)"),
        (1, 8, "Parque Guasú (ref.) vs. FIUNA (Kunak)"),
        (1, 9, "Parque Guasú (ref.) vs. Costanera Norte (Kunak)"),
        (1, 2, "Parque Guasú (ref.) vs. Costanera (Oizom)"),
        (1, 3, "Parque Guasú (ref.) vs. Villa Elisa (Oizom)"),
        (2, 9, "Costanera: Oizom vs. Kunak (próximos)"),
        (8, 10, "Kunak interno: FIUNA vs. Parque Guasú"),
        (9, 10, "Kunak interno: Costanera Norte vs. Parque Guasú"),
        (8, 9, "Kunak interno: FIUNA vs. Costanera Norte"),
    ]
    prox_rows = []
    for var_name, wdf in [("pm25", pm25_w), ("pm10", pm10_w)]:
        sub26 = wdf[(wdf.index >= pd.Timestamp("2026-01-01", tz="UTC")) & (wdf.index < pd.Timestamp("2027-01-01", tz="UTC"))]
        zfl_var = {st: flag_zero_flatlines(sub26[st].dropna(), min_len=12) for st in sub26.columns}
        for sa, sb, desc in prox_pairs:
            if sa not in sub26.columns or sb not in sub26.columns:
                continue
            raw_p = sub26[[sa, sb]].dropna()
            if len(raw_p) < 200:
                continue
            # Clean filter: exclude negative values and zero-flatlines >=12h in either station
            bad_a = (raw_p[sa] < 0) | zfl_var[sa].reindex(raw_p.index).fillna(False).astype(bool)
            bad_b = (raw_p[sb] < 0) | zfl_var[sb].reindex(raw_p.index).fillna(False).astype(bool)
            clean_p = raw_p[~(bad_a | bad_b)]

            dist = haversine_km(STATIONS[sa][3], STATIONS[sa][4], STATIONS[sb][3], STATIONS[sb][4])
            sub_windows = [("2026_completo", None, None)]
            if (sa, sb) == (1, 10) and var_name == "pm25":
                sub_windows = [
                    ("2026_completo", pd.Timestamp("2026-01-01", tz="UTC"), pd.Timestamp("2027-01-01", tz="UTC")),
                    ("antes_junio_2026", pd.Timestamp("2026-01-01", tz="UTC"), pd.Timestamp("2026-06-01", tz="UTC")),
                    ("desde_junio_2026", pd.Timestamp("2026-06-01", tz="UTC"), pd.Timestamp("2027-01-01", tz="UTC")),
                ]
            for sub_lbl, w0, w1 in sub_windows:
                if w0 is not None:
                    r_w = raw_p[(raw_p.index >= w0) & (raw_p.index < w1)]
                    c_w = clean_p[(clean_p.index >= w0) & (clean_p.index < w1)]
                else:
                    r_w, c_w = raw_p, clean_p
                modes = [("sin_neg_ni_ceros_persist", c_w)] if sub_lbl != "2026_completo" else [("todas_horas_comunes", r_w), ("sin_neg_ni_ceros_persist", c_w)]
                for mode_lbl, p_df in modes:
                    if len(p_df) < 100:
                        continue
                    va = p_df[sa]
                    vb = p_df[sb]
                    pos = p_df[(va > 0) & (vb > 0)]
                    ratio_med = float((pos[sb] / pos[sa]).median()) if len(pos) >= 50 else np.nan
                    diff_med = float((vb - va).median())
                    d_a = va.groupby(va.index.normalize()).agg(["count", "mean"])
                    d_b = vb.groupby(vb.index.normalize()).agg(["count", "mean"])
                    d_ab = pd.concat([d_a[d_a["count"] >= 18]["mean"].rename("a"), d_b[d_b["count"] >= 18]["mean"].rename("b")], axis=1).dropna()
                    pos_d = d_ab[(d_ab["a"] > 0) & (d_ab["b"] > 0)]
                    ratio_d_med = float((pos_d["b"] / pos_d["a"]).median()) if len(pos_d) >= 15 else np.nan
                    prox_rows.append(
                        {
                            "variable": var_name,
                            "par": f"Est.{sa} vs Est.{sb}",
                            "tramo": sub_lbl,
                            "descripcion": desc,
                            "dist_km": round(dist, 2),
                            "filtro": mode_lbl,
                            "inicio_utc": p_df.index.min().strftime("%Y-%m-%d %H:%M"),
                            "fin_utc": p_df.index.max().strftime("%Y-%m-%d %H:%M"),
                            "n_horas": len(p_df),
                            "p50_a": round(float(va.median()), 2),
                            "p50_b": round(float(vb.median()), 2),
                            "p90_a": round(float(va.quantile(0.90)), 2),
                            "p90_b": round(float(vb.quantile(0.90)), 2),
                            "cociente_med_b_sobre_a": round(ratio_med, 3) if not np.isnan(ratio_med) else np.nan,
                            "cociente_med_d_b_sobre_a": round(ratio_d_med, 3) if not np.isnan(ratio_d_med) else np.nan,
                            "dif_med_b_menos_a": round(diff_med, 2),
                            "spearman_h": round(safe_corr(va, vb, "spearman"), 4),
                            "pearson_h": round(safe_corr(va, vb, "pearson"), 4),
                            "n_dias": len(d_ab),
                            "spearman_d": round(safe_corr(d_ab["a"], d_ab["b"], "spearman"), 4) if len(d_ab) >= 15 else np.nan,
                            "pearson_d": round(safe_corr(d_ab["a"], d_ab["b"], "pearson"), 4) if len(d_ab) >= 15 else np.nan,
                        }
                    )

    df_prox = pd.DataFrame(prox_rows)
    df_prox.to_csv(TAB_DIR / "10_api_contraste_proximidad_2026.tsv", sep="\t", index=False)

    # =========================================================================
    # BLOQUE D: Estructura multifraccion PM1 / PM2.5 / PM10 (P3)
    # =========================================================================
    pm_h = h[h["variable"].isin(["pm1", "pm25", "pm10"])].pivot_table(
        index=["station_id", "hour_utc"], columns="variable", values="val"
    ).reset_index()
    pm_h["anio"] = pm_h["hour_utc"].dt.year

    mf_rows = []
    mf_reg_rows = []

    for st_id in sorted(STATIONS):
        gst = pm_h[pm_h["station_id"] == st_id].copy()
        if len(gst) == 0:
            continue
        has_pm1 = "pm1" in gst.columns and gst["pm1"].notna().any()
        has_pm10 = "pm10" in gst.columns and gst["pm10"].notna().any()
        if not has_pm10:
            continue

        # Years + Total 2024-2026
        periods = [(str(yr), gst[gst["anio"] == yr]) for yr in (2024, 2025, 2026)]
        periods.append(("2024-2026", gst[gst["anio"].isin([2024, 2025, 2026])]))

        for per_lbl, gp in periods:
            if has_pm1 and gp["pm1"].notna().sum() >= 100:
                sub = gp.dropna(subset=["pm1", "pm25", "pm10"])
                tipo_soporte = "triplete_pm1_pm25_pm10"
            else:
                sub = gp.dropna(subset=["pm25", "pm10"])
                tipo_soporte = "par_pm25_pm10"
            if len(sub) < 100:
                continue

            n_all = len(sub)
            pos_25_10 = sub[(sub["pm25"] > 0) & (sub["pm10"] > 0)]
            inv_25_10 = int((sub["pm25"] > sub["pm10"]).sum())
            eq_25_10_pos = int(((sub["pm25"] == sub["pm10"]) & (sub["pm25"] > 0)).sum())
            eq_25_10_zero = int(((sub["pm25"] == 0) & (sub["pm10"] == 0)).sum())
            r25_10 = pos_25_10["pm25"] / pos_25_10["pm10"]

            if tipo_soporte == "triplete_pm1_pm25_pm10":
                pos_1_25 = sub[(sub["pm1"] > 0) & (sub["pm25"] > 0)]
                inv_1_25 = int((sub["pm1"] > sub["pm25"]).sum())
                eq_1_25_pos = int(((sub["pm1"] == sub["pm25"]) & (sub["pm1"] > 0)).sum())
                r1_25 = pos_1_25["pm1"] / pos_1_25["pm25"]
                p50_pm1 = round(float(sub["pm1"].median()), 2)
                r1_25_p50 = round(float(r1_25.median()), 4) if len(r1_25) else np.nan
                r1_25_iqr = round(float(r1_25.quantile(0.75) - r1_25.quantile(0.25)), 4) if len(r1_25) else np.nan
                rho_1_25 = round(safe_corr(pos_1_25["pm1"], pos_1_25["pm25"], "spearman"), 4)
                inv_1_25_pct = round(100.0 * inv_1_25 / n_all, 3)
            else:
                p50_pm1 = np.nan
                r1_25_p50 = np.nan
                r1_25_iqr = np.nan
                rho_1_25 = np.nan
                inv_1_25 = 0
                inv_1_25_pct = np.nan
                eq_1_25_pos = 0

            mf_rows.append(
                {
                    "station_id": st_id,
                    "estacion": STATIONS[st_id][0],
                    "tecnologia": STATIONS[st_id][1],
                    "polo": STATIONS[st_id][2],
                    "periodo": per_lbl,
                    "soporte": tipo_soporte,
                    "n_horas": n_all,
                    "p50_pm1": p50_pm1,
                    "p50_pm25": round(float(sub["pm25"].median()), 2),
                    "p50_pm10": round(float(sub["pm10"].median()), 2),
                    "coc_pm1_pm25_p50": r1_25_p50,
                    "coc_pm1_pm25_iqr": r1_25_iqr,
                    "coc_pm25_pm10_p50": round(float(r25_10.median()), 4) if len(r25_10) else np.nan,
                    "coc_pm25_pm10_iqr": round(float(r25_10.quantile(0.75) - r25_10.quantile(0.25)), 4) if len(r25_10) else np.nan,
                    "inv_pm1_gt_pm25_n": inv_1_25,
                    "inv_pm1_gt_pm25_pct": inv_1_25_pct,
                    "inv_pm25_gt_pm10_n": inv_25_10,
                    "inv_pm25_gt_pm10_pct": round(100.0 * inv_25_10 / n_all, 3),
                    "eq_pm1_pm25_pos_n": eq_1_25_pos,
                    "eq_pm25_pm10_pos_n": eq_25_10_pos,
                    "eq_cero_n": eq_25_10_zero,
                    "spearman_pm1_pm25": rho_1_25,
                    "spearman_pm25_pm10": round(safe_corr(pos_25_10["pm25"], pos_25_10["pm10"], "spearman"), 4),
                }
            )

        # Regime contrast (Background <P50, Moderate P50-P90, Extreme >P90, and Sep 2024) on strictly positive hours
        sub_all = gst[gst["anio"].isin([2024, 2025, 2026])].dropna(subset=["pm25", "pm10"]).copy()
        sub_all = sub_all[(sub_all["pm25"] > 0) & (sub_all["pm10"] > 0)]
        if len(sub_all) >= 500:
            q50 = float(sub_all["pm25"].median())
            q90 = float(sub_all["pm25"].quantile(0.90))
            regimes = [
                ("Fondo (<P50)", sub_all[sub_all["pm25"] < q50]),
                ("Moderado (P50-P90)", sub_all[(sub_all["pm25"] >= q50) & (sub_all["pm25"] <= q90)]),
                ("Extremo (>P90)", sub_all[sub_all["pm25"] > q90]),
                ("Episodio sep. 2024", sub_all[(sub_all["hour_utc"] >= pd.Timestamp("2024-09-01", tz="UTC")) & (sub_all["hour_utc"] < pd.Timestamp("2024-10-01", tz="UTC"))]),
            ]
            for reg_lbl, gr in regimes:
                if len(gr) < 50:
                    continue
                r25_10 = gr["pm25"] / gr["pm10"]
                if has_pm1 and gr["pm1"].notna().sum() >= 50:
                    gr1 = gr[gr["pm1"] > 0]
                    r1_25 = gr1["pm1"] / gr1["pm25"]
                    c1 = round(float(r1_25.median()), 4) if len(r1_25) else np.nan
                    n_trip = int(len(gr1))
                    inv_1_25_pct = round(100.0 * float((gr1["pm1"] > gr1["pm25"]).mean()), 2) if len(gr1) else np.nan
                else:
                    c1 = np.nan
                    n_trip = 0
                    inv_1_25_pct = np.nan
                mf_reg_rows.append(
                    {
                        "station_id": st_id,
                        "estacion": STATIONS[st_id][0],
                        "tecnologia": STATIONS[st_id][1],
                        "polo": STATIONS[st_id][2],
                        "regimen": reg_lbl,
                        "umbral_p50_pm25": round(q50, 2),
                        "umbral_p90_pm25": round(q90, 2),
                        "n_horas": len(gr),
                        "n_triplete": n_trip,
                        "p50_pm25": round(float(gr["pm25"].median()), 2),
                        "p50_pm10": round(float(gr["pm10"].median()), 2),
                        "coc_pm1_pm25_p50": c1,
                        "inv_pm1_gt_pm25_pct": inv_1_25_pct,
                        "coc_pm25_pm10_p50": round(float(r25_10.median()), 4),
                        "coc_pm25_pm10_iqr": round(float(r25_10.quantile(0.75) - r25_10.quantile(0.25)), 4),
                    }
                )

    df_mf = pd.DataFrame(mf_rows)
    df_mf_reg = pd.DataFrame(mf_reg_rows)
    df_mf.to_csv(TAB_DIR / "11_api_multifraccion_resumen.tsv", sep="\t", index=False)
    df_mf_reg.to_csv(TAB_DIR / "12_api_multifraccion_fondo_vs_extremos.tsv", sep="\t", index=False)

    # =========================================================================
    # BLOQUE E: Gases criterio y meteorologia local (P5, P6, P7)
    # =========================================================================
    covars = ["co", "no", "no2", "o3", "so2", "temperature", "relative_humidity", "pressure", "wind_speed"]
    assoc_rows = []
    for st_id in sorted(STATIONS):
        gst = h[(h["station_id"] == st_id) & (h["hour_utc"] >= pd.Timestamp("2024-01-01", tz="UTC"))]
        if len(gst) == 0:
            continue
        pw = gst.pivot(index="hour_utc", columns="variable", values="val").sort_index()
        if "pm25" not in pw.columns:
            continue
        # Exclude Est 1 negative/zero-flatline and Est 2 zero-flatline hours from PM2.5 to avoid artifactual correlations
        pm_clean = pw["pm25"].copy()
        if st_id == 1:
            z1 = flag_zero_flatlines(pm_clean.dropna(), min_len=12).reindex(pm_clean.index).fillna(False).astype(bool)
            pm_clean[(pm_clean < 0) | z1] = np.nan
        elif st_id == 2:
            z2 = flag_zero_flatlines(pm_clean.dropna(), min_len=12).reindex(pm_clean.index).fillna(False).astype(bool)
            pm_clean[z2] = np.nan
        pw["pm25_clean"] = pm_clean

        # Season masks: dry/fire season Jul-Oct vs Rest of year Nov-Jun
        is_dry = pw.index.month.isin([7, 8, 9, 10])
        is_sep24 = (pw.index >= pd.Timestamp("2024-09-01", tz="UTC")) & (pw.index < pd.Timestamp("2024-10-01", tz="UTC"))

        for cv in covars:
            if cv not in pw.columns:
                continue
            # Special handling for Oizom CO 1000x unit step: evaluate pre-step (2024-2025) and post-step separately
            if cv == "co" and st_id in OIZOM_CO_STEP_UTC:
                t_step = OIZOM_CO_STEP_UTC[st_id]
                reg_defs = [
                    ("Est. seca (jul.-oct., pre-cambio CO)", is_dry & (pw.index < t_step)),
                    ("Resto del año (nov.-jun., pre-cambio CO)", (~is_dry) & (pw.index < t_step)),
                    ("Todo (pre-cambio CO)", pw.index < t_step),
                    ("Post-cambio CO (2025-2026)", pw.index >= t_step),
                    ("Septiembre 2024", is_sep24),
                ]
            else:
                reg_defs = [
                    ("Est. seca (jul.-oct.)", is_dry),
                    ("Resto del año (nov.-jun.)", ~is_dry),
                    ("Todo (2024-2026)", np.ones(len(pw), dtype=bool)),
                    ("Septiembre 2024", is_sep24),
                ]

            for rlbl, rmask in reg_defs:
                pair = pw.loc[rmask, ["pm25_clean", cv]].dropna()
                if len(pair) < 100:
                    continue
                # For gases, also guard against Est 2 zero-flatlines in 2026
                if st_id == 2 and cv in ("co", "no", "no2", "o3", "so2"):
                    zf_c = flag_zero_flatlines(pair[cv], min_len=12)
                    pair = pair[~zf_c]
                    if len(pair) < 100:
                        continue
                assoc_rows.append(
                    {
                        "station_id": st_id,
                        "estacion": STATIONS[st_id][0],
                        "tecnologia": STATIONS[st_id][1],
                        "polo": STATIONS[st_id][2],
                        "covariable": cv,
                        "regimen": rlbl,
                        "n_horas": len(pair),
                        "spearman_pm25": round(safe_corr(pair["pm25_clean"], pair[cv], "spearman"), 4),
                        "pearson_pm25": round(safe_corr(pair["pm25_clean"], pair[cv], "pearson"), 4),
                        "p50_covariable": round(float(pair[cv].median()), 3),
                        "p90_covariable": round(float(pair[cv].quantile(0.90)), 3),
                    }
                )

    df_assoc = pd.DataFrame(assoc_rows)
    df_assoc.to_csv(TAB_DIR / "13_api_asociaciones_gases_meteo.tsv", sep="\t", index=False)

    # =========================================================================
    # BLOQUE E2: Episodio extremo septiembre 2024 (P7) y lluvia acotada 2026
    # =========================================================================
    ep_rows = []
    # Part 1: Sep 2024 vs Rest of 2024 in Oizom 2-7
    for st_id in [2, 3, 4, 5, 6, 7]:
        gst = h[(h["station_id"] == st_id) & (h["hour_utc"] >= pd.Timestamp("2024-01-01", tz="UTC")) & (h["hour_utc"] < pd.Timestamp("2025-01-01", tz="UTC"))]
        pw = gst.pivot(index="hour_utc", columns="variable", values="val").sort_index()
        m_sep = (pw.index >= pd.Timestamp("2024-09-01", tz="UTC")) & (pw.index < pd.Timestamp("2024-10-01", tz="UTC"))
        for v in ["pm1", "pm25", "pm10", "co", "no", "no2", "o3", "so2", "temperature", "relative_humidity", "wind_speed"]:
            if v not in pw.columns:
                continue
            s_sep = pw.loc[m_sep, v].dropna()
            s_rest = pw.loc[~m_sep, v].dropna()
            if len(s_sep) < 50:
                continue
            ep_rows.append(
                {
                    "bloque": "sep_2024_vs_resto_2024",
                    "station_id": st_id,
                    "estacion": STATIONS[st_id][0],
                    "polo": STATIONS[st_id][2],
                    "variable": v,
                    "n_objetivo": len(s_sep),
                    "p50_objetivo": round(float(s_sep.median()), 3),
                    "p90_objetivo": round(float(s_sep.quantile(0.90)), 3),
                    "max_objetivo": round(float(s_sep.max()), 3),
                    "n_referencia": len(s_rest),
                    "p50_referencia": round(float(s_rest.median()), 3) if len(s_rest) else np.nan,
                    "p90_referencia": round(float(s_rest.quantile(0.90)), 3) if len(s_rest) else np.nan,
                    "razon_p50_obj_sobre_ref": round(float(s_sep.median() / s_rest.median()), 3) if (len(s_rest) and s_rest.median() > 0) else np.nan,
                }
            )

    # Part 2: Bounded 2026 precipitation diagnostic in Est 1 (rainfall) and Est 2 (rain)
    # Uses a continuous hourly UTC grid so t+1h and t+3h are exact temporal differences (no row-shifts across gaps).
    for st_id in [1, 2]:
        gst = h[(h["station_id"] == st_id) & (h["hour_utc"] >= pd.Timestamp("2025-12-01", tz="UTC"))]
        pw = gst.pivot(index="hour_utc", columns="variable", values="val").sort_index()
        if "rain" not in pw.columns or "pm25" not in pw.columns:
            continue
        # Clean PM2.5 (exclude zero-flatlines and negatives)
        pm_c = pw["pm25"].copy()
        zf = flag_zero_flatlines(pm_c.dropna(), min_len=12).reindex(pm_c.index).fillna(False).astype(bool)
        pm_c[(pm_c < 0) | zf] = np.nan

        grid = pd.date_range(pw.index.min(), pw.index.max(), freq="h", tz="UTC")
        df_g = pd.DataFrame(index=grid)
        df_g["rain"] = pw["rain"].reindex(grid)
        df_g["rain_m1h"] = df_g["rain"].shift(+1)
        df_g["pm25_c"] = pm_c.reindex(grid)
        df_g["pm25_m1h"] = df_g["pm25_c"].shift(+1)
        df_g["pm25_p1h"] = df_g["pm25_c"].shift(-1)
        df_g["pm25_p3h"] = df_g["pm25_c"].shift(-3)

        sub_r = df_g.dropna(subset=["rain", "pm25_c"])
        wet = sub_r[sub_r["rain"] > 0]
        dry = sub_r[sub_r["rain"] == 0]
        for lbl, col_pm in [
            ("lluvia_2026_simultanea", "pm25_c"),
            ("lluvia_2026_post_1h_utc_real", "pm25_p1h"),
            ("lluvia_2026_post_3h_utc_real", "pm25_p3h"),
        ]:
            w_v = wet[col_pm].dropna()
            d_v = dry[col_pm].dropna()
            ep_rows.append(
                {
                    "bloque": lbl,
                    "station_id": st_id,
                    "estacion": STATIONS[st_id][0],
                    "polo": STATIONS[st_id][2],
                    "variable": "pm25 (lluvia>0 vs lluvia=0)",
                    "n_objetivo": len(w_v),
                    "p50_objetivo": round(float(w_v.median()), 3) if len(w_v) else np.nan,
                    "p90_objetivo": round(float(w_v.quantile(0.90)), 3) if len(w_v) else np.nan,
                    "max_objetivo": round(float(w_v.max()), 3) if len(w_v) else np.nan,
                    "n_referencia": len(d_v),
                    "p50_referencia": round(float(d_v.median()), 3) if len(d_v) else np.nan,
                    "p90_referencia": round(float(d_v.quantile(0.90)), 3) if len(d_v) else np.nan,
                    "razon_p50_obj_sobre_ref": round(float(w_v.median() / d_v.median()), 3) if (len(w_v) and len(d_v) and d_v.median() > 0) else np.nan,
                }
            )

        # Strictly paired common cohort (t, t+1h, t+3h all valid on real UTC grid), global and pre/post June 2026
        if st_id == 1:
            paired = sub_r.dropna(subset=["pm25_c", "pm25_p1h", "pm25_p3h"])
            for reg_lbl, mask_r in [
                ("todo", pd.Series(True, index=paired.index)),
                ("antes_junio", paired.index < pd.Timestamp("2026-06-01", tz="UTC")),
                ("desde_junio", paired.index >= pd.Timestamp("2026-06-01", tz="UTC")),
            ]:
                pr_w = paired[mask_r & (paired["rain"] > 0)]
                pr_d = paired[mask_r & (paired["rain"] == 0)]
                for lag_lbl, col_pm in [("t0", "pm25_c"), ("post_1h", "pm25_p1h"), ("post_3h", "pm25_p3h")]:
                    wv, dv = pr_w[col_pm], pr_d[col_pm]
                    ep_rows.append(
                        {
                            "bloque": f"lluvia_cohorte_pareada_{reg_lbl}_{lag_lbl}",
                            "station_id": st_id,
                            "estacion": STATIONS[st_id][0],
                            "polo": STATIONS[st_id][2],
                            "variable": "pm25 (cohorte comun t,t+1h,t+3h UTC)",
                            "n_objetivo": len(wv),
                            "p50_objetivo": round(float(wv.median()), 3) if len(wv) else np.nan,
                            "p90_objetivo": round(float(wv.quantile(0.90)), 3) if len(wv) else np.nan,
                            "max_objetivo": round(float(wv.max()), 3) if len(wv) else np.nan,
                            "n_referencia": len(dv),
                            "p50_referencia": round(float(dv.median()), 3) if len(dv) else np.nan,
                            "p90_referencia": round(float(dv.quantile(0.90)), 3) if len(dv) else np.nan,
                            "razon_p50_obj_sobre_ref": round(float(wv.median() / dv.median()), 3) if (len(wv) and len(dv) and dv.median() > 0) else np.nan,
                        }
                    )
            # Rain onset hours (rain(t)>0 and rain(t-1h)==0) comparing t+3h vs t-1h on real UTC grid
            on_df = df_g.dropna(subset=["rain", "rain_m1h", "pm25_m1h", "pm25_c", "pm25_p1h", "pm25_p3h"])
            on_ev = on_df[(on_df["rain"] > 0) & (on_df["rain_m1h"] == 0)]
            for reg_lbl, mask_o in [
                ("todo", pd.Series(True, index=on_ev.index)),
                ("antes_junio", on_ev.index < pd.Timestamp("2026-06-01", tz="UTC")),
                ("desde_junio", on_ev.index >= pd.Timestamp("2026-06-01", tz="UTC")),
            ]:
                sub_o = on_ev[mask_o]
                ep_rows.append(
                    {
                        "bloque": f"inicio_lluvia_t3h_vs_tm1h_{reg_lbl}",
                        "station_id": st_id,
                        "estacion": STATIONS[st_id][0],
                        "polo": STATIONS[st_id][2],
                        "variable": "pm25 (t+3h vs t-1h en inicio de lluvia)",
                        "n_objetivo": len(sub_o),
                        "p50_objetivo": round(float(sub_o["pm25_p3h"].median()), 3) if len(sub_o) else np.nan,
                        "p90_objetivo": round(float(sub_o["pm25_p3h"].quantile(0.90)), 3) if len(sub_o) else np.nan,
                        "max_objetivo": round(float(sub_o["pm25_p3h"].max()), 3) if len(sub_o) else np.nan,
                        "n_referencia": len(sub_o),
                        "p50_referencia": round(float(sub_o["pm25_m1h"].median()), 3) if len(sub_o) else np.nan,
                        "p90_referencia": round(float(sub_o["pm25_m1h"].quantile(0.90)), 3) if len(sub_o) else np.nan,
                        "razon_p50_obj_sobre_ref": round(float(sub_o["pm25_p3h"].median() / sub_o["pm25_m1h"].median()), 3) if (len(sub_o) and sub_o["pm25_m1h"].median() > 0) else np.nan,
                    }
                )

    df_ep = pd.DataFrame(ep_rows)
    df_ep.to_csv(TAB_DIR / "14_api_episodio_septiembre_2024_y_lluvia_2026.tsv", sep="\t", index=False)

    # =========================================================================
    # TABLA 15: Diagnostico de relojes, reglas aplicadas, verificacion post-correccion y saltos de escala
    # =========================================================================
    diag_rows = []
    # Load DINAC/Meteostat hourly UTC reference temperature
    dinac_df = pd.read_parquet(DINAC_PARQUET)
    if "datetime_utc" in dinac_df.columns:
        dinac_df["ts"] = pd.to_datetime(dinac_df["datetime_utc"], utc=True)
        dinac_df = dinac_df.set_index("ts")
    else:
        dinac_df.index = pd.to_datetime(dinac_df.index, utc=True)
    t_dinac = pd.to_numeric(dinac_df[[c for c in dinac_df.columns if "temp" in c.lower()][0]], errors="coerce").dropna()
    t_dinac = t_dinac[~t_dinac.index.duplicated(keep="first")].sort_index()

    t_w = h[h["variable"] == "temperature"].pivot(index="hour_utc", columns="station_id", values="val").sort_index()

    def thermal_lag_check(s: pd.Series, ref: pd.Series) -> tuple[int, int, float, float]:
        best_lg, best_r, r0, n0 = 0, -2.0, np.nan, 0
        for lg in range(-4, 5):
            s_sh = pd.Series(s.values, index=s.index + pd.Timedelta(hours=lg))
            p = pd.concat([ref, s_sh], axis=1).dropna()
            if len(p) < 50:
                continue
            r = float(p.iloc[:, 0].corr(p.iloc[:, 1], method="spearman"))
            if lg == 0:
                r0, n0 = r, len(p)
            if r > best_r:
                best_r, best_lg = r, lg
        return n0, best_lg, r0, best_r

    # Comparación descriptiva. No interviene en la construcción de las marcas.
    tramos_verif = [
        (st, str(year), f"{year}-01-01", f"{year+1}-01-01", "UTC declarado", "DINAC")
        for st in t_w.columns for year in (2024, 2025, 2026)
    ]
    for st_id, per_lbl, t0, t1, regla, ref_name in tramos_verif:
        if st_id not in t_w.columns:
            continue
        s = t_w[st_id][(t_w.index >= t0) & (t_w.index < t1)].dropna()
        if len(s) < 50:
            continue
        if ref_name == "DINAC":
            ref = t_dinac[(t_dinac.index >= t0) & (t_dinac.index < t1)]
        elif ref_name == "Est1":
            ref = t_w[1][(t_w.index >= t0) & (t_w.index < t1)].dropna()
        else:
            ref = t_w[2][(t_w.index >= t0) & (t_w.index < t1)].dropna()
        n0, blg, r0, br = thermal_lag_check(s, ref)
        pk_hr = int(s.groupby(s.index.hour).mean().idxmax())
        diag_rows.append(
            {
                "tipo_diagnostico": "contraste_termico_descriptivo_utc_declarado",
                "station_id": st_id,
                "estacion": STATIONS[st_id][0],
                "tecnologia": STATIONS[st_id][1],
                "periodo": per_lbl,
                "n_horas": n0,
                "valor_principal": f"lag_opt={blg:+d}h (rho0={r0:.4f}, rho_opt={br:.4f}, pico_T={pk_hr:02d} UTC)",
                "detalle": f"Ref={ref_name} | Regla: {regla}",
            }
        )

    # 2. Solar temperature peak hour UTC by station and year (post-correction)
    t_h = h[h["variable"] == "temperature"].copy()
    t_h["anio"] = t_h["hour_utc"].dt.year
    t_h["hr"] = t_h["hour_utc"].dt.hour
    for (st_id, yr), g in t_h[t_h["anio"].isin([2024, 2025, 2026])].groupby(["station_id", "anio"]):
        if len(g) < 300:
            continue
        prof = g.groupby("hr")["val"].mean()
        diag_rows.append(
            {
                "tipo_diagnostico": "hora_maximo_medio_temperatura_utc_declarado",
                "station_id": st_id,
                "estacion": STATIONS[st_id][0],
                "tecnologia": STATIONS[st_id][1],
                "periodo": str(yr),
                "n_horas": len(g),
                "valor_principal": f"{int(prof.idxmax()):02d}:00 UTC",
                "detalle": f"T_min_media={prof.min():.2f} C ({int(prof.idxmin()):02d} UTC); T_max_media={prof.max():.2f} C ({int(prof.idxmax()):02d} UTC)",
            }
        )

    # 3. Est. 1 (Parque Guasu Thermo Fisher) June 2026 baseline step diagnostic
    pm1_26 = pm25_w[1][pm25_w.index >= "2026-01-01"].dropna()
    z1_26 = flag_zero_flatlines(pm1_26, min_len=12)
    pm1_cl = pm1_26[(pm1_26 >= 0) & (~z1_26)]
    pre_jun = pm1_cl[pm1_cl.index < "2026-06-01"]
    post_jun = pm1_cl[pm1_cl.index >= "2026-06-01"]
    diag_rows.append(
        {
            "tipo_diagnostico": "escalon_linea_base_est1_jun2026",
            "station_id": 1,
            "estacion": STATIONS[1][0],
            "tecnologia": STATIONS[1][1],
            "periodo": "feb-may vs jun-nov 2026",
            "n_horas": len(pm1_cl),
            "valor_principal": f"P50 feb-may={pre_jun.median():.2f} -> jun-nov={post_jun.median():.2f} ug/m3",
            "detalle": f"n_pre={len(pre_jun)}, n_post={len(post_jun)}; descenso abrupto de linea base en junio 2026 sin paralelo en Kunak ni Oizom",
        }
    )

    # 4. Oizom CO ~1000x unit step dates
    co_all = h[h["variable"] == "co"]
    for st_id, t_step in OIZOM_CO_STEP_UTC.items():
        g = co_all[co_all["station_id"] == st_id]
        pre = g[g["hour_utc"] < t_step]["val"]
        post = g[g["hour_utc"] >= t_step]["val"]
        diag_rows.append(
            {
                "tipo_diagnostico": "salto_escala_co_oizom",
                "station_id": st_id,
                "estacion": STATIONS[st_id][0],
                "tecnologia": "Oizom",
                "periodo": str(t_step),
                "n_horas": len(g),
                "valor_principal": f"P50 pre={pre.median():.3f} -> post={post.median():.1f}",
                "detalle": f"Cambio ~1000x en escala de CO (n_pre={len(pre)}, n_post={len(post)})",
            }
        )
    pd.DataFrame(diag_rows).to_csv(TAB_DIR / "15_api_diagnostico_relojes_y_cambios_escala.tsv", sep="\t", index=False)

    print("=== BLOQUES C, D Y E COMPLETADOS ===")
    print("\n--- C1: Coherencia espacial resumen por categoria (mediana Spearman anomalia / nivel) ---")
    print(df_spatial.groupby(["periodo", "filtro", "categoria"])[["n_horas", "spearman_nivel_h", "spearman_anom_h", "spearman_diario"]].median().round(4).to_string())
    print("\n--- C2: Contraste de proximidad 2026 (sin_neg_ni_ceros_persist) ---")
    print(df_prox[df_prox["filtro"] == "sin_neg_ni_ceros_persist"][["variable", "par", "tramo", "n_horas", "p50_a", "p50_b", "cociente_med_b_sobre_a", "spearman_h", "pearson_h", "n_dias", "spearman_d", "pearson_d"]].to_string(index=False))
    print("\n--- D1: Multifraccion 2024-2026 ---")
    print(df_mf[df_mf["periodo"] == "2024-2026"][["station_id", "tecnologia", "polo", "n_horas", "coc_pm1_pm25_p50", "coc_pm25_pm10_p50", "inv_pm1_gt_pm25_pct", "inv_pm25_gt_pm10_pct", "spearman_pm25_pm10"]].to_string(index=False))
    print("\n--- D2: Multifraccion Fondo vs Extremo vs Sep 2024 ---")
    print(df_mf_reg[df_mf_reg["regimen"].isin(["Fondo (<P50)", "Extremo (>P90)", "Episodio sep. 2024"])][["station_id", "tecnologia", "regimen", "n_horas", "p50_pm25", "coc_pm1_pm25_p50", "coc_pm25_pm10_p50"]].to_string(index=False))
    print("\n--- E1: Mediana Spearman PM2.5 vs gases y meteo por tecnologia y regimen ---")
    e_sub = df_assoc[df_assoc["regimen"].isin(["Est. seca (jul.-oct.)", "Est. seca (jul.-oct., pre-cambio CO)", "Resto del año (nov.-jun.)", "Resto del año (nov.-jun., pre-cambio CO)", "Septiembre 2024"])].copy()
    e_sub["reg_s"] = e_sub["regimen"].str.replace(", pre-cambio CO", "", regex=False)
    print(e_sub.groupby(["tecnologia", "reg_s", "covariable"])["spearman_pm25"].median().unstack("covariable").round(3).to_string())
    print("\n--- E2: Septiembre 2024 PM2.5 y lluvia 2026 ---")
    print(df_ep[(df_ep["variable"] == "pm25") | (df_ep["bloque"].str.startswith("lluvia"))][["bloque", "station_id", "estacion", "n_objetivo", "p50_objetivo", "p90_objetivo", "n_referencia", "p50_referencia", "razon_p50_obj_sobre_ref"]].to_string(index=False))


if __name__ == "__main__":
    main()
