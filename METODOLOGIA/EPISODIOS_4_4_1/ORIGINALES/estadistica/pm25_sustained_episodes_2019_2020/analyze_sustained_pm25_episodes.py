#!/usr/bin/env python3
"""PM2.5-only exploratory catalog of sustained episodes, 2019–2020."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path("/home/dbaez/pm25_ml_experiment")
OUT = ROOT / "04_features/experiments/pm25_sustained_episodes_2019_2020"
SOURCE = ROOT / "04_features/experiments/exp01_pm25_only/data/matrix_fiuna_pm25_only_2019_2020_relaxed.parquet"
TOP10 = ROOT / "04_features/experiments/pm25_strong_episodes_2019_2020/top10_strong_pm25_episodes_2019_2020.csv"
PERCENTILES = (75, 80, 85, 90)
MIN_HOURS = (6, 12, 24)
GAPS = (0, 1)
FULL_START = pd.Timestamp("2019-01-01 00:00:00", tz="UTC")
FULL_END = pd.Timestamp("2020-12-31 23:00:00", tz="UTC")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def bridge_one_hour(mask: np.ndarray, valid: np.ndarray) -> np.ndarray:
    bridged = mask.copy()
    for i in range(1, len(mask) - 1):
        if not mask[i] and valid[i] and mask[i - 1] and mask[i + 1]:
            bridged[i] = True
    return bridged


def runs(mask: np.ndarray) -> list[tuple[int, int]]:
    padded = np.r_[False, mask, False].astype(np.int8)
    changes = np.diff(padded)
    starts = np.flatnonzero(changes == 1)
    ends = np.flatnonzero(changes == -1) - 1
    return list(zip(starts, ends))


def detect(series: pd.Series, threshold: float, minimum: int, gap: int) -> list[dict]:
    valid = series.notna().to_numpy()
    above = (series > threshold).fillna(False).to_numpy()
    active = above if gap == 0 else bridge_one_hour(above, valid)
    detections = []
    for start_i, end_i in runs(active):
        above_hours = int(above[start_i:end_i + 1].sum())
        if above_hours < minimum:
            continue
        detections.append({
            "start": series.index[start_i], "end": series.index[end_i],
            "span_hours": end_i - start_i + 1, "above_threshold_hours": above_hours,
        })
    return detections


def consolidate(primary: list[dict]) -> list[list[dict]]:
    ordered = sorted(primary, key=lambda row: (row["start"], row["end"]))
    components: list[list[dict]] = []
    for detection in ordered:
        if not components:
            components.append([detection])
            continue
        current_end = max(row["end"] for row in components[-1])
        if detection["start"] <= current_end:
            components[-1].append(detection)
        else:
            components.append([detection])
    return components


def iso(timestamp: pd.Timestamp) -> str:
    return timestamp.isoformat().replace("+00:00", "Z")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    raw = pd.read_parquet(SOURCE, columns=["datetime_utc", "target_pm25", "pm25_regional_median"])
    raw["datetime_utc"] = pd.to_datetime(raw["datetime_utc"], utc=True)
    mismatch = raw[["target_pm25", "pm25_regional_median"]].dropna().eval(
        "abs(target_pm25 - pm25_regional_median) > 1e-9"
    ).sum()
    if mismatch:
        raise ValueError("target_pm25 differs from pm25_regional_median")
    duplicates = int(raw["datetime_utc"].duplicated().sum())
    if duplicates:
        raise ValueError(f"Duplicated timestamps: {duplicates}")
    observed = raw.set_index("datetime_utc")["pm25_regional_median"].sort_index()
    hourly_index = pd.date_range(FULL_START, FULL_END, freq="h")
    series = observed.reindex(hourly_index)
    series.index.name = "datetime_utc"
    thresholds = {p: float(series.quantile(p / 100.0)) for p in PERCENTILES}
    rolling = {h: series.rolling(h, min_periods=h).mean() for h in (6, 12, 24)}

    all_detections = []
    sensitivity = []
    for gap in GAPS:
        for percentile in PERCENTILES:
            threshold = thresholds[percentile]
            for minimum in MIN_HOURS:
                found = detect(series, threshold, minimum, gap)
                for number, event in enumerate(found, 1):
                    all_detections.append({
                        **event, "gap_hours": gap, "percentile": percentile,
                        "threshold_pm25": threshold, "minimum_persistence_hours": minimum,
                        "detection_id": f"G{gap}_P{percentile}_D{minimum}_{number:03d}",
                    })
                sensitivity.append({
                    "gap_hours": gap, "percentile": percentile,
                    "threshold_pm25": threshold, "minimum_persistence_hours": minimum,
                    "raw_detection_count": len(found),
                    "detected_span_hours_total": int(sum(row["span_hours"] for row in found)),
                    "above_threshold_hours_total": int(sum(row["above_threshold_hours"] for row in found)),
                })
    sensitivity_df = pd.DataFrame(sensitivity)
    sensitivity_df.to_csv(OUT / "pm25_sustained_detection_sensitivity.csv", index=False, float_format="%.6f")

    primary = [row for row in all_detections if row["gap_hours"] == 0]
    components = consolidate(primary)
    top10 = pd.read_csv(TOP10)
    top10["timestamp_utc"] = pd.to_datetime(top10["timestamp_utc"], utc=True)
    catalog = []
    for number, component in enumerate(components, 1):
        start = min(row["start"] for row in component)
        end = max(row["end"] for row in component)
        values = series.loc[start:end]
        maximum_time = values.idxmax()
        definitions = {(row["percentile"], row["minimum_persistence_hours"]) for row in component}
        ranks = top10.loc[top10["timestamp_utc"].between(start, end), "selection_rank"].astype(int).tolist()
        attained = max((p for p in PERCENTILES if values.max() > thresholds[p]), default=None)
        event_roll = {h: values.rolling(h, min_periods=h).mean().max() for h in (6, 12, 24)}
        catalog.append({
            "event_id": f"S{number:03d}", "start_utc": iso(start), "end_utc": iso(end),
            "duration_hours": len(values), "pm25_max": float(values.max()),
            "pm25_max_time_utc": iso(maximum_time), "pm25_mean": float(values.mean()),
            "pm25_median": float(values.median()), "max_rolling_mean_6h": event_roll[6],
            "max_rolling_mean_12h": event_roll[12], "max_rolling_mean_24h": event_roll[24],
            "pm25_time_integral_ug_m3_h": float(values.sum()),
            "highest_percentile_threshold_attained": f"P{attained}" if attained else "",
            "robustness_count": len(definitions),
            "contains_top10_t0": bool(ranks),
            "top10_ranks": ";".join(f"R{rank}" for rank in ranks),
        })
    catalog_df = pd.DataFrame(catalog)
    catalog_df.to_csv(OUT / "pm25_sustained_episode_catalog.csv", index=False, float_format="%.6f")

    with (OUT / "pm25_sustained_episode_catalog.md").open("w") as handle:
        handle.write("# Catálogo exploratorio de episodios sostenidos PM2.5, 2019–2020\n\n")
        handle.write("Detección ciega a incendios sobre `pm25_regional_median`. El catálogo usa `gap=0`; "
                     "`gap=1` se conserva solo como sensibilidad. No se modificaron los top-10.\n\n")
        handle.write(f"Cobertura: {int(series.notna().sum()):,}/{len(series):,} horas válidas; "
                     f"{int(series.isna().sum()):,} NaN. Umbrales horarios: "
                     + ", ".join(f"P{p}={thresholds[p]:.4f}" for p in PERCENTILES)
                     + f" µg/m³. Eventos consolidados: {len(catalog_df)}; "
                     f"con top-10: {int(catalog_df['contains_top10_t0'].sum())}; "
                     f"sin top-10: {int((~catalog_df['contains_top10_t0']).sum())}.\n\n")
        handle.write("| Evento | Inicio UTC | Fin UTC | h | Máximo | Media | Máx. 24 h | Robustez | Top-10 |\n")
        handle.write("|---|---|---|---:|---:|---:|---:|---:|---|\n")
        for row in catalog_df.itertuples(index=False):
            max24 = "NA" if pd.isna(row.max_rolling_mean_24h) else f"{row.max_rolling_mean_24h:.2f}"
            handle.write(f"| {row.event_id} | {row.start_utc} | {row.end_utc} | {row.duration_hours} | "
                         f"{row.pm25_max:.2f} | {row.pm25_mean:.2f} | {max24} | {row.robustness_count} | "
                         f"{row.top10_ranks or '—'} |\n")

    # Complete timeline with fixed top-10 timestamps and consolidated sustained spans.
    fig, ax = plt.subplots(figsize=(18, 6.4), constrained_layout=True)
    ax.plot(series.index, series, color="#3a3a3a", linewidth=0.42, label="PM2.5 regional median (hourly)")
    first_span = True
    for row in catalog_df.itertuples(index=False):
        ax.axvspan(pd.Timestamp(row.start_utc), pd.Timestamp(row.end_utc) + pd.Timedelta(hours=1),
                   color="#4daf4a", alpha=0.18, label="Consolidated sustained episode" if first_span else None)
        first_span = False
    for idx, row in enumerate(top10.itertuples(index=False)):
        value = series.loc[row.timestamp_utc]
        ax.scatter(row.timestamp_utc, value, color="#b2182b", edgecolor="white", linewidth=0.5,
                   s=30, zorder=4, label="Fixed top-10 t0" if idx == 0 else None)
    ax.set(xlim=(FULL_START, FULL_END), ylim=(0, None), xlabel="UTC",
           ylabel="PM2.5 regional median (µg/m³)",
           title="Hourly PM2.5: fixed extremes and PM2.5-only sustained episodes")
    ax.grid(axis="y", alpha=0.22); ax.legend(frameon=False, loc="upper right")
    fig.savefig(OUT / "pm25_2019_2020_extreme_and_sustained_timeline.png", dpi=180)
    plt.close(fig)

    fig, axes = plt.subplots(2, 1, figsize=(18, 8.5), sharex=True, constrained_layout=True)
    for ax, hours, color in ((axes[0], 12, "#377eb8"), (axes[1], 24, "#984ea3")):
        ax.plot(rolling[hours].index, rolling[hours], color=color, linewidth=0.65,
                label=f"Retrospective {hours} h mean (complete windows)")
        for percentile in PERCENTILES:
            ax.axhline(thresholds[percentile], linewidth=0.75, alpha=0.75,
                       linestyle={75: "-", 80: "--", 85: "-.", 90: ":"}[percentile],
                       label=f"P{percentile} hourly = {thresholds[percentile]:.2f}")
        ax.set_ylabel("PM2.5 (µg/m³)"); ax.grid(alpha=0.2); ax.legend(ncol=5, fontsize=8, frameon=False)
    axes[0].set_title("Retrospective rolling PM2.5 means and hourly-distribution percentile thresholds")
    axes[1].set(xlim=(FULL_START, FULL_END), xlabel="UTC")
    fig.savefig(OUT / "pm25_2019_2020_rolling_percentiles.png", dpi=180)
    plt.close(fig)

    valid = series.notna()
    metadata = {
        "source": str(SOURCE.relative_to(ROOT)), "source_sha256": sha256(SOURCE),
        "variable": "pm25_regional_median", "timezone": "UTC",
        "requested_period": [iso(FULL_START), iso(FULL_END)],
        "source_observed_start": iso(observed.dropna().index.min()),
        "source_observed_end": iso(observed.dropna().index.max()),
        "expected_hour_count": len(series), "valid_hour_count": int(valid.sum()),
        "nan_hour_count": int(series.isna().sum()), "coverage_fraction": float(valid.mean()),
        "percentile_thresholds": {f"P{p}": thresholds[p] for p in PERCENTILES},
        "rolling_windows": {"hours": [6, 12, 24], "direction": "retrospective", "min_periods": "full window"},
        "detection": {
            "primary_gap_hours": 0, "sensitivity_gap_hours": 1,
            "threshold_rule": "hourly pm25_regional_median > empirical percentile threshold",
            "minimum_above_threshold_hours": list(MIN_HOURS),
            "gap_1_rule": "bridge exactly one finite below-threshold hour bounded by above-threshold hours; bridged hour does not count toward minimum",
        },
        "consolidation": "connected components of temporally overlapping gap=0 detections across all percentile-duration definitions; event bounds are component min(start), max(end)",
        "robustness_count": "number of unique percentile x minimum-duration definitions in each gap=0 component; maximum 12",
        "raw_detection_counts": sensitivity,
        "consolidated_event_count": len(catalog_df),
        "events_containing_top10": int(catalog_df["contains_top10_t0"].sum()),
        "events_without_top10": int((~catalog_df["contains_top10_t0"]).sum()),
    }
    (OUT / "analysis_metadata.json").write_text(json.dumps(metadata, indent=2))
    with (OUT / "README.md").open("w") as handle:
        handle.write("# PM2.5 sustained episodes, 2019–2020\n\n")
        handle.write("Exploratory PM2.5-only catalog. Fire products, HYSPLIT and external causal information are not used.\n\n")
        handle.write(f"Source: `{SOURCE.relative_to(ROOT)}`; variable: `pm25_regional_median`; timezone: UTC. "
                     f"Observed non-null coverage is {iso(observed.dropna().index.min())} through "
                     f"{iso(observed.dropna().index.max())}.\n\n")
        handle.write("Primary detections are uninterrupted (`gap=0`) runs above empirical hourly P75/P80/P85/P90, "
                     "evaluated at minimum persistence 6/12/24 h. `gap=1` is a fixed sensitivity analysis only. "
                     "Overlapping primary detections are consolidated deterministically into temporal connected components.\n\n")
        handle.write("Rolling 6/12/24 h maxima in the catalog are calculated within each consolidated event and require "
                     "the complete window; therefore 12 h or 24 h values may be missing for shorter events.\n")

    print(json.dumps({
        "percentiles": {f"P{p}": thresholds[p] for p in PERCENTILES},
        "events": len(catalog_df), "with_top10": int(catalog_df.contains_top10_t0.sum()),
        "without_top10": int((~catalog_df.contains_top10_t0).sum()),
        "valid_hours": int(valid.sum()), "nan_hours": int(series.isna().sum()),
    }, indent=2))


if __name__ == "__main__":
    main()
