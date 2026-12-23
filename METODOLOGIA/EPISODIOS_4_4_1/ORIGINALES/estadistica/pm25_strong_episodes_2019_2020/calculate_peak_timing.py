#!/usr/bin/env python3
"""Hourly peak timing for the fixed, PM2.5-only top-10 episode windows."""
from pathlib import Path

import pandas as pd


ROOT = Path("/home/dbaez/pm25_ml_experiment")
OUT = ROOT / "04_features/experiments/pm25_strong_episodes_2019_2020"
INPUT = ROOT / "04_features/experiments/exp01_pm25_only/data/matrix_fiuna_pm25_only_2019_2020_relaxed.parquet"
EPISODES = OUT / "top10_strong_pm25_episodes_2019_2020.csv"


def iso(dt):
    return dt.isoformat().replace("+00:00", "Z")


def main():
    pm = pd.read_parquet(INPUT, columns=["datetime_utc", "pm25_regional_median"])
    pm["datetime_utc"] = pd.to_datetime(pm["datetime_utc"], utc=True)
    pm = pm.drop_duplicates("datetime_utc").set_index("datetime_utc").sort_index()
    episodes = pd.read_csv(EPISODES)
    episodes["timestamp_utc"] = pd.to_datetime(episodes["timestamp_utc"], utc=True)

    records = []
    for episode in episodes.itertuples(index=False):
        t0 = episode.timestamp_utc
        window = pm.loc[t0 - pd.Timedelta(hours=72):t0 + pd.Timedelta(hours=72), "pm25_regional_median"].dropna()
        if t0 not in window.index:
            raise ValueError(f"No PM2.5 at fixed t0 {t0}")
        # Descending concentration; exact ties resolve to the earlier timestamp.
        ordered = window.rename_axis("timestamp_utc").reset_index(name="pm25").sort_values(
            ["pm25", "timestamp_utc"], ascending=[False, True], kind="mergesort"
        ).reset_index(drop=True)
        first, second = ordered.iloc[0], ordered.iloc[1]
        records.append({
            "rank": int(episode.selection_rank),
            "t0_selection": iso(t0),
            "t_peak_hourly": iso(first.timestamp_utc),
            "delta_peak_vs_t0_hours": int((first.timestamp_utc - t0).total_seconds() // 3600),
            "pm25_at_t_peak": float(first.pm25),
            "pm25_at_t0": float(window.loc[t0]),
            "pm25_6h_at_t0": float(episode.mean_pm25_6h),
            "t_second_peak_hourly": iso(second.timestamp_utc),
            "second_peak_relative_hours": int((second.timestamp_utc - t0).total_seconds() // 3600),
            "pm25_at_second_peak": float(second.pm25),
            "peak_minus_second_peak": float(first.pm25 - second.pm25),
            "tie_for_hourly_maximum": bool((ordered.pm25 == first.pm25).sum() > 1),
        })
    result = pd.DataFrame(records).sort_values("rank")
    result.to_csv(OUT / "pm25_top10_peak_timing.csv", index=False, float_format="%.6f")

    with (OUT / "pm25_top10_peak_timing.md").open("w") as f:
        f.write("# Timing de picos horarios PM2.5: episodios top-10 fijos\n\n")
        f.write("Fuente: la misma `pm25_regional_median` curada usada para seleccionar los episodios. "
                "Cada pico se busca en `[t0_selection - 72 h, t0_selection + 72 h]`; no se alteran rangos ni t0. "
                "Los empates del máximo se resuelven por la primera hora UTC. El segundo pico es la segunda fila "
                "del orden descendente PM2.5, después de resolver por hora.\n\n")
        f.write("| Rank | t0 selection | t_peak hourly | Δ h | PM2.5 peak | PM2.5 t0 | Media 6 h t0 | Segundo pico | Δ segundo h | Diferencia | Empate máximo |\n")
        f.write("|---:|---|---|---:|---:|---:|---:|---|---:|---:|---|\n")
        for row in result.itertuples(index=False):
            f.write(
                f"| {row.rank} | {row.t0_selection} | {row.t_peak_hourly} | {row.delta_peak_vs_t0_hours} | "
                f"{row.pm25_at_t_peak:.3f} | {row.pm25_at_t0:.3f} | {row.pm25_6h_at_t0:.3f} | "
                f"{row.t_second_peak_hourly} | {row.second_peak_relative_hours} | "
                f"{row.peak_minus_second_peak:.3f} | {'sí' if row.tie_for_hourly_maximum else 'no'} |\n"
            )


if __name__ == "__main__":
    main()
