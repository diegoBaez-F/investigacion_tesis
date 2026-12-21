"""Caracterizacion estadistica y espaciotemporal de las series horarias FIUNA (§4.3.6).

Ejecuta los cuatro diagnosticos esenciales aprobados en `CONSOLIDACION_METODOLOGICA_4_3_6.md`
EXCLUSIVAMENTE sobre el bloque `desarrollo_completo` de la Alternativa 2A:
  [2019-04-01 00:00:00Z, 2020-05-01 00:00:00Z)

GARANTIA ESTRICTA DE RESERVA:
  - Aplica predicados de filtrado PyArrow en lectura (`inicio_utc >= 2019-04-01` y
    `fin_utc <= 2020-05-01`) y verifica inmediatamente que ninguna fila fuera de ese
    rango ingrese en memoria. Jamas accede a concentraciones de `prueba_principal`
    (>= 2020-05-01) ni de `2021`.
  - No imputa huecos ni aplica nuevas exclusiones automaticas.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pyarrow as pa

START_DEV = pd.Timestamp("2019-04-01T00:00:00Z")
END_DEV = pd.Timestamp("2020-05-01T00:00:00Z")
COMMON_2020_START = pd.Timestamp("2020-01-01T00:00:00Z")

FOLD_CUTS = {
    "fold_1_train": pd.Timestamp("2019-10-29T00:00:00Z"),
    "fold_2_train": pd.Timestamp("2020-01-01T00:00:00Z"),
    "fold_3_train": pd.Timestamp("2020-03-01T00:00:00Z"),
    "desarrollo_completo": END_DEV,
}

HORIZONS = [1, 3, 6, 12, 24]
SPEARMAN_LAGS = [1, 3, 6, 12, 24, 48, 72, 168]
FIXED_SENSOR_CUTS = [15.0, 25.0, 35.0]
EARTH_RADIUS_KM = 6371.0

READ_COLUMNS = [
    "estacion",
    "inicio_utc",
    "fin_utc",
    "estado_intervalo",
    "n_posiciones_intervalo_v1",
    "pm25_n",
    "pm25_cubre_6",
    "pm25_media_c6",
    "pm25_mascara_5min",
    "dos_anclas_n",
    "compensacion_horaria_n",
    "copias_vinculadas_n",
]


def sha256_file(path: Path) -> str:
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def emp_quantile(vals: np.ndarray, q: float) -> float:
    """Inversa generalizada de la CDF empirica: estadistico de orden ceil(n*q)."""
    x = np.sort(vals[~np.isnan(vals)])
    n = len(x)
    if n == 0:
        return float("nan")
    idx = max(0, min(n - 1, math.ceil(n * q) - 1))
    return float(x[idx])


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2.0) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2.0) ** 2
    return 2.0 * EARTH_RADIUS_KM * math.asin(min(1.0, math.sqrt(a)))


def pearson_pair(x: np.ndarray, y: np.ndarray) -> float:
    if len(x) < 2:
        return float("nan")
    dx = x - x.mean()
    dy = y - y.mean()
    den = math.sqrt(float(np.dot(dx, dx)) * float(np.dot(dy, dy)))
    if den <= 0.0:
        return float("nan")
    r = float(np.dot(dx, dy)) / den
    return max(-1.0, min(1.0, r))


def spearman_pair(x: np.ndarray, y: np.ndarray) -> float:
    if len(x) < 2:
        return float("nan")
    rx = pd.Series(x).rank(method="average").to_numpy(dtype=float)
    ry = pd.Series(y).rank(method="average").to_numpy(dtype=float)
    return pearson_pair(rx, ry)


def semester_of_month(months: pd.Series) -> pd.Series:
    return np.where(months.isin([4, 5, 6, 7, 8, 9]), "frio_abr_sep", "calido_oct_mar")


def load_dev_data(horario_dir: Path) -> tuple[dict[str, pd.DataFrame], dict[str, str], dict[str, dict]]:
    """Lee exclusivamente [2019-04-01 00:00Z, 2020-05-01 00:00Z) usando filtros PyArrow."""
    expected_times = pd.date_range(START_DEV, END_DEV, freq="h", inclusive="left")
    data: dict[str, pd.DataFrame] = {}
    hashes: dict[str, str] = {}
    provenance: dict[str, dict] = {}

    filters = [
        ("inicio_utc", ">=", START_DEV),
        ("fin_utc", "<=", END_DEV),
    ]
    for i in range(1, 12):
        st = f"Estacion{i}"
        pq_path = horario_dir / f"{st}.parquet"
        hashes[str(pq_path)] = sha256_file(pq_path)
        df = pd.read_parquet(pq_path, columns=READ_COLUMNS, filters=filters)
        df = df.sort_values("inicio_utc").reset_index(drop=True)

        # Verificacion dura de no-acceso a prueba (>= 2020-05-01) ni a 2021
        assert len(df) == len(expected_times), f"Longitud inesperada en {st}: {len(df)}"
        assert (df["inicio_utc"] >= START_DEV).all(), f"Fuga anterior en {st}"
        assert (df["fin_utc"] <= END_DEV).all(), f"FUGA POSTERIOR A DESARROLLO EN {st}"
        assert (df["inicio_utc"] == expected_times).all(), f"Reticula no alineada en {st}"

        c6 = df["pm25_cubre_6"].to_numpy(dtype=bool)
        # Donde pm25_cubre_6 es False, aseguramos NaN en la serie de trabajo
        vals = np.where(c6, df["pm25_media_c6"].to_numpy(dtype=float), np.nan)
        df["c_val"] = vals
        df["hora_utc"] = df["inicio_utc"].dt.hour
        df["mes_num"] = df["inicio_utc"].dt.month
        df["anio_mes"] = df["inicio_utc"].dt.strftime("%Y-%m")
        df["semestre"] = semester_of_month(df["mes_num"])

        provenance[st] = {
            "horas_calendario_desarrollo": int(len(df)),
            "horas_en_intervalo_v1": int((df["n_posiciones_intervalo_v1"] > 0).sum()),
            "horas_pm25_cubre_6": int(c6.sum()),
            "horas_hueco_en_intervalo": int(((df["n_posiciones_intervalo_v1"] > 0) & (~c6)).sum()),
            "observaciones_5min_pm25_en_c6": int(df.loc[c6, "pm25_n"].sum()),
            "horas_c6_parciales_6_a_11": int((c6 & (df["pm25_n"] < 12)).sum()),
            "horas_c6_completas_12": int((c6 & (df["pm25_n"] == 12)).sum()),
            "dos_anclas_n_en_c6": int(df.loc[c6, "dos_anclas_n"].sum()),
            "compensacion_horaria_n_en_c6": int(df.loc[c6, "compensacion_horaria_n"].sum()),
            "copias_vinculadas_n_en_c6": int(df.loc[c6, "copias_vinculadas_n"].sum()),
        }
        data[st] = df

    total_c6 = sum(v["horas_pm25_cubre_6"] for v in provenance.values())
    assert total_c6 == 96423, f"Total c6 en desarrollo_completo difiere de 96423: {total_c6}"
    return data, hashes, provenance


def diag1_temporal_structure(data: dict[str, pd.DataFrame]) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, dict]:
    """Diagnostico 1: perfiles diurno-semestrales, ACF por pares (<=168h) y PACF OLS (<=48h)."""
    diurnal_rows = []
    acf_rows = []
    pacf_rows = []
    r2_phase_summary = {}

    for i in range(1, 12):
        st = f"Estacion{i}"
        df = data[st]
        valid = df[df["pm25_cubre_6"]].copy()

        # Mediana y media por hora_utc x semestre en desarrollo_completo
        med_map = valid.groupby(["semestre", "hora_utc"])["c_val"].median()
        mean_map = valid.groupby(["semestre", "hora_utc"])["c_val"].mean()

        # Anomalia centrada por mediana hora_utc x semestre
        key_series = list(zip(df["semestre"], df["hora_utc"]))
        phase_med = np.array([med_map.get(k, np.nan) for k in key_series], dtype=float)
        phase_mean = np.array([mean_map.get(k, np.nan) for k in key_series], dtype=float)
        df["anom"] = df["c_val"] - phase_med

        # Varianza explicada por media hora_utc x semestre y solo hora_utc
        v_tot = float(np.var(valid["c_val"].to_numpy(), ddof=0))
        resid_mean = valid["c_val"].to_numpy() - np.array(
            [mean_map.get((s, h), np.nan) for s, h in zip(valid["semestre"], valid["hora_utc"])]
        )
        h_only_map = valid.groupby("hora_utc")["c_val"].mean()
        resid_h = valid["c_val"].to_numpy() - np.array([h_only_map.get(h, np.nan) for h in valid["hora_utc"]])
        # Control de doble abril: media ponderando cada mes calendario por igual
        month_hour_means = valid.groupby(["mes_num", "hora_utc"])["c_val"].mean().unstack("hora_utc")
        eq_month_range = float(month_hour_means.mean(axis=0).max() - month_hour_means.mean(axis=0).min())
        raw_hour_range = float(h_only_map.max() - h_only_map.min())

        r2_phase_summary[st] = {
            "r2_hora_utc_pct": round(100.0 * (1.0 - float(np.var(resid_h, ddof=0)) / v_tot), 3) if v_tot > 0 else 0.0,
            "r2_hora_x_semestre_pct": round(100.0 * (1.0 - float(np.var(resid_mean, ddof=0)) / v_tot), 3) if v_tot > 0 else 0.0,
            "amplitud_media_horaria_bruta": round(raw_hour_range, 4),
            "amplitud_media_horaria_equipeso_mensual": round(eq_month_range, 4),
        }

        # Perfiles diurnos por semestre + ventana comun ene-abr 2020
        for scope_name, sub_df in [
            ("frio_abr_sep", valid[valid["semestre"] == "frio_abr_sep"]),
            ("calido_oct_mar", valid[valid["semestre"] == "calido_oct_mar"]),
            ("comun_ene_abr_2020", valid[valid["inicio_utc"] >= COMMON_2020_START]),
        ]:
            if len(sub_df) == 0:
                continue
            for h_utc, g in sub_df.groupby("hora_utc"):
                arr = g["c_val"].to_numpy(dtype=float)
                diurnal_rows.append(
                    {
                        "estacion": st,
                        "estrato": scope_name,
                        "hora_utc": int(h_utc),
                        "hora_fija_utc_menos_4": int((h_utc - 4) % 24),
                        "n_horas_c6": int(len(arr)),
                        "media": float(arr.mean()),
                        "p25": emp_quantile(arr, 0.25),
                        "p50": emp_quantile(arr, 0.50),
                        "p75": emp_quantile(arr, 0.75),
                        "p95": emp_quantile(arr, 0.95),
                    }
                )

        # Tambien calculamos anomalia estrictamente con fold_1_train (para verificar higiene O5 en Estacion2..11)
        f1_valid = valid[valid["fin_utc"] <= FOLD_CUTS["fold_1_train"]]
        if len(f1_valid) > 0:
            f1_med = f1_valid.groupby(["semestre", "hora_utc"])["c_val"].median()
            anom_f1_only = df.loc[df["fin_utc"] <= FOLD_CUTS["fold_1_train"], "c_val"].to_numpy() - np.array(
                [
                    f1_med.get(k, np.nan)
                    for k in zip(
                        df.loc[df["fin_utc"] <= FOLD_CUTS["fold_1_train"], "semestre"],
                        df.loc[df["fin_utc"] <= FOLD_CUTS["fold_1_train"], "hora_utc"],
                    )
                ]
            )
            c6_f1 = df.loc[df["fin_utc"] <= FOLD_CUTS["fold_1_train"], "pm25_cubre_6"].to_numpy(dtype=bool)
        else:
            anom_f1_only = np.array([], dtype=float)
            c6_f1 = np.array([], dtype=bool)

        c_arr = df["c_val"].to_numpy(dtype=float)
        a_arr = df["anom"].to_numpy(dtype=float)
        c6_arr = df["pm25_cubre_6"].to_numpy(dtype=bool)
        n_tot = len(df)

        # ACF por pares observados l = 1..168
        for lag in range(1, 169):
            m = c6_arr[: n_tot - lag] & c6_arr[lag:]
            n_pairs = int(m.sum())
            r_lvl = pearson_pair(c_arr[: n_tot - lag][m], c_arr[lag:][m]) if n_pairs >= 2 else float("nan")
            r_anm = pearson_pair(a_arr[: n_tot - lag][m], a_arr[lag:][m]) if n_pairs >= 2 else float("nan")
            sp_lvl = spearman_pair(c_arr[: n_tot - lag][m], c_arr[lag:][m]) if (lag in SPEARMAN_LAGS and n_pairs >= 2) else float("nan")
            sp_anm = spearman_pair(a_arr[: n_tot - lag][m], a_arr[lag:][m]) if (lag in SPEARMAN_LAGS and n_pairs >= 2) else float("nan")

            # Estabilidad en fold_1_train (higiene O5)
            if len(c6_f1) > lag:
                mf1 = c6_f1[: len(c6_f1) - lag] & c6_f1[lag:]
                r_anm_f1 = pearson_pair(anom_f1_only[: len(c6_f1) - lag][mf1], anom_f1_only[lag:][mf1]) if int(mf1.sum()) >= 2 else float("nan")
            else:
                r_anm_f1 = float("nan")

            acf_rows.append(
                {
                    "estacion": st,
                    "lag_horas": lag,
                    "n_pares": n_pairs,
                    "acf_nivel": r_lvl,
                    "acf_anomalia": r_anm,
                    "acf_anomalia_fold1_train": r_anm_f1,
                    "spearman_nivel": sp_lvl,
                    "spearman_anomalia": sp_anm,
                }
            )

        # PACF por OLS sobre vectores contiguos completos k = 1..48
        # Construimos matriz de validez contigua de forma exacta
        for k in range(1, 49):
            # Indice t desde k hasta n_tot-1 requiere c6_arr[t-j] True para j=0..k
            ok = np.ones(n_tot - k, dtype=bool)
            for j in range(k + 1):
                ok &= c6_arr[k - j : n_tot - j]
            n_cont = int(ok.sum())
            t_idx = np.where(ok)[0] + k
            row_p = {"estacion": st, "orden_k": k, "n_ventanas_contiguas": n_cont}
            for label_s, arr_s in [("nivel", c_arr), ("anomalia", a_arr)]:
                if n_cont <= k + 2:
                    row_p[f"pacf_ols_{label_s}"] = float("nan")
                    continue
                y = arr_s[t_idx]
                X_lags = np.column_stack([arr_s[t_idx - j] for j in range(1, k + 1)])
                X = np.column_stack([np.ones(n_cont, dtype=float), X_lags])
                beta, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
                row_p[f"pacf_ols_{label_s}"] = float(beta[-1])
            pacf_rows.append(row_p)

    return pd.DataFrame(diurnal_rows), pd.DataFrame(acf_rows), pd.DataFrame(pacf_rows), r2_phase_summary


def diag2_multihorizon_increments(data: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """Diagnostico 2: incrementos Delta_h c_t sobre soporte comun `comun_5h` (96.080 origenes) + contraste Seasonal Naive."""
    rows = []
    pooled_deltas = {h: {"nucleo_10": [], "Estacion1": [], "red_11": []} for h in HORIZONS}
    pooled_hom = {h: {"nucleo_10": [], "Estacion1": [], "red_11": []} for h in HORIZONS}

    total_comun_5h = 0
    for i in range(1, 12):
        st = f"Estacion{i}"
        df = data[st]
        c_arr = df["c_val"].to_numpy(dtype=float)
        c6 = df["pm25_cubre_6"].to_numpy(dtype=bool)
        fin_utc = df["fin_utc"]
        n_tot = len(df)

        # Mascara exacta comun_5h en desarrollo_completo (identica a MANIFIESTO_PARTICIONES_2A.json)
        common_mask = c6.copy()
        for h in HORIZONS:
            sv = np.zeros(n_tot, dtype=bool)
            sv[: n_tot - h] = c6[h:]
            te = np.zeros(n_tot, dtype=bool)
            te[: n_tot - h] = (fin_utc.iloc[h:] <= END_DEV).to_numpy()
            common_mask &= sv & te

        idx = np.where(common_mask)[0]
        total_comun_5h += len(idx)

        for h in HORIZONS:
            delta = c_arr[idx + h] - c_arr[idx]
            # Verificacion algebraica c_{t+h} >= 0 => delta >= -c_t
            assert (delta >= -c_arr[idx] - 1e-12).all()

            # Referencia estacional homologa: c_{t+h} - c_{t+h-24} (requiere idx+h-24 >= 0 y valido)
            hom_idx_ok = (idx + h - 24) >= 0
            idx_h = idx[hom_idx_ok]
            hom_valid = c6[idx_h + h - 24]
            idx_hv = idx_h[hom_valid]
            delta_hom = c_arr[idx_hv + h] - c_arr[idx_hv + h - 24]

            pooled_deltas[h]["red_11"].append(delta)
            pooled_hom[h]["red_11"].append(delta_hom)
            if st == "Estacion1":
                pooled_deltas[h]["Estacion1"].append(delta)
                pooled_hom[h]["Estacion1"].append(delta_hom)
            else:
                pooled_deltas[h]["nucleo_10"].append(delta)
                pooled_hom[h]["nucleo_10"].append(delta_hom)

            ab = np.abs(delta)
            ab_hom = np.abs(delta_hom)
            rows.append(
                {
                    "entidad": st,
                    "horizonte_h": h,
                    "n_comun_5h": int(len(delta)),
                    "sesgo_delta": float(delta.mean()),
                    "mae_persistencia": float(ab.mean()),
                    "rmse_persistencia": float(np.sqrt(np.mean(delta ** 2))),
                    "p05_delta": emp_quantile(delta, 0.05),
                    "p25_delta": emp_quantile(delta, 0.25),
                    "p50_delta": emp_quantile(delta, 0.50),
                    "p75_delta": emp_quantile(delta, 0.75),
                    "p95_delta": emp_quantile(delta, 0.95),
                    "p99_delta": emp_quantile(delta, 0.99),
                    "p50_abs_delta": emp_quantile(ab, 0.50),
                    "p90_abs_delta": emp_quantile(ab, 0.90),
                    "p95_abs_delta": emp_quantile(ab, 0.95),
                    "p99_abs_delta": emp_quantile(ab, 0.99),
                    "n_homologo_24h": int(len(delta_hom)),
                    "mae_seasonal_naive_24h": float(ab_hom.mean()) if len(ab_hom) else float("nan"),
                    "rmse_seasonal_naive_24h": float(np.sqrt(np.mean(delta_hom ** 2))) if len(ab_hom) else float("nan"),
                }
            )

    assert total_comun_5h == 96080, f"comun_5h total difiere de 96080: {total_comun_5h}"

    for group_name in ["nucleo_10", "red_11"]:
        for h in HORIZONS:
            delta = np.concatenate(pooled_deltas[h][group_name])
            delta_hom = np.concatenate(pooled_hom[h][group_name])
            ab = np.abs(delta)
            ab_hom = np.abs(delta_hom)
            rows.append(
                {
                    "entidad": group_name,
                    "horizonte_h": h,
                    "n_comun_5h": int(len(delta)),
                    "sesgo_delta": float(delta.mean()),
                    "mae_persistencia": float(ab.mean()),
                    "rmse_persistencia": float(np.sqrt(np.mean(delta ** 2))),
                    "p05_delta": emp_quantile(delta, 0.05),
                    "p25_delta": emp_quantile(delta, 0.25),
                    "p50_delta": emp_quantile(delta, 0.50),
                    "p75_delta": emp_quantile(delta, 0.75),
                    "p95_delta": emp_quantile(delta, 0.95),
                    "p99_delta": emp_quantile(delta, 0.99),
                    "p50_abs_delta": emp_quantile(ab, 0.50),
                    "p90_abs_delta": emp_quantile(ab, 0.90),
                    "p95_abs_delta": emp_quantile(ab, 0.95),
                    "p99_abs_delta": emp_quantile(ab, 0.99),
                    "n_homologo_24h": int(len(delta_hom)),
                    "mae_seasonal_naive_24h": float(ab_hom.mean()),
                    "rmse_seasonal_naive_24h": float(np.sqrt(np.mean(delta_hom ** 2))),
                }
            )

    return pd.DataFrame(rows)


def extract_runs(c6: np.ndarray, c_val: np.ndarray, threshold: float, tau_sep: int) -> tuple[list[int], list[int]]:
    """Extrae duraciones (en horas de extension del evento) de rachas verificadas y censuradas.

    Estado por hora t in 0..N-1:
      -1 : hueco o fuera de intervalo (c6 == False)
       0 : observada <= threshold
       1 : observada > threshold

    Primero extrae rachas contiguas maximales de 1s.
    Si tau_sep > 0, fusiona dos rachas contiguas de 1s si y solo si TODAS las horas entre ellas
    tienen estado 0 (ningun -1!) y la brecha de ceros observados cumple 1 <= brecha < tau_sep.
    Una racha (o racha fusionada) [a, b] es VERIFICADA si y solo si:
      a - 1 >= 0 y estado[a - 1] == 0, Y b + 1 < N y estado[b + 1] == 0.
    De lo contrario es CENSURADA (por borde o por hueco adyacente).
    """
    n = len(c6)
    state = np.where(~c6, -1, np.where(c_val > threshold, 1, 0))

    raw_runs: list[tuple[int, int]] = []
    t = 0
    while t < n:
        if state[t] == 1:
            b = t
            while b + 1 < n and state[b + 1] == 1:
                b += 1
            raw_runs.append((t, b))
            t = b + 1
        else:
            t += 1

    if tau_sep > 0 and len(raw_runs) > 1:
        merged: list[tuple[int, int]] = [raw_runs[0]]
        for a, b in raw_runs[1:]:
            pa, pb = merged[-1]
            gap_len = a - pb - 1
            if 1 <= gap_len < tau_sep and np.all(state[pb + 1 : a] == 0):
                merged[-1] = (pa, b)
            else:
                merged.append((a, b))
        runs = merged
    else:
        runs = raw_runs

    verified_durs: list[int] = []
    censored_durs: list[int] = []
    for a, b in runs:
        dur = b - a + 1
        left_ok = (a - 1 >= 0) and (state[a - 1] == 0)
        right_ok = (b + 1 < n) and (state[b + 1] == 0)
        if left_ok and right_ok:
            verified_durs.append(dur)
        else:
            censored_durs.append(dur)
    return verified_durs, censored_durs


def diag3_exceedance_runs(data: dict[str, pd.DataFrame]) -> tuple[pd.DataFrame, dict]:
    """Diagnostico 3: umbrales especificos P90/P95 (mas estabilidad por pliegue) y referencias numericas 15/25/35."""
    rows = []
    fold_thresholds: dict[str, dict] = {}

    for i in range(1, 12):
        st = f"Estacion{i}"
        df = data[st]
        c6 = df["pm25_cubre_6"].to_numpy(dtype=bool)
        c_val = df["c_val"].to_numpy(dtype=float)
        valid_vals = c_val[c6]

        q90 = emp_quantile(valid_vals, 0.90)
        q95 = emp_quantile(valid_vals, 0.95)

        # Estabilidad de P90/P95 en cortes de entrenamiento de pliegues + ventana comun ene-abr 2020
        ft_entry = {}
        for fname, fcut in FOLD_CUTS.items():
            sub_v = df.loc[df["pm25_cubre_6"] & (df["fin_utc"] <= fcut), "c_val"].to_numpy(dtype=float)
            ft_entry[f"{fname}_p90"] = round(emp_quantile(sub_v, 0.90), 4) if len(sub_v) else None
            ft_entry[f"{fname}_p95"] = round(emp_quantile(sub_v, 0.95), 4) if len(sub_v) else None
        sub_2020 = df.loc[df["pm25_cubre_6"] & (df["inicio_utc"] >= COMMON_2020_START), "c_val"].to_numpy(dtype=float)
        ft_entry["comun_ene_abr_2020_p90"] = round(emp_quantile(sub_2020, 0.90), 4)
        ft_entry["comun_ene_abr_2020_p95"] = round(emp_quantile(sub_2020, 0.95), 4)
        fold_thresholds[st] = ft_entry

        thr_specs = [
            ("P90_estacion", q90, "relativo_primario"),
            ("P95_estacion", q95, "relativo_primario"),
            ("corte_15_sensor", 15.0, "numerico_secundario_sin_interpretacion_sanitaria"),
            ("corte_25_sensor", 25.0, "numerico_secundario_sin_interpretacion_sanitaria"),
            ("corte_35_sensor", 35.0, "numerico_secundario_sin_interpretacion_sanitaria"),
        ]

        for tname, u_val, tkind in thr_specs:
            n_exc = int(np.sum(valid_vals > u_val))
            tasa_pct = 100.0 * n_exc / len(valid_vals) if len(valid_vals) else float("nan")
            for tau in (0, 6):
                ver_d, cen_d = extract_runs(c6, c_val, u_val, tau_sep=tau)
                arr_v = np.array(ver_d, dtype=float)
                rows.append(
                    {
                        "estacion": st,
                        "tipo_umbral": tkind,
                        "nombre_umbral": tname,
                        "valor_umbral_ug_m3": float(u_val),
                        "tau_sep_horas": tau,
                        "horas_c6_evaluadas": int(len(valid_vals)),
                        "horas_excedencia": n_exc,
                        "tasa_marginal_pct": float(tasa_pct),
                        "rachas_verificadas_n": int(len(ver_d)),
                        "rachas_censuradas_n": int(len(cen_d)),
                        "dur_verificada_media_h": float(arr_v.mean()) if len(arr_v) else float("nan"),
                        "dur_verificada_p50_h": emp_quantile(arr_v, 0.50) if len(arr_v) else float("nan"),
                        "dur_verificada_p75_h": emp_quantile(arr_v, 0.75) if len(arr_v) else float("nan"),
                        "dur_verificada_p90_h": emp_quantile(arr_v, 0.90) if len(arr_v) else float("nan"),
                        "dur_verificada_max_h": float(arr_v.max()) if len(arr_v) else float("nan"),
                        "dur_censurada_max_h": float(max(cen_d)) if len(cen_d) else float("nan"),
                    }
                )

    return pd.DataFrame(rows), fold_thresholds


def pair_category(class_a: str, class_b: str) -> str:
    s = {class_a, class_b}
    if "Fondo rural" in s:
        return "con_Cerrito_rural"
    if "Fondo urbano" in s:
        return "con_NuGuasu_fondo_urbano"
    return "urbano_trafico"


def diag4_spatial_dependence(data: dict[str, pd.DataFrame], stations_tsv: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Diagnostico 4: matriz de 55 pares (niveles y anomalias, desarrollo y ventana comun 2020) + CCF."""
    meta = pd.read_csv(stations_tsv, sep="\t")
    meta["estacion"] = meta["id"].apply(lambda x: f"Estacion{x}")
    meta_idx = meta.set_index("estacion")

    pair_rows = []
    ccf_rows = []

    for i in range(1, 12):
        for j in range(i + 1, 12):
            si, sj = f"Estacion{i}", f"Estacion{j}"
            dfi, dfj = data[si], data[sj]
            dist_km = haversine_km(
                float(meta_idx.loc[si, "latitud"]),
                float(meta_idx.loc[si, "longitud"]),
                float(meta_idx.loc[sj, "latitud"]),
                float(meta_idx.loc[sj, "longitud"]),
            )
            cat = pair_category(str(meta_idx.loc[si, "clase"]), str(meta_idx.loc[sj, "clase"]))

            c6_both = dfi["pm25_cubre_6"].to_numpy(dtype=bool) & dfj["pm25_cubre_6"].to_numpy(dtype=bool)
            ci, cj = dfi["c_val"].to_numpy(dtype=float), dfj["c_val"].to_numpy(dtype=float)
            ai, aj = dfi["anom"].to_numpy(dtype=float), dfj["anom"].to_numpy(dtype=float)

            # Ventana comun ene-abr 2020 (donde las 11 estaciones estan operativas)
            m_2020 = c6_both & (dfi["inicio_utc"] >= COMMON_2020_START).to_numpy()
            # Sensibilidad excluyendo tramo >= 2020-04-19 (compresion D10 en Estacion4)
            m_pre_e4 = c6_both & (dfi["inicio_utc"] < pd.Timestamp("2020-04-19T00:00:00Z")).to_numpy()

            pair_rows.append(
                {
                    "estacion_a": si,
                    "estacion_b": sj,
                    "categoria_par": cat,
                    "distancia_km": round(dist_km, 3),
                    "n_horas_comunes_dev": int(c6_both.sum()),
                    "pearson_nivel_dev": pearson_pair(ci[c6_both], cj[c6_both]),
                    "spearman_nivel_dev": spearman_pair(ci[c6_both], cj[c6_both]),
                    "pearson_anomalia_dev": pearson_pair(ai[c6_both], aj[c6_both]),
                    "spearman_anomalia_dev": spearman_pair(ai[c6_both], aj[c6_both]),
                    "n_horas_comunes_ene_abr_2020": int(m_2020.sum()),
                    "pearson_anomalia_ene_abr_2020": pearson_pair(ai[m_2020], aj[m_2020]),
                    "spearman_anomalia_ene_abr_2020": spearman_pair(ai[m_2020], aj[m_2020]),
                    "spearman_anomalia_pre_2020_04_19": spearman_pair(ai[m_pre_e4], aj[m_pre_e4]),
                }
            )

            # CCF sobre anomalias: Corr(a_s(t + lag), a_r(t))
            # Para pares con Cerrito (sj == Estacion11), lag > 0 significa que Cerrito (sj) en t
            # se correlaciona con la estacion urbana (si) en t + lag (Cerrito antecede por `lag` horas).
            max_lag = 12 if sj == "Estacion11" else 6
            c6i = dfi["pm25_cubre_6"].to_numpy(dtype=bool)
            c6j = dfj["pm25_cubre_6"].to_numpy(dtype=bool)
            n_tot = len(dfi)
            for lag in range(-max_lag, max_lag + 1):
                if lag >= 0:
                    m = c6i[lag:] & c6j[: n_tot - lag]
                    xi = ai[lag:][m]
                    yj = aj[: n_tot - lag][m]
                else:
                    k = -lag
                    m = c6i[: n_tot - k] & c6j[k:]
                    xi = ai[: n_tot - k][m]
                    yj = aj[k:][m]
                ccf_rows.append(
                    {
                        "estacion_a": si,
                        "estacion_b": sj,
                        "categoria_par": cat,
                        "distancia_km": round(dist_km, 3),
                        "lag_horas_a_respecto_b": lag,
                        "n_pares": int(m.sum()),
                        "ccf_pearson_anomalia": pearson_pair(xi, yj),
                        "ccf_spearman_anomalia": spearman_pair(xi, yj) if lag in (-12, -6, -3, -1, 0, 1, 3, 6, 12) else float("nan"),
                    }
                )

    return pd.DataFrame(pair_rows), pd.DataFrame(ccf_rows)


def make_figures(
    out_fig: Path,
    df_diurnal: pd.DataFrame,
    df_acf: pd.DataFrame,
    df_pacf: pd.DataFrame,
    df_inc: pd.DataFrame,
    df_runs: pd.DataFrame,
    df_pairs: pd.DataFrame,
    df_ccf: pd.DataFrame,
    data: dict[str, pd.DataFrame],
) -> None:
    plt.rcParams.update(
        {
            "font.size": 9.5,
            "axes.titlesize": 10.5,
            "axes.labelsize": 9.5,
            "legend.fontsize": 8.2,
            "figure.dpi": 160,
        }
    )

    # --- FIGURA 1: Estructura temporal, ciclos y memoria ---
    fig, axes = plt.subplots(1, 3, figsize=(15.5, 4.6))
    urban_core = [f"Estacion{k}" for k in (2, 3, 4, 5, 6, 7, 8, 10)]

    ax = axes[0]
    for sem, ls, lbl_s in [("frio_abr_sep", "-", "Abr–Sep (frío)"), ("calido_oct_mar", "--", "Oct–Mar (cálido)")]:
        sub_u = df_diurnal[(df_diurnal["estrato"] == sem) & (df_diurnal["estacion"].isin(urban_core))]
        med_u = sub_u.groupby("hora_utc")["p50"].median()
        ax.plot(med_u.index, med_u.values, linestyle=ls, color="#1f5a8a", lw=2.0, label=f"Tráfico urbano med. · {lbl_s}")

        sub_9 = df_diurnal[(df_diurnal["estrato"] == sem) & (df_diurnal["estacion"] == "Estacion9")].set_index("hora_utc")["p50"]
        ax.plot(sub_9.index, sub_9.values, linestyle=ls, color="#2b8cbe", lw=1.4, alpha=0.85, label=f"Ñu Guasu (E9) · {lbl_s}")

        sub_11 = df_diurnal[(df_diurnal["estrato"] == sem) & (df_diurnal["estacion"] == "Estacion11")].set_index("hora_utc")["p50"]
        ax.plot(sub_11.index, sub_11.values, linestyle=ls, color="#b35806", lw=1.6, label=f"Cerrito rural (E11) · {lbl_s}")

    ax.set_title("(a) Ciclo diurno horario (mediana P50)")
    ax.set_xlabel("Hora UTC (UTC−4 fijo = UTC − 4 h)")
    ax.set_ylabel("PM$_{2,5}$ ($\\mu$g m$^{-3}$)")
    ax.set_xticks(range(0, 24, 3))
    ax.grid(True, alpha=0.28)
    ax.legend(loc="upper right", frameon=True, ncol=1, fontsize=7.3)

    ax = axes[1]
    acf_core = df_acf[df_acf["estacion"] != "Estacion1"]
    g_lvl = acf_core.groupby("lag_horas")["acf_nivel"]
    g_anm = acf_core.groupby("lag_horas")["acf_anomalia"]
    lags = g_lvl.median().index.to_numpy()
    ax.plot(lags, g_lvl.median().values, color="#333333", lw=1.7, label="Niveles $c_t$ (mediana 10 est.)")
    ax.fill_between(lags, g_lvl.quantile(0.25).values, g_lvl.quantile(0.75).values, color="#888888", alpha=0.18)
    ax.plot(lags, g_anm.median().values, color="#c51b7d", lw=1.9, label="Anomalías $a_t$ (hora×semestre)")
    ax.fill_between(lags, g_anm.quantile(0.25).values, g_anm.quantile(0.75).values, color="#c51b7d", alpha=0.20)
    for mult in range(24, 169, 24):
        ax.axvline(mult, color="#666666", ls=":", lw=0.8, alpha=0.55)
    ax.axhline(0.0, color="black", lw=0.8)
    ax.set_title("(b) ACF por pares observados ($\\ell \\leq 168$ h)")
    ax.set_xlabel("Desfase físico $\\ell$ (horas)")
    ax.set_ylabel("Autocorrelación muestral")
    ax.set_xlim(1, 168)
    ax.grid(True, alpha=0.28)
    ax.legend(loc="upper right", frameon=True)

    ax = axes[2]
    pacf_core = df_pacf[df_pacf["estacion"] != "Estacion1"]
    gp_anm = pacf_core.groupby("orden_k")["pacf_ols_anomalia"]
    gp_lvl = pacf_core.groupby("orden_k")["pacf_ols_nivel"]
    ks = gp_anm.median().index.to_numpy()
    ax.plot(ks, gp_lvl.median().values, color="#555555", lw=1.3, ls="--", label="Niveles $c_t$ (mediana 10 est.)")
    ax.plot(ks, gp_anm.median().values, color="#006d2c", lw=1.9, marker="o", ms=3.0, label="Anomalías $a_t$ (mediana, IQR)")
    ax.fill_between(ks, gp_anm.quantile(0.25).values, gp_anm.quantile(0.75).values, color="#006d2c", alpha=0.22)
    for mult in (24, 48):
        ax.axvline(mult, color="#666666", ls=":", lw=0.9, alpha=0.6)
    ax.axhline(0.0, color="black", lw=0.8)
    ax.set_title("(c) PACF por OLS contiguo ($k \\leq 48$ h)")
    ax.set_xlabel("Orden autorregresivo $k$ (horas)")
    ax.set_ylabel("$\\widehat{\\phi}_{kk}$ (OLS contiguo)")
    ax.set_xlim(1, 48)
    ax.grid(True, alpha=0.28)
    ax.legend(loc="upper right", frameon=True)

    fig.suptitle("FIUNA · Diagnóstico 1: estructura temporal, ciclo diurno y memoria (desarrollo_completo 2A)", y=1.02, fontsize=11)
    fig.tight_layout()
    fig.savefig(out_fig / "01_estructura_temporal_ciclos_memoria.png", bbox_inches="tight")
    plt.close(fig)

    # --- FIGURA 2: Incrementos multihorizonte ---
    fig, axes = plt.subplots(1, 2, figsize=(12.2, 4.5))
    sub_net = df_inc[df_inc["entidad"] == "red_11"].sort_values("horizonte_h")
    hs = sub_net["horizonte_h"].to_numpy()

    ax = axes[0]
    ax.plot(hs, sub_net["mae_persistencia"], marker="o", lw=2.0, color="#1b7837", label="MAE persistencia ($|\\Delta_h c_t|$)")
    ax.plot(hs, sub_net["mae_seasonal_naive_24h"], marker="s", lw=1.8, ls="--", color="#2166ac", label="MAE homólogo 24 h (Seasonal Naive)")
    ax.plot(hs, sub_net["rmse_persistencia"], marker="^", lw=1.8, color="#d95f02", label="RMSE persistencia")
    ax.plot(hs, sub_net["rmse_seasonal_naive_24h"], marker="v", lw=1.5, ls="--", color="#b2182b", label="RMSE homólogo 24 h")
    ax.plot(hs, sub_net["p95_abs_delta"], marker="d", lw=1.5, ls=":", color="#762a83", label="P95 $|\\Delta_h c_t|$")
    ax.set_title("(a) Escala de error base por horizonte (`comun_5h`, $N=96.080$)")
    ax.set_xlabel("Horizonte $h$ (horas)")
    ax.set_ylabel("$\\mu$g m$^{-3}$")
    ax.set_xticks(HORIZONS)
    ax.grid(True, alpha=0.28)
    ax.legend(loc="upper left", frameon=True)

    ax = axes[1]
    ax.fill_between(hs, sub_net["p05_delta"], sub_net["p95_delta"], color="#4393c3", alpha=0.25, label="Banda P5–P95 de $\\Delta_h c_t$")
    ax.fill_between(hs, sub_net["p25_delta"], sub_net["p75_delta"], color="#2166ac", alpha=0.45, label="Banda IQR (P25–P75)")
    ax.plot(hs, sub_net["p50_delta"], marker="o", color="#053061", lw=1.8, label="Mediana P50")
    ax.plot(hs, sub_net["p99_delta"], marker="^", ls="--", color="#b2182b", lw=1.4, label="Ascensos extremos P99")
    ax.axhline(0.0, color="black", lw=0.8)
    ax.set_title("(b) Distribución firmada de $\\Delta_h c_t = c_{t+h} - c_t$")
    ax.set_xlabel("Horizonte $h$ (horas)")
    ax.set_ylabel("$\\Delta_h c_t$ ($\\mu$g m$^{-3}$)")
    ax.set_xticks(HORIZONS)
    ax.grid(True, alpha=0.28)
    ax.legend(loc="upper left", frameon=True)

    fig.suptitle("FIUNA · Diagnóstico 2: incrementos multihorizonte y contraste con fase homóloga (desarrollo_completo 2A)", y=1.02, fontsize=11)
    fig.tight_layout()
    fig.savefig(out_fig / "02_incrementos_multihorizonte.png", bbox_inches="tight")
    plt.close(fig)

    # --- FIGURA 3: Persistencia y duracion de excedencias ---
    fig, axes = plt.subplots(1, 2, figsize=(12.6, 4.6))
    ax = axes[0]
    sts = [f"Estacion{k}" for k in range(1, 12)]
    p90_vals = [
        df_runs[(df_runs["estacion"] == s) & (df_runs["nombre_umbral"] == "P90_estacion") & (df_runs["tau_sep_horas"] == 0)][
            "valor_umbral_ug_m3"
        ].iloc[0]
        for s in sts
    ]
    p95_vals = [
        df_runs[(df_runs["estacion"] == s) & (df_runs["nombre_umbral"] == "P95_estacion") & (df_runs["tau_sep_horas"] == 0)][
            "valor_umbral_ug_m3"
        ].iloc[0]
        for s in sts
    ]
    x_pos = np.arange(len(sts))
    ax.bar(x_pos - 0.18, p90_vals, width=0.35, color="#4393c3", label="P90 específico estación")
    ax.bar(x_pos + 0.18, p95_vals, width=0.35, color="#053061", label="P95 específico estación")
    for cut, col in [(15.0, "#e66101"), (25.0, "#b2182b"), (35.0, "#542788")]:
        ax.axhline(cut, ls="--", lw=1.1, color=col, label=f"Ref. numérica sensor {int(cut)} $\\mu$g m$^{{-3}}$")
    ax.set_xticks(x_pos)
    ax.set_xticklabels([f"E{k}" for k in range(1, 12)])
    ax.set_title("(a) Heterogeneidad de P90/P95 frente a cortes fijos")
    ax.set_xlabel("Estación (E1 solo ene–abr 2020)")
    ax.set_ylabel("Umbral $\\mu$g m$^{-3}$ (escala OPC-N2)")
    ax.grid(True, axis="y", alpha=0.28)
    ax.legend(loc="upper right", frameon=True, fontsize=7.6)

    ax = axes[1]
    # Curvas de supervivencia empirica P(D >= d) sobre todas las rachas verificadas de la red
    for (tname, tau, col, ls, lbl) in [
        ("P90_estacion", 0, "#2166ac", "-", "P90 verificadas ($\\tau_{\\mathrm{sep}}=0$ h)"),
        ("P90_estacion", 6, "#2166ac", "--", "P90 verificadas ($\\tau_{\\mathrm{sep}}=6$ h)"),
        ("P95_estacion", 0, "#b2182b", "-", "P95 verificadas ($\\tau_{\\mathrm{sep}}=0$ h)"),
        ("P95_estacion", 6, "#b2182b", "--", "P95 verificadas ($\\tau_{\\mathrm{sep}}=6$ h)"),
    ]:
        all_ver = []
        for k in range(1, 12):
            st = f"Estacion{k}"
            df = data[st]
            c6 = df["pm25_cubre_6"].to_numpy(dtype=bool)
            c_val = df["c_val"].to_numpy(dtype=float)
            u_val = emp_quantile(c_val[c6], 0.90 if "P90" in tname else 0.95)
            vd, _ = extract_runs(c6, c_val, u_val, tau_sep=tau)
            all_ver.extend(vd)
        arr = np.sort(np.array(all_ver, dtype=float))
        ds = np.unique(arr)
        surv = np.array([(arr >= d).mean() for d in ds])
        ax.step(ds, surv, where="post", color=col, ls=ls, lw=1.8, label=f"{lbl} ($n={len(arr)}$)")
    ax.set_yscale("log")
    ax.set_xlim(1, 60)
    ax.set_title("(b) Supervivencia empírica $P(D \\geq d)$ de rachas verificadas")
    ax.set_xlabel("Duración de la racha $d$ (horas)")
    ax.set_ylabel("Fracción de rachas con $D \\geq d$ (escala log)")
    ax.grid(True, which="both", alpha=0.28)
    ax.legend(loc="upper right", frameon=True, fontsize=7.8)

    fig.suptitle("FIUNA · Diagnóstico 3: umbrales por estación y persistencia de rachas de excedencia (desarrollo_completo 2A)", y=1.02, fontsize=11)
    fig.tight_layout()
    fig.savefig(out_fig / "03_persistencia_rachas_excedencia.png", bbox_inches="tight")
    plt.close(fig)

    # --- FIGURA 4: Dependencia espacial entre estaciones ---
    fig, axes = plt.subplots(1, 2, figsize=(12.6, 4.6))
    ax = axes[0]
    cat_styles = {
        "urbano_trafico": ("#1f78b4", "o", "Tráfico – Tráfico (36 pares)"),
        "con_NuGuasu_fondo_urbano": ("#33a02c", "s", "Con Ñu Guasu fondo urbano (9 pares)"),
        "con_Cerrito_rural": ("#d95f02", "^", "Con Cerrito rural (10 pares)"),
    }
    for cat, (col, mk, lbl) in cat_styles.items():
        sub = df_pairs[df_pairs["categoria_par"] == cat]
        ax.scatter(
            sub["distancia_km"],
            sub["spearman_anomalia_dev"],
            color=col,
            marker=mk,
            s=46,
            alpha=0.88,
            label=f"{lbl} · anomalías",
        )
        ax.scatter(
            sub["distancia_km"],
            sub["spearman_nivel_dev"],
            facecolors="none",
            edgecolors=col,
            marker=mk,
            s=36,
            alpha=0.55,
        )
    ax.set_title("(a) Correlación simultánea ($\\ell=0$) vs. distancia (sólido: anom., hueco: nivel)")
    ax.set_xlabel("Distancia geodésica Haversine (km)")
    ax.set_ylabel("Correlación de Spearman ($\\ell = 0$)")
    ax.set_ylim(0.25, 1.0)
    ax.grid(True, alpha=0.28)
    ax.legend(loc="lower left", frameon=True, fontsize=7.8)

    ax = axes[1]
    # CCF mediana e IQR para pares urbanos (sin E1, -6..6) y pares con Cerrito (sin E1, -12..12)
    ccf_urb = df_ccf[(df_ccf["categoria_par"] == "urbano_trafico") & (df_ccf["estacion_a"] != "Estacion1")]
    gu = ccf_urb.groupby("lag_horas_a_respecto_b")["ccf_pearson_anomalia"]
    lu = gu.median().index.to_numpy()
    ax.plot(lu, gu.median().values, color="#1f78b4", marker="o", ms=3.5, lw=1.9, label="Pares urbanos tráfico (mediana, IQR)")
    ax.fill_between(lu, gu.quantile(0.25).values, gu.quantile(0.75).values, color="#1f78b4", alpha=0.20)

    ccf_cer = df_ccf[(df_ccf["estacion_b"] == "Estacion11") & (df_ccf["estacion_a"] != "Estacion1")]
    gc = ccf_cer.groupby("lag_horas_a_respecto_b")["ccf_pearson_anomalia"]
    lc = gc.median().index.to_numpy()
    ax.plot(lc, gc.median().values, color="#d95f02", marker="^", ms=3.5, lw=1.9, label="Urbana($t+\\ell$) vs. Cerrito($t$) (mediana, IQR)")
    ax.fill_between(lc, gc.quantile(0.25).values, gc.quantile(0.75).values, color="#d95f02", alpha=0.20)

    ax.axvline(0, color="black", lw=0.9, ls="--")
    ax.set_title("(b) CCF horaria sobre anomalías ($\\ell > 0$: 2.ª estación antecede)")
    ax.set_xlabel("Desfase $\\ell$ (horas)")
    ax.set_ylabel("CCF de Pearson (anomalías)")
    ax.set_xlim(-12, 12)
    ax.grid(True, alpha=0.28)
    ax.legend(loc="upper right", frameon=True, fontsize=8.0)

    fig.suptitle("FIUNA · Diagnóstico 4: coherencia espacial horaria y correlaciones cruzadas (desarrollo_completo 2A)", y=1.02, fontsize=11)
    fig.tight_layout()
    fig.savefig(out_fig / "04_dependencia_espacial_red.png", bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description="Caracterizacion horaria FIUNA sobre desarrollo_completo 2A (§4.3.6).")
    parser.add_argument(
        "--horario-dir",
        type=Path,
        default=Path("/home/dbaez/pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_horario_exploratorio_v1/horario"),
    )
    parser.add_argument(
        "--estaciones-tsv",
        type=Path,
        default=Path("/tmp/tesis_fiuna_final_main/METODOLOGIA/FIUNA_4_2_1/estaciones_fiuna.tsv"),
    )
    parser.add_argument(
        "--particiones-json",
        type=Path,
        default=Path("/tmp/tesis_fiuna_final_main/METODOLOGIA/PARTICIONES_TEMPORALES_FIUNA_2A/MANIFIESTO_PARTICIONES_2A.json"),
    )
    parser.add_argument("--out-dir", type=Path, required=True)
    args = parser.parse_args()

    out_tab = args.out_dir / "tablas"
    out_fig = args.out_dir / "figuras"
    out_tab.mkdir(parents=True, exist_ok=True)
    out_fig.mkdir(parents=True, exist_ok=True)

    data, hashes, provenance = load_dev_data(args.horario_dir)
    hashes[str(args.estaciones_tsv)] = sha256_file(args.estaciones_tsv)
    hashes[str(args.particiones_json)] = sha256_file(args.particiones_json)

    df_diurnal, df_acf, df_pacf, r2_phase = diag1_temporal_structure(data)
    df_inc = diag2_multihorizon_increments(data)
    df_runs, fold_thresholds = diag3_exceedance_runs(data)
    df_pairs, df_ccf = diag4_spatial_dependence(data, args.estaciones_tsv)

    df_diurnal.to_csv(out_tab / "ciclo_diurno_semestral.tsv", sep="\t", index=False, float_format="%.17g")
    df_acf.to_csv(out_tab / "acf_niveles_y_anomalias.tsv", sep="\t", index=False, float_format="%.17g")
    df_pacf.to_csv(out_tab / "pacf_ols_48h.tsv", sep="\t", index=False, float_format="%.17g")
    df_inc.to_csv(out_tab / "incrementos_multihorizonte.tsv", sep="\t", index=False, float_format="%.17g")
    df_runs.to_csv(out_tab / "umbrales_y_rachas_excedencia.tsv", sep="\t", index=False, float_format="%.17g")
    df_pairs.to_csv(out_tab / "correlacion_espacial_pares.tsv", sep="\t", index=False, float_format="%.17g")
    df_ccf.to_csv(out_tab / "ccf_anomalias_pares.tsv", sep="\t", index=False, float_format="%.17g")

    make_figures(out_fig, df_diurnal, df_acf, df_pacf, df_inc, df_runs, df_pairs, df_ccf, data)

    manifest = {
        "expediente": "CARACTERIZACION_HORARIA_DESARROLLO_2A",
        "seccion_metodologia": "4.3.6",
        "fecha_ejecucion": "2026-12-21",
        "poblacion_evaluada": {
            "particion": "desarrollo_completo (Alternativa 2A)",
            "inicio_utc": "2019-04-01T00:00:00Z",
            "fin_utc_exclusivo": "2020-05-01T00:00:00Z",
            "horas_pm25_cubre_6_total": 96423,
            "origenes_comun_5h_total": 96080,
            "garantia_reserva": "Filtro PyArrow aplicado en lectura; 0 lecturas cargadas de prueba_principal (>=2020-05-01) ni de 2021.",
        },
        "varianza_explicada_por_fase": r2_phase,
        "estabilidad_umbrales_por_pliegue": fold_thresholds,
        "procedencia_y_soporte_por_estacion": provenance,
        "entorno": {
            "python": platform.python_version(),
            "pandas": pd.__version__,
            "numpy": np.__version__,
            "pyarrow": pa.__version__,
            "matplotlib": matplotlib.__version__,
        },
        "sha256_insumos": hashes,
    }
    (args.out_dir / "MANIFIESTO.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("CARACTERIZACION_4_3_6_OK")


if __name__ == "__main__":
    main()
