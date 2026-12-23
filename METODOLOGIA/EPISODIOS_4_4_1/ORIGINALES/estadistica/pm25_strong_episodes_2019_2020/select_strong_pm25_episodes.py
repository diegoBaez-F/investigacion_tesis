#!/usr/bin/env python3
"""Pre-specified PM2.5-only selection of separated strong episodes."""

import csv
import math
from datetime import datetime, timedelta, timezone
from pathlib import Path
from statistics import median

import pyarrow.parquet as pq


ROOT = Path("/home/dbaez/pm25_ml_experiment")
INPUT = ROOT / "04_features/experiments/exp01_pm25_only/data/matrix_fiuna_pm25_only_2019_2020_relaxed.parquet"
OUT = ROOT / "04_features/experiments/pm25_strong_episodes_2019_2020"
N_EPISODES = 10
WINDOW_H = 6
SEPARATION_H = 72


def fmt_dt(dt):
    return dt.isoformat().replace("+00:00", "Z")


def parse_dt(x):
    return x if x.tzinfo else x.replace(tzinfo=timezone.utc)


def main():
    table = pq.read_table(INPUT, columns=["datetime_utc", "target_pm25", "pm25_regional_median"])
    rows = []
    for dt, target, median_pm in zip(
        table["datetime_utc"].to_pylist(),
        table["target_pm25"].to_pylist(),
        table["pm25_regional_median"].to_pylist(),
    ):
        dt = parse_dt(dt)
        if dt.year in (2019, 2020):
            if target is not None and median_pm is not None and abs(float(target) - float(median_pm)) > 1e-9:
                raise ValueError(f"target_pm25 != pm25_regional_median at {dt}")
            rows.append((dt, None if target is None else float(target)))

    rows.sort()
    values = {dt: value for dt, value in rows}
    start, end = rows[0][0], rows[-1][0]
    hourly = []
    t = start
    while t <= end:
        hourly.append((t, values.get(t)))
        t += timedelta(hours=1)

    candidates = []
    for i in range(WINDOW_H - 1, len(hourly)):
        window = hourly[i - WINDOW_H + 1:i + 1]
        vals = [v for _, v in window]
        if len(vals) == WINDOW_H and all(v is not None and math.isfinite(v) for v in vals):
            candidates.append({
                "timestamp": window[-1][0],
                "window_start": window[0][0],
                "window_end": window[-1][0],
                "values": vals,
                "mean_pm25_6h": sum(vals) / WINDOW_H,
                "median_pm25_6h": median(vals),
                "max_pm25_6h": max(vals),
            })

    ranked = sorted(candidates, key=lambda x: (-x["mean_pm25_6h"], x["timestamp"]))
    for rank, c in enumerate(ranked, 1):
        c["global_rank"] = rank
    selected = []
    for c in ranked:
        if all(abs(c["timestamp"] - s["timestamp"]) > timedelta(hours=SEPARATION_H) for s in selected):
            c = dict(c)
            c["selection_rank"] = len(selected) + 1
            selected.append(c)
            if len(selected) == N_EPISODES:
                break

    all_means = sorted(c["mean_pm25_6h"] for c in candidates)
    for c in selected:
        c["empirical_percentile_mean_6h"] = 100.0 * sum(x <= c["mean_pm25_6h"] for x in all_means) / len(all_means)

    OUT.mkdir(parents=True, exist_ok=True)
    fields = ["selection_rank", "global_rank", "timestamp_utc", "window_start_utc", "window_end_utc",
              "mean_pm25_6h", "median_pm25_6h", "max_pm25_6h", "hour_1", "hour_2", "hour_3",
              "hour_4", "hour_5", "hour_6", "empirical_percentile_mean_6h", "year", "month"]
    with (OUT / "top10_strong_pm25_episodes_2019_2020.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for c in selected:
            w.writerow({
                "selection_rank": c["selection_rank"], "global_rank": c["global_rank"],
                "timestamp_utc": fmt_dt(c["timestamp"]), "window_start_utc": fmt_dt(c["window_start"]),
                "window_end_utc": fmt_dt(c["window_end"]), "mean_pm25_6h": f'{c["mean_pm25_6h"]:.6f}',
                "median_pm25_6h": f'{c["median_pm25_6h"]:.6f}', "max_pm25_6h": f'{c["max_pm25_6h"]:.6f}',
                **{f"hour_{i+1}": f"{v:.6f}" for i, v in enumerate(c["values"])},
                "empirical_percentile_mean_6h": f'{c["empirical_percentile_mean_6h"]:.6f}',
                "year": c["timestamp"].year, "month": c["timestamp"].month,
            })

    target_t0 = datetime(2019, 11, 8, 10, tzinfo=timezone.utc)
    target_candidates = [c for c in ranked if c["timestamp"] == target_t0]
    md = OUT / "top10_strong_pm25_episodes_2019_2020.md"
    with md.open("w") as f:
        f.write("# Episodios fuertes PM2.5 2019–2020\n\n")
        f.write("Selección exclusivamente con `target_pm25` (verificado idéntico a `pm25_regional_median`), regularizado a horas UTC. No se usaron FIRMS, HYSPLIT, meteorología, estación del año ni resultados ML.\n\n")
        f.write(f"- Ventana retrospectiva: `[t-5h, t]`, exactamente 6 observaciones válidas.\n- Candidatos válidos: **{len(candidates)}**.\n- Selección: orden descendente de la media de 6 h, empate por timestamp más temprano; exclusión de `±72 h` inclusive, por lo que los seleccionados quedan separados por >72 h.\n- Percentil: proporción empírica de ventanas válidas con media <= la media del episodio.\n\n")
        f.write("| Rank | t0 UTC | Ventana 6 h | Media | Mediana | Máximo | Valores horarios | Percentil |\n|---:|---|---|---:|---:|---:|---|---:|\n")
        for c in selected:
            vals = ", ".join(f"{v:.2f}" for v in c["values"])
            f.write(f"| {c['selection_rank']} | {fmt_dt(c['timestamp'])} | {fmt_dt(c['window_start'])}–{fmt_dt(c['window_end'])} | {c['mean_pm25_6h']:.3f} | {c['median_pm25_6h']:.3f} | {c['max_pm25_6h']:.3f} | {vals} | {c['empirical_percentile_mean_6h']:.2f}% |\n")
        f.write("\n## Verificación del timestamp solicitado\n\n")
        if target_candidates:
            c = target_candidates[0]
            f.write(f"`2019-11-08 10:00 UTC` aparece como candidato natural: media de 6 h **{c['mean_pm25_6h']:.6f}**, ranking global **{c['global_rank']}** de {len(candidates)}.\n")
            selected_rank = next((x["selection_rank"] for x in selected if x["timestamp"] == target_t0), None)
            f.write(f"Fue seleccionado dentro del top 10 separado: **{'sí, rank '+str(selected_rank) if selected_rank else 'no'}**.\n")
        else:
            f.write("`2019-11-08 10:00 UTC` no tiene exactamente 6 observaciones válidas y no es candidato.\n")


if __name__ == "__main__":
    main()
