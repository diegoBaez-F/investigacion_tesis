#!/usr/bin/env python3
"""Bloque A: Caracterizacion reproducible de los libros XLS MADES_PARAGUAY (2022-2023) y referencia 2021.

Mantiene los libros XLS estrictamente separados del panel API 2024-2026.
"""
from __future__ import annotations

import hashlib
import os
from pathlib import Path
import numpy as np
import pandas as pd
import xlrd

RAW_DIR = Path("/home/dbaez/tesis/data/mades/raw")
OUT_DIR = Path("/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/MADES/CARACTERIZACION_2022_2026")
TAB_DIR = OUT_DIR / "tablas"
CACHE_DIR = Path("/tmp/mades_2022_2026_cache")

COL_MAP = [
    (1, "CO"),
    (2, "NO2"),
    (3, "OZONE"),
    (4, "PM10"),
    (5, "PM25"),
    (6, "SO2_colG"),
    (7, "SO2_colH"),
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def max_missing_gap(valid_mask: np.ndarray) -> int:
    # Longest consecutive False run between first and last valid observation
    idx = np.where(valid_mask)[0]
    if len(idx) == 0:
        return len(valid_mask)
    sub = valid_mask[idx[0] : idx[-1] + 1]
    best = 0
    cur = 0
    for v in sub:
        if not v:
            cur += 1
            if cur > best:
                best = cur
        else:
            cur = 0
    return int(best)


def flatline_stats(vals: np.ndarray, min_len: int = 12) -> tuple[int, int, int]:
    """Return (n_runs_ge_min, max_run_len, n_zero_runs_ge_min) on hourly array."""
    n_runs = 0
    n_zero_runs = 0
    max_run = 0
    cur = 0
    prev = np.nan
    for v in vals:
        if np.isnan(v):
            if cur >= min_len:
                n_runs += 1
                if prev == 0.0:
                    n_zero_runs += 1
            if cur > max_run:
                max_run = cur
            cur = 0
            prev = np.nan
        elif cur > 0 and v == prev:
            cur += 1
        else:
            if cur >= min_len:
                n_runs += 1
                if prev == 0.0:
                    n_zero_runs += 1
            if cur > max_run:
                max_run = cur
            cur = 1
            prev = v
    if cur >= min_len:
        n_runs += 1
        if prev == 0.0:
            n_zero_runs += 1
    if cur > max_run:
        max_run = cur
    return n_runs, max_run, n_zero_runs


def read_xls_year(year: int) -> tuple[pd.DataFrame, str]:
    path = RAW_DIR / f"{year} completo.xls"
    digest = sha256_file(path)
    wb = xlrd.open_workbook(str(path))
    sh = wb.sheet_by_index(0)
    dates = []
    data = {name: [] for _, name in COL_MAP}
    for r in range(3, sh.nrows):
        dt_val = sh.cell_value(r, 0)
        dt_tuple = xlrd.xldate_as_tuple(dt_val, wb.datemode)
        dates.append(pd.Timestamp(*dt_tuple))
        for c_idx, name in COL_MAP:
            cell = sh.cell(r, c_idx)
            if cell.ctype == xlrd.XL_CELL_NUMBER:
                data[name].append(float(cell.value))
            else:
                data[name].append(np.nan)
    df = pd.DataFrame(data, index=pd.DatetimeIndex(dates, name="timestamp_xls"))
    df["year"] = year
    return df, digest


def main() -> None:
    TAB_DIR.mkdir(parents=True, exist_ok=True)
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    inv_rows = []
    dist_rows = []
    mon_rows = []
    coh_rows = []
    frames = []

    for year in (2021, 2022, 2023):
        df, digest = read_xls_year(year)
        frames.append(df)
        n_grid = len(df)
        assert n_grid == 8760, f"Unexpected grid length {n_grid} in {year}"
        assert df.index.is_monotonic_increasing and df.index.is_unique

        # 1. Inventory & coverage + anomalies
        for _, var in COL_MAP:
            s = df[var]
            valid = s.notna()
            n_val = int(valid.sum())
            cov = 100.0 * n_val / n_grid
            n_zero = int((s == 0.0).sum())
            n_neg = int((s < 0.0).sum())
            gap = max_missing_gap(valid.to_numpy())
            n_fl, max_fl, n_fl0 = flatline_stats(s.to_numpy(), min_len=12)
            first_v = str(df.index[valid][0]) if n_val > 0 else ""
            last_v = str(df.index[valid][-1]) if n_val > 0 else ""
            inv_rows.append(
                {
                    "anio": year,
                    "variable": var,
                    "horas_reticula": n_grid,
                    "n_validas": n_val,
                    "cobertura_pct": round(cov, 2),
                    "n_ceros": n_zero,
                    "ceros_pct": round(100.0 * n_zero / n_val, 3) if n_val else np.nan,
                    "n_negativos": n_neg,
                    "negativos_pct": round(100.0 * n_neg / n_val, 3) if n_val else np.nan,
                    "hueco_interno_max_h": gap,
                    "rachas_constantes_ge12h": n_fl,
                    "racha_constante_max_h": max_fl,
                    "rachas_cero_ge12h": n_fl0,
                    "primera_valida": first_v,
                    "ultima_valida": last_v,
                    "sha256_xls": digest,
                }
            )

            # 2. Annual distributions (all numeric & non-negative) + daily >=75% (18/24 h)
            if n_val == 0:
                continue
            for treat, mask in [("todos_numericos", valid), ("no_negativos", valid & (s >= 0.0))]:
                sub = s[mask]
                if len(sub) == 0:
                    continue
                q = sub.quantile([0.05, 0.25, 0.50, 0.75, 0.90, 0.95, 0.99])
                # Daily aggregation with >= 18 valid hours (75%)
                daily_grp = sub.groupby(sub.index.normalize())
                daily_cnt = daily_grp.count()
                daily_mean = daily_grp.mean()[daily_cnt >= 18]
                dist_rows.append(
                    {
                        "anio": year,
                        "variable": var,
                        "tratamiento": treat,
                        "n_horas": int(len(sub)),
                        "media": round(float(sub.mean()), 3),
                        "de": round(float(sub.std(ddof=1)), 3),
                        "min": round(float(sub.min()), 3),
                        "p05": round(float(q.loc[0.05]), 3),
                        "p25": round(float(q.loc[0.25]), 3),
                        "p50": round(float(q.loc[0.50]), 3),
                        "p75": round(float(q.loc[0.75]), 3),
                        "iqr": round(float(q.loc[0.75] - q.loc[0.25]), 3),
                        "p90": round(float(q.loc[0.90]), 3),
                        "p95": round(float(q.loc[0.95]), 3),
                        "p99": round(float(q.loc[0.99]), 3),
                        "max": round(float(sub.max()), 3),
                        "dias_ge75pct": int(len(daily_mean)),
                        "diario_p50": round(float(daily_mean.median()), 3) if len(daily_mean) else np.nan,
                        "diario_p90": round(float(daily_mean.quantile(0.90)), 3) if len(daily_mean) else np.nan,
                        "diario_max": round(float(daily_mean.max()), 3) if len(daily_mean) else np.nan,
                    }
                )

            # 3. Monthly seasonality (all numeric)
            for m in range(1, 13):
                sm = s[df.index.month == m]
                vm = sm.dropna()
                n_m = len(sm)
                nv_m = len(vm)
                mon_rows.append(
                    {
                        "anio": year,
                        "mes": m,
                        "variable": var,
                        "horas_mes": n_m,
                        "n_validas": nv_m,
                        "cobertura_pct": round(100.0 * nv_m / n_m, 2),
                        "media": round(float(vm.mean()), 3) if nv_m else np.nan,
                        "p25": round(float(vm.quantile(0.25)), 3) if nv_m else np.nan,
                        "p50": round(float(vm.median()), 3) if nv_m else np.nan,
                        "p75": round(float(vm.quantile(0.75)), 3) if nv_m else np.nan,
                        "p90": round(float(vm.quantile(0.90)), 3) if nv_m else np.nan,
                        "n_negativos": int((vm < 0.0).sum()),
                        "n_ceros": int((vm == 0.0).sum()),
                    }
                )

        # 4. Internal PM2.5 vs PM10 coherence
        pm = df[["PM25", "PM10"]].dropna()
        n_all = len(pm)
        pm_nn = pm[(pm["PM25"] >= 0) & (pm["PM10"] >= 0)]
        pm_pos = pm[(pm["PM25"] > 0) & (pm["PM10"] > 0)]
        inv_all = int((pm["PM10"] < pm["PM25"]).sum())
        inv_nn = int((pm_nn["PM10"] < pm_nn["PM25"]).sum())
        inv_pos = int((pm_pos["PM10"] < pm_pos["PM25"]).sum())
        eq_pos = int((pm_pos["PM10"] == pm_pos["PM25"]).sum())
        eq_zero = int(((pm["PM10"] == 0) & (pm["PM25"] == 0)).sum())
        diff_all = pm["PM10"] - pm["PM25"]
        ratio_pos = pm_pos["PM25"] / pm_pos["PM10"]
        coh_rows.append(
            {
                "anio": year,
                "pares_numericos": n_all,
                "pares_no_negativos": len(pm_nn),
                "pares_positivos": len(pm_pos),
                "inversiones_todos_n": inv_all,
                "inversiones_todos_pct": round(100.0 * inv_all / n_all, 3) if n_all else np.nan,
                "inversiones_no_neg_n": inv_nn,
                "inversiones_no_neg_pct": round(100.0 * inv_nn / len(pm_nn), 3) if len(pm_nn) else np.nan,
                "inversiones_pos_n": inv_pos,
                "inversiones_pos_pct": round(100.0 * inv_pos / len(pm_pos), 3) if len(pm_pos) else np.nan,
                "igualdades_pos_n": eq_pos,
                "igualdades_cero_n": eq_zero,
                "mediana_pm10_menos_pm25": round(float(diff_all.median()), 3),
                "mediana_cociente_pm25_pm10_pos": round(float(ratio_pos.median()), 4),
                "iqr_cociente_pm25_pm10_pos": round(float(ratio_pos.quantile(0.75) - ratio_pos.quantile(0.25)), 4),
                "spearman_pm25_pm10_pos": round(float(pm_pos["PM25"].corr(pm_pos["PM10"], method="spearman")), 4),
                "pearson_pm25_pm10_pos": round(float(pm_pos["PM25"].corr(pm_pos["PM10"], method="pearson")), 4),
            }
        )

    pd.DataFrame(inv_rows).to_csv(TAB_DIR / "01_xls_inventario_y_cobertura_2021_2023.tsv", sep="\t", index=False)
    pd.DataFrame(dist_rows).to_csv(TAB_DIR / "02_xls_distribuciones_anuales_2021_2023.tsv", sep="\t", index=False)
    pd.DataFrame(mon_rows).to_csv(TAB_DIR / "03_xls_estacionalidad_mensual_2021_2023.tsv", sep="\t", index=False)
    pd.DataFrame(coh_rows).to_csv(TAB_DIR / "04_xls_coherencia_pm_2021_2023.tsv", sep="\t", index=False)

    all_xls = pd.concat(frames)
    all_xls.to_parquet(CACHE_DIR / "xls_2021_2023_hourly.parquet")

    print("=== BLOQUE A (XLS 2021-2023) COMPLETADO ===")
    print(pd.DataFrame(inv_rows)[["anio", "variable", "n_validas", "cobertura_pct", "n_ceros", "n_negativos", "hueco_interno_max_h", "rachas_constantes_ge12h"]].to_string(index=False))
    print("\n=== COHERENCIA PM25 vs PM10 ===")
    print(pd.DataFrame(coh_rows).to_string(index=False))


if __name__ == "__main__":
    main()
