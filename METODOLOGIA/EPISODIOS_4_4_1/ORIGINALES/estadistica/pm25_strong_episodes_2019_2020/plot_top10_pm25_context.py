#!/usr/bin/env python3
"""Descriptive temporal context for the pre-selected PM2.5 top-10 episodes."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path("/home/dbaez/pm25_ml_experiment")
OUT = ROOT / "04_features/experiments/pm25_strong_episodes_2019_2020"
INPUT = ROOT / "04_features/experiments/exp01_pm25_only/data/matrix_fiuna_pm25_only_2019_2020_relaxed.parquet"
EPISODES = OUT / "top10_strong_pm25_episodes_2019_2020.csv"


def main() -> None:
    pm = pd.read_parquet(INPUT, columns=["datetime_utc", "pm25_regional_median"])
    pm["datetime_utc"] = pd.to_datetime(pm["datetime_utc"], utc=True)
    pm = pm.drop_duplicates("datetime_utc").set_index("datetime_utc").sort_index()
    full_index = pd.date_range("2019-01-01", "2020-12-31 23:00", freq="h", tz="UTC")
    pm = pm.reindex(full_index)
    pm.index.name = "datetime_utc"

    episodes = pd.read_csv(EPISODES)
    episodes["timestamp_utc"] = pd.to_datetime(episodes["timestamp_utc"], utc=True)
    if episodes["selection_rank"].tolist() != list(range(1, 11)):
        raise ValueError("The fixed top-10 ranks are not 1..10")

    records = []
    for row in episodes.itertuples(index=False):
        t0 = row.timestamp_utc
        window = pm.loc[t0 - pd.Timedelta(hours=72):t0 + pd.Timedelta(hours=72), "pm25_regional_median"]
        if t0 not in window.index:
            raise ValueError(f"Missing selected timestamp {t0}")
        maximum = window.max(skipna=True)
        max_time = window.idxmax(skipna=True)
        records.append({
            "rank": row.selection_rank,
            "t0_utc": t0.isoformat().replace("+00:00", "Z"),
            "pm25_6h": row.mean_pm25_6h,
            "pm25_t0": window.loc[t0],
            "pm25_max_minus72_plus72": maximum,
            "hora_relativa_del_maximo": int((max_time - t0).total_seconds() // 3600),
        })
    pd.DataFrame(records).to_csv(OUT / "pm25_top10_episode_context.csv", index=False, float_format="%.6f")

    # Figure 1: complete observed hourly series. No smoothing is applied.
    fig, ax = plt.subplots(figsize=(18, 6.2), constrained_layout=True)
    ax.plot(pm.index, pm["pm25_regional_median"], color="#3a3a3a", linewidth=0.42, label="PM2.5 regional median (hourly)")
    for row in episodes.itertuples(index=False):
        t0 = row.timestamp_utc
        value = pm.loc[t0, "pm25_regional_median"]
        ax.scatter(t0, value, s=32, color="#b2182b", edgecolor="white", linewidth=0.5, zorder=3)
        ax.annotate(f"R{row.selection_rank}", xy=(t0, value), xytext=(0, 7), textcoords="offset points",
                    ha="center", va="bottom", fontsize=8, color="#7f0000")
    ax.set(xlim=(full_index.min(), full_index.max()), ylim=(0, None), xlabel="UTC", ylabel="PM2.5 regional median (µg/m³)",
           title="Observed hourly regional PM2.5, 2019–2020; fixed top-10 episode timestamps")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(loc="upper right", frameon=False)
    fig.savefig(OUT / "pm25_2019_2020_top10_timeline.png", dpi=180)
    plt.close(fig)

    # Figure 2: identical ±72 h windows, with a common y-axis.
    y_max = max(pm.loc[row.timestamp_utc - pd.Timedelta(hours=72):row.timestamp_utc + pd.Timedelta(hours=72), "pm25_regional_median"].max(skipna=True)
                for row in episodes.itertuples(index=False))
    fig, axes = plt.subplots(5, 2, figsize=(15, 15), sharex=True, sharey=True, constrained_layout=True)
    relative = pd.Index(range(-72, 73), name="hours relative to t0")
    for ax, row in zip(axes.flat, episodes.itertuples(index=False)):
        t0 = row.timestamp_utc
        source = pm.loc[t0 - pd.Timedelta(hours=72):t0 + pd.Timedelta(hours=72), "pm25_regional_median"]
        source.index = ((source.index - t0).total_seconds() // 3600).astype(int)
        series = source.reindex(relative)
        ax.plot(relative, series, color="#2166ac", linewidth=1.05)
        ax.axvline(0, color="#b2182b", linewidth=0.9)
        ax.scatter(0, series.loc[0], color="#b2182b", s=22, zorder=3)
        ax.set_title(f"R{row.selection_rank} — {t0:%Y-%m-%d %H:%M} UTC\n6 h mean = {row.mean_pm25_6h:.3f} µg/m³", fontsize=9)
        ax.grid(alpha=0.22)
    for ax in axes[-1, :]:
        ax.set_xlabel("Hours relative to t0")
    for ax in axes[:, 0]:
        ax.set_ylabel("PM2.5 regional median (µg/m³)")
    for ax in axes.flat:
        ax.set_xlim(-72, 72)
        ax.set_ylim(0, y_max * 1.05)
    fig.suptitle("Fixed strong PM2.5 episodes: observed hourly windows (t0 ± 72 h)", fontsize=13)
    fig.savefig(OUT / "pm25_top10_relative_windows.png", dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    main()
