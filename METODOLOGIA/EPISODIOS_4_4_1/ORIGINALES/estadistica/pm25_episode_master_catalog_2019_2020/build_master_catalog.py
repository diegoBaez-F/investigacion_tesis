#!/usr/bin/env python3
"""Integrate existing PM2.5 episode, AQI-scale, and timing results without re-detection."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path("/home/dbaez/pm25_ml_experiment")
OUT = ROOT / "04_features/experiments/pm25_episode_master_catalog_2019_2020"
EPISODE_DIR = ROOT / "04_features/experiments/pm25_strong_episodes_2019_2020"
SUSTAINED = ROOT / "04_features/experiments/pm25_sustained_episodes_2019_2020/pm25_sustained_episode_catalog.csv"
AQI_DIR = ROOT / "04_features/experiments/pm25_aqi_epa_2019_2020"
AQI_EVENTS = AQI_DIR / "sustained_events_aqi_summary.csv"
AQI_TOP10 = AQI_DIR / "top10_aqi_summary.csv"
AQI_HOURLY = AQI_DIR / "pm25_aqi_epa_hourly.csv"
TOP10 = EPISODE_DIR / "top10_strong_pm25_episodes_2019_2020.csv"
PEAKS = EPISODE_DIR / "pm25_top10_peak_timing.csv"
BACKWARD_DIR = ROOT / "04_features/experiments"

CATEGORY_COLORS = {
    "Good": "#00a651", "Moderate": "#ffde33",
    "Unhealthy for Sensitive Groups": "#ff9933", "Unhealthy": "#cc0033",
    "Very Unhealthy": "#660099", "Hazardous": "#7e0023",
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def iso(value: pd.Timestamp) -> str:
    return value.isoformat().replace("+00:00", "Z")


def hysplit_backward_exists(t0: pd.Timestamp) -> bool:
    name = f"hysplit_backward_asu_{t0:%Y%m%d}_{t0:%H}_bwd48"
    return (BACKWARD_DIR / name).is_dir()


def comparable(left: pd.Series, right: pd.Series) -> bool:
    return left.fillna("__NA__").astype(str).equals(right.fillna("__NA__").astype(str))


def add_aqi_background(ax: plt.Axes, upper: float) -> None:
    categories = [(0, 50, "Good"), (51, 100, "Moderate"), (101, 150, "Unhealthy for Sensitive Groups"),
                  (151, 200, "Unhealthy"), (201, 300, "Very Unhealthy"), (301, 500, "Hazardous")]
    for low, high, label in categories:
        if low <= upper:
            ax.axhspan(low, min(high, upper), color=CATEGORY_COLORS[label], alpha=0.10, zorder=0)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    sustained = pd.read_csv(SUSTAINED)
    aqi_events = pd.read_csv(AQI_EVENTS)
    top10 = pd.read_csv(TOP10)
    peaks = pd.read_csv(PEAKS)
    aqi_top10 = pd.read_csv(AQI_TOP10)
    hourly = pd.read_csv(AQI_HOURLY)
    for frame, columns in ((sustained, ["start_utc", "end_utc"]), (aqi_events, ["start_utc", "end_utc"]),
                           (top10, ["timestamp_utc", "window_start_utc", "window_end_utc"]),
                           (peaks, ["t0_selection", "t_peak_hourly"]),
                           (aqi_top10, ["t0_selection", "t_peak_hourly"]), (hourly, ["datetime_utc"])):
        for column in columns:
            frame[column] = pd.to_datetime(frame[column], utc=True)

    discrepancies: list[str] = []
    if set(sustained.event_id) != set(aqi_events.event_id):
        discrepancies.append("event_id set differs between sustained and AQI summaries")
    combined = sustained.merge(aqi_events, on="event_id", how="outer", suffixes=("_s", "_aqi"), indicator=True)
    if not (combined["_merge"] == "both").all():
        discrepancies.append("non-one-to-one sustained/AQI event merge")
    combined = combined.loc[combined["_merge"] == "both"].copy()
    for column in ("start_utc", "end_utc", "duration_hours", "pm25_max", "pm25_mean", "max_rolling_mean_24h"):
        if not comparable(combined[f"{column}_s"], combined[f"{column}_aqi"]):
            discrepancies.append(f"{column} differs between sustained and AQI summaries")
    if discrepancies:
        raise ValueError("; ".join(discrepancies))

    top = top10.merge(peaks, left_on="selection_rank", right_on="rank", validate="one_to_one")
    top = top.merge(aqi_top10, on=["rank", "t0_selection", "t_peak_hourly"], validate="one_to_one")
    links: dict[str, dict] = {}
    uncontained: list[dict] = []
    for row in top.itertuples(index=False):
        matches = combined.loc[combined.start_utc_s.le(row.t0_selection) & combined.end_utc_s.ge(row.t0_selection), "event_id"]
        if len(matches) == 1:
            event_id = matches.iloc[0]
            if event_id in links:
                raise ValueError(f"Two top-10 ranks link to {event_id}")
            links[event_id] = row._asdict()
        elif len(matches) == 0:
            uncontained.append(row._asdict())
        else:
            raise ValueError(f"Top-10 R{row.selection_rank} matches multiple sustained events")

    # Existing input values form the base master table; no detection is performed.
    master = pd.DataFrame({
        "episode_id": combined.event_id,
        "sustained_event_id": combined.event_id,
        "is_sustained_event": True,
        "start_utc": combined.start_utc_s.map(iso), "end_utc": combined.end_utc_s.map(iso),
        "duration_h": combined.duration_hours_s.astype(int),
        "pm25_max_hourly": combined.pm25_max_s,
        "pm25_time_max_hourly": combined.pm25_max_time_utc,
        "pm25_mean_event": combined.pm25_mean_s,
        "pm25_median_event": combined.pm25_median,
        "pm25_max_6h": combined.max_rolling_mean_6h,
        "pm25_max_12h": combined.max_rolling_mean_12h,
        "pm25_max_24h": combined.max_rolling_mean_24h_s,
        "pm25_integral_simple": combined.pm25_time_integral_ug_m3_h,
        "maximum_percentile_reached": combined.highest_percentile_threshold_attained,
        "robustness_count": combined.robustness_count,
        "aqi_max": combined.aqi_max,
        "aqi_time_max": combined.aqi_max_time_utc,
        "aqi_category_max": combined.aqi_max_category,
        "aqi_mean_event": combined.aqi_mean_descriptor,
        "hours_aqi_good": combined.hours_aqi_good,
        "hours_aqi_moderate": combined.hours_aqi_moderate,
        "hours_aqi_usg": combined.hours_aqi_unhealthy_for_sensitive_groups,
        "hours_aqi_unhealthy": combined.hours_aqi_unhealthy,
        "hours_aqi_very_unhealthy": combined.hours_aqi_very_unhealthy,
        "hours_aqi_hazardous": combined.hours_aqi_hazardous,
    })
    master["top10_rank"] = pd.Series(pd.NA, index=master.index, dtype="Int64")
    master["is_top10"] = False
    master["t0_selection"] = pd.NA
    master["t_peak_hourly"] = pd.NA
    master["delta_peak_vs_t0_h"] = pd.Series(pd.NA, index=master.index, dtype="Int64")
    master["pm25_at_t0"] = np.nan
    master["pm25_6h_at_t0"] = np.nan
    master["aqi_24h_at_t0_selection"] = np.nan
    master["aqi_24h_at_t_peak_hourly"] = np.nan
    master["aqi_24h_max_pm72h"] = np.nan
    master["aqi_24h_max_category_pm72h"] = pd.NA
    master["hysplit_backward_available"] = pd.NA
    master["hysplit_forward_available"] = pd.NA
    master["chimere_available"] = pd.NA
    master["visual_gfas_hysplit_interest"] = pd.NA
    master["visual_notes"] = pd.NA
    master["fire_transport_notes"] = pd.NA

    for event_id, row in links.items():
        index = master.index[master.episode_id == event_id][0]
        master.loc[index, "top10_rank"] = int(row["selection_rank"])
        master.loc[index, "is_top10"] = True
        master.loc[index, "t0_selection"] = iso(row["t0_selection"])
        master.loc[index, "t_peak_hourly"] = iso(row["t_peak_hourly"])
        master.loc[index, "delta_peak_vs_t0_h"] = int(row["delta_peak_vs_t0_hours"])
        master.loc[index, "pm25_at_t0"] = float(row["pm25_at_t0"])
        master.loc[index, "pm25_6h_at_t0"] = float(row["pm25_6h_at_t0"])
        master.loc[index, "aqi_24h_at_t0_selection"] = row["aqi_24h_at_t0_selection"]
        master.loc[index, "aqi_24h_at_t_peak_hourly"] = row["aqi_24h_at_t_peak_hourly"]
        master.loc[index, "aqi_24h_max_pm72h"] = row["aqi_24h_max_pm72h"]
        master.loc[index, "aqi_24h_max_category_pm72h"] = row["aqi_24h_max_category_pm72h"]
        if hysplit_backward_exists(row["t0_selection"]):
            master.loc[index, "hysplit_backward_available"] = True

    # Fallback requested by the specification, not used for the current inputs.
    # A top-10 outside a sustained event is represented by its pre-existing 6-hour selection window.
    for row in uncontained:
        start, end = row["window_start_utc"], row["window_end_utc"]
        segment = hourly.loc[(hourly.datetime_utc >= start) & (hourly.datetime_utc <= end)].copy()
        valid_pm = segment.pm25_regional_median.dropna()
        valid_aqi = segment.aqi_pm25_epa_scale.dropna()
        max_time = pd.to_datetime(segment.loc[segment.pm25_regional_median.idxmax(), "datetime_utc"], utc=True)
        aqi_time = pd.to_datetime(segment.loc[segment.aqi_pm25_epa_scale.idxmax(), "datetime_utc"], utc=True) if not valid_aqi.empty else pd.NaT
        counts = segment.aqi_category.value_counts()
        master.loc[len(master)] = {
            "episode_id": f"T{int(row['selection_rank']):03d}", "sustained_event_id": pd.NA,
            "is_sustained_event": False, "top10_rank": int(row["selection_rank"]), "is_top10": True,
            "start_utc": iso(start), "end_utc": iso(end), "duration_h": len(segment),
            "t0_selection": iso(row["t0_selection"]), "t_peak_hourly": iso(row["t_peak_hourly"]),
            "delta_peak_vs_t0_h": int(row["delta_peak_vs_t0_hours"]),
            "pm25_max_hourly": float(valid_pm.max()), "pm25_time_max_hourly": iso(max_time),
            "pm25_mean_event": float(valid_pm.mean()), "pm25_median_event": float(valid_pm.median()),
            "pm25_max_6h": np.nan, "pm25_max_12h": np.nan, "pm25_max_24h": np.nan,
            "pm25_integral_simple": float(valid_pm.sum()), "maximum_percentile_reached": pd.NA,
            "robustness_count": pd.NA, "pm25_at_t0": float(row["pm25_at_t0"]),
            "pm25_6h_at_t0": float(row["pm25_6h_at_t0"]),
            "aqi_max": int(valid_aqi.max()) if not valid_aqi.empty else pd.NA,
            "aqi_time_max": iso(aqi_time) if pd.notna(aqi_time) else pd.NA,
            "aqi_category_max": segment.loc[segment.aqi_pm25_epa_scale.idxmax(), "aqi_category"] if not valid_aqi.empty else pd.NA,
            "aqi_mean_event": float(valid_aqi.mean()) if not valid_aqi.empty else np.nan,
            "hours_aqi_good": int(counts.get("Good", 0)), "hours_aqi_moderate": int(counts.get("Moderate", 0)),
            "hours_aqi_usg": int(counts.get("Unhealthy for Sensitive Groups", 0)), "hours_aqi_unhealthy": int(counts.get("Unhealthy", 0)),
            "hours_aqi_very_unhealthy": int(counts.get("Very Unhealthy", 0)), "hours_aqi_hazardous": int(counts.get("Hazardous", 0)),
            "aqi_24h_at_t0_selection": row["aqi_24h_at_t0_selection"],
            "aqi_24h_at_t_peak_hourly": row["aqi_24h_at_t_peak_hourly"],
            "aqi_24h_max_pm72h": row["aqi_24h_max_pm72h"], "aqi_24h_max_category_pm72h": row["aqi_24h_max_category_pm72h"],
            "hysplit_backward_available": True if hysplit_backward_exists(row["t0_selection"]) else pd.NA,
            "hysplit_forward_available": pd.NA, "chimere_available": pd.NA,
            "visual_gfas_hysplit_interest": pd.NA, "visual_notes": pd.NA, "fire_transport_notes": pd.NA,
        }

    master["pm25_time_max_hourly"] = pd.to_datetime(master["pm25_time_max_hourly"], utc=True)
    starts = pd.to_datetime(master.start_utc, utc=True)
    ends = pd.to_datetime(master.end_utc, utc=True)
    master["time_from_start_to_peak_h"] = ((master.pm25_time_max_hourly - starts).dt.total_seconds() / 3600).astype("Int64")
    master["time_from_peak_to_end_h"] = ((ends - master.pm25_time_max_hourly).dt.total_seconds() / 3600).astype("Int64")
    master["peak_to_mean_ratio"] = master.pm25_max_hourly / master.pm25_mean_event
    master["peak_to_24h_ratio"] = master.pm25_max_hourly / master.pm25_max_24h
    master["pm25_time_max_hourly"] = master.pm25_time_max_hourly.map(iso)
    master = master.sort_values(["start_utc", "episode_id"], kind="mergesort").reset_index(drop=True)

    # Explicit quality-control assertions; the original source quantities are copied, never recomputed.
    if len(master) != len(sustained) + len(uncontained):
        raise AssertionError("Master row count is inconsistent")
    if master.is_top10.sum() != len(top10) or master.loc[master.is_top10, "top10_rank"].duplicated().any():
        raise AssertionError("Top-10 link is incomplete or duplicated")
    if not ((pd.to_datetime(master.start_utc, utc=True) <= pd.to_datetime(master.pm25_time_max_hourly, utc=True)) &
            (pd.to_datetime(master.pm25_time_max_hourly, utc=True) <= pd.to_datetime(master.end_utc, utc=True))).all():
        raise AssertionError("An hourly PM2.5 maximum lies outside its episode")

    master.to_csv(OUT / "pm25_episode_master_catalog.csv", index=False, float_format="%.6f")
    ge24 = master.loc[master.duration_h.ge(24)].copy()
    usg = master.loc[master.aqi_max.ge(101)].copy()
    ge24.to_csv(OUT / "episodes_ge24h.csv", index=False, float_format="%.6f")
    usg.to_csv(OUT / "episodes_aqi_usg_or_higher.csv", index=False, float_format="%.6f")

    with (OUT / "pm25_episode_master_catalog.md").open("w") as handle:
        handle.write("# Master catalog of fixed PM2.5 episodes, 2019–2020\n\n")
        handle.write(f"Rows: **{len(master)}**; sustained: **{int(master.is_sustained_event.sum())}**; top-10: **{int(master.is_top10.sum())}**; ")
        handle.write(f"duration ≥24 h: **{len(ge24)}**; AQI ≥USG: **{len(usg)}**.\n\n")
        handle.write("The master universe is the existing sustained-event catalog. No episodes were detected or re-ranked. `top10_rank` is linked only where the fixed t0 falls inside the existing consolidated interval. EPA-scale AQI is calculated previously from the trailing complete 24-hour regional PM2.5 mean; it is neither an official AQI nor NowCast.\n\n")
        handle.write("Reserved fire/transport fields are intentionally blank. `hysplit_backward_available=True` only confirms that a backward directory exists for that fixed top-10 t0; it does not encode a scientific assessment.\n")

    time = pd.to_datetime(hourly.datetime_utc, utc=True)
    pm = hourly.pm25_regional_median
    pm24 = hourly.pm25_24h_complete
    aqi = hourly.aqi_pm25_epa_scale
    upper = max(325, float(np.nanmax(aqi)) + 15)
    fig, axes = plt.subplots(3, 1, figsize=(18, 10), sharex=True, constrained_layout=True)
    for ax in axes:
        for row in ge24.itertuples(index=False):
            ax.axvspan(pd.Timestamp(row.start_utc), pd.Timestamp(row.end_utc) + pd.Timedelta(hours=1), color="#4daf4a", alpha=0.18)
        for row in usg.itertuples(index=False):
            ax.axvspan(pd.Timestamp(row.start_utc), pd.Timestamp(row.end_utc) + pd.Timedelta(hours=1), color="#ff9933", alpha=0.26)
    axes[0].plot(time, pm, color="#404040", linewidth=0.45, label="Hourly regional PM2.5")
    top_dates = pd.to_datetime(master.loc[master.is_top10, "t0_selection"], utc=True)
    axes[0].scatter(top_dates, pm.reindex(top_dates), s=27, color="#b2182b", edgecolor="white", linewidth=0.45, zorder=4, label="Fixed top-10 t0")
    axes[0].set(ylabel="PM2.5 (µg/m³)", title="Fixed PM2.5 episodes and pre-existing EPA-scale 24-hour characterization")
    axes[0].legend([plt.Line2D([], [], color="#404040"), plt.Rectangle((0, 0), 1, 1, color="#4daf4a", alpha=.3), plt.Rectangle((0, 0), 1, 1, color="#ff9933", alpha=.35), plt.Line2D([], [], marker="o", linestyle="", color="#b2182b")], ["Hourly PM2.5", "Sustained event ≥24 h", "Event AQI ≥USG", "Fixed top-10 t0"], frameon=False, loc="upper left", ncol=2)
    axes[1].plot(time, pm24, color="#377eb8", linewidth=0.65)
    axes[1].set(ylabel="24 h PM2.5 (µg/m³)")
    add_aqi_background(axes[2], upper)
    axes[2].plot(time, aqi, color="#222222", linewidth=0.55)
    axes[2].set(ylabel="EPA-scale PM2.5 AQI", xlabel="UTC", ylim=(0, upper))
    for ax in axes:
        ax.grid(axis="y", alpha=.18)
    fig.savefig(OUT / "pm25_episode_master_timeline.png", dpi=180)
    plt.close(fig)

    metadata = {
        "sources": {str(path.relative_to(ROOT)): sha256(path) for path in (SUSTAINED, AQI_EVENTS, AQI_TOP10, AQI_HOURLY, TOP10, PEAKS)},
        "universe": "existing 224 consolidated sustained episodes plus any fixed top-10 t0 not contained in that catalog",
        "master_rows": int(len(master)), "sustained_rows": int(master.is_sustained_event.sum()),
        "top10_rows": int(master.is_top10.sum()), "uncontained_top10_added": len(uncontained),
        "events_duration_ge_24h": int(len(ge24)), "events_aqi_usg_or_higher": int(len(usg)),
        "aqi_note": "EPA-scale PM2.5 AQI on trailing complete 24-hour pm25_regional_median; not official AQI and not NowCast.",
        "reserved_columns": ["visual_gfas_hysplit_interest", "visual_notes", "hysplit_backward_available", "hysplit_forward_available", "chimere_available", "fire_transport_notes"],
        "qc": {"discrepancies": discrepancies, "top10_duplicates": False, "original_values_recomputed": False},
    }
    (OUT / "analysis_metadata.json").write_text(json.dumps(metadata, indent=2))
    with (OUT / "README.md").open("w") as handle:
        handle.write("# PM2.5 episode master catalog, 2019–2020\n\n")
        handle.write("An integration of existing fixed top-10, sustained-event, and EPA-scale AQI outputs. It does not detect, rank, exclude, or prioritize episodes, and uses no fire, HYSPLIT, or CHIMERE quantity for selection.\n\n")
        handle.write("The main table has one row per existing consolidated sustained episode. It would add a fixed top-10 only if its existing t0 lay outside every sustained interval; none required addition in this version.\n\n")
        handle.write("`aqi_*` values are an EPA-scale PM2.5 AQI equivalent calculated previously from the trailing, complete 24-hour mean of `pm25_regional_median`. They are not official station AQI or NowCast. Adjacent hourly AQI values overlap by 23 hours.\n\n")
        handle.write("The six fire/transport fields are reserved and blank. The sole permitted availability flag is `hysplit_backward_available=True` for a top-10 only when its pre-existing backward directory is present.\n")

    print(json.dumps({"master_rows": len(master), "sustained": int(master.is_sustained_event.sum()),
                      "top10": int(master.is_top10.sum()), "ge24": len(ge24), "usg_or_higher": len(usg),
                      "uncontained_top10_added": len(uncontained)}, indent=2))


if __name__ == "__main__":
    main()
