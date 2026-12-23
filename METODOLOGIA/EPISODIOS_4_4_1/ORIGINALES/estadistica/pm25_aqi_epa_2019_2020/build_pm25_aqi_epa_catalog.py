#!/usr/bin/env python3
"""EPA-scale PM2.5 AQI characterization of the fixed PM2.5 episode catalogs."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path("/home/dbaez/pm25_ml_experiment")
OUT = ROOT / "04_features/experiments/pm25_aqi_epa_2019_2020"
SOURCE = ROOT / "04_features/experiments/exp01_pm25_only/data/matrix_fiuna_pm25_only_2019_2020_relaxed.parquet"
SUSTAINED = ROOT / "04_features/experiments/pm25_sustained_episodes_2019_2020/pm25_sustained_episode_catalog.csv"
TOP10 = ROOT / "04_features/experiments/pm25_strong_episodes_2019_2020/top10_strong_pm25_episodes_2019_2020.csv"
PEAKS = ROOT / "04_features/experiments/pm25_strong_episodes_2019_2020/pm25_top10_peak_timing.csv"
FULL_START = pd.Timestamp("2019-01-01 00:00:00", tz="UTC")
FULL_END = pd.Timestamp("2020-12-31 23:00:00", tz="UTC")

# 2024 EPA PM2.5 24-hour AQI breakpoints, through AQI 500.
BREAKPOINTS = [
    (0.0, 9.0, 0, 50, "Good"),
    (9.1, 35.4, 51, 100, "Moderate"),
    (35.5, 55.4, 101, 150, "Unhealthy for Sensitive Groups"),
    (55.5, 125.4, 151, 200, "Unhealthy"),
    (125.5, 225.4, 201, 300, "Very Unhealthy"),
    (225.5, 325.4, 301, 500, "Hazardous"),
]
CATEGORY_ORDER = [row[4] for row in BREAKPOINTS]
CATEGORY_COLORS = {
    "Good": "#00a651", "Moderate": "#ffde33",
    "Unhealthy for Sensitive Groups": "#ff9933", "Unhealthy": "#cc0033",
    "Very Unhealthy": "#660099", "Hazardous": "#7e0023",
}


def iso(value: pd.Timestamp) -> str:
    return value.isoformat().replace("+00:00", "Z")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def pm25_to_aqi(pm25_24h: pd.Series) -> tuple[pd.Series, pd.Series]:
    """EPA AQI from a complete 24-hour PM2.5 mean, with EPA truncation/rounding."""
    concentration = pd.Series(pm25_24h, dtype="float64")
    truncated = np.floor(concentration * 10.0) / 10.0
    aqi = pd.Series(np.nan, index=concentration.index, dtype="float64")
    for c_low, c_high, i_low, i_high, _ in BREAKPOINTS:
        mask = truncated.ge(c_low) & truncated.le(c_high)
        aqi.loc[mask] = (i_high - i_low) / (c_high - c_low) * (truncated.loc[mask] - c_low) + i_low

    # EPA TAD: above AQI 500, keep Equation 1 using PM2.5=325.4 as the AQI-500 concentration.
    c_low, c_high, i_low, i_high, _ = BREAKPOINTS[-1]
    above = truncated.gt(c_high)
    aqi.loc[above] = (i_high - i_low) / (c_high - c_low) * (truncated.loc[above] - c_low) + i_low
    return np.floor(aqi + 0.5), truncated


def aqi_category(aqi: pd.Series) -> pd.Series:
    result = pd.Series(pd.NA, index=aqi.index, dtype="object")
    for _c_low, _c_high, i_low, i_high, label in BREAKPOINTS:
        result.loc[aqi.ge(i_low) & aqi.le(i_high)] = label
    result.loc[aqi.gt(500)] = "Hazardous"
    return result


def validate_breakpoints() -> list[dict]:
    expected = {9.0: 50, 9.1: 51, 35.4: 100, 35.5: 101, 55.4: 150,
                55.5: 151, 125.4: 200, 125.5: 201, 225.4: 300, 225.5: 301}
    values = pd.Series(expected.keys(), dtype="float64")
    actual, truncated = pm25_to_aqi(values)
    rows = []
    for concentration, truncation, found in zip(values, truncated, actual):
        target = expected[float(concentration)]
        rows.append({"pm25_24h_input": float(concentration), "pm25_truncated": float(truncation),
                     "aqi_expected": target, "aqi_calculated": int(found), "pass": int(found) == target})
    if not all(row["pass"] for row in rows):
        raise RuntimeError(f"EPA breakpoint validation failed: {rows}")
    return rows


def add_aqi_background(ax: plt.Axes, upper: float, labels: bool = True) -> None:
    for _cl, _ch, lo, hi, label in BREAKPOINTS:
        if lo > upper:
            continue
        ax.axhspan(lo, min(hi, upper), color=CATEGORY_COLORS[label], alpha=0.10, zorder=0)
        if labels:
            ax.text(1.002, min((lo + hi) / 2, upper - 2), label, transform=ax.get_yaxis_transform(),
                    va="center", ha="left", fontsize=7, color=CATEGORY_COLORS[label])


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    validation = validate_breakpoints()

    raw = pd.read_parquet(SOURCE, columns=["datetime_utc", "target_pm25", "pm25_regional_median"])
    raw["datetime_utc"] = pd.to_datetime(raw["datetime_utc"], utc=True)
    if raw.datetime_utc.duplicated().any():
        raise ValueError("Duplicated source timestamps")
    mismatch = (raw[["target_pm25", "pm25_regional_median"]].dropna().eval(
        "abs(target_pm25 - pm25_regional_median) > 1e-9")).sum()
    if mismatch:
        raise ValueError("target_pm25 differs from pm25_regional_median")
    hourly = raw.set_index("datetime_utc")["pm25_regional_median"].sort_index().reindex(
        pd.date_range(FULL_START, FULL_END, freq="h"))
    hourly.index.name = "datetime_utc"
    pm25_24h = hourly.rolling(24, min_periods=24).mean()
    aqi, pm25_24h_truncated = pm25_to_aqi(pm25_24h)
    categories = aqi_category(aqi)

    hourly_out = pd.DataFrame({
        "datetime_utc": [iso(x) for x in hourly.index],
        "pm25_regional_median": hourly.values,
        "pm25_24h_complete": pm25_24h.values,
        "pm25_24h_truncated_0p1": pm25_24h_truncated.values,
        "aqi_pm25_epa_scale": aqi.values,
        "aqi_category": categories.values,
    })
    hourly_out.to_csv(OUT / "pm25_aqi_epa_hourly.csv", index=False, float_format="%.6f")

    sustained = pd.read_csv(SUSTAINED)
    sustained["start_utc"] = pd.to_datetime(sustained["start_utc"], utc=True)
    sustained["end_utc"] = pd.to_datetime(sustained["end_utc"], utc=True)
    event_rows = []
    for event in sustained.itertuples(index=False):
        window_aqi = aqi.loc[event.start_utc:event.end_utc]
        valid_aqi = window_aqi.dropna()
        maximum_time = valid_aqi.idxmax() if not valid_aqi.empty else pd.NaT
        counts = categories.loc[event.start_utc:event.end_utc].value_counts()
        event_rows.append({
            "event_id": event.event_id, "start_utc": iso(event.start_utc), "end_utc": iso(event.end_utc),
            "duration_hours": int(event.duration_hours), "pm25_max": float(event.pm25_max),
            "pm25_mean": float(event.pm25_mean), "max_rolling_mean_24h": event.max_rolling_mean_24h,
            "aqi_max": int(valid_aqi.max()) if not valid_aqi.empty else pd.NA,
            "aqi_max_time_utc": iso(maximum_time) if pd.notna(maximum_time) else "",
            "aqi_max_category": categories.loc[maximum_time] if pd.notna(maximum_time) else pd.NA,
            "aqi_mean_descriptor": float(valid_aqi.mean()) if not valid_aqi.empty else np.nan,
            **{f"hours_aqi_{label.replace(' ', '_').lower()}": int(counts.get(label, 0)) for label in CATEGORY_ORDER},
            "contains_top10_t0": bool(event.contains_top10_t0), "top10_ranks": event.top10_ranks if pd.notna(event.top10_ranks) else "",
        })
    events = pd.DataFrame(event_rows)
    events.to_csv(OUT / "sustained_events_aqi_summary.csv", index=False, float_format="%.6f")

    top10 = pd.read_csv(TOP10)
    top10["timestamp_utc"] = pd.to_datetime(top10["timestamp_utc"], utc=True)
    peaks = pd.read_csv(PEAKS)
    peaks["t0_selection"] = pd.to_datetime(peaks["t0_selection"], utc=True)
    peaks["t_peak_hourly"] = pd.to_datetime(peaks["t_peak_hourly"], utc=True)
    top_rows = []
    for episode in top10.merge(peaks, left_on="selection_rank", right_on="rank", validate="one_to_one").itertuples(index=False):
        local = aqi.loc[episode.t0_selection - pd.Timedelta(hours=72):episode.t0_selection + pd.Timedelta(hours=72)].dropna()
        local_max_time = local.idxmax() if not local.empty else pd.NaT
        top_rows.append({
            "rank": int(episode.selection_rank), "t0_selection": iso(episode.t0_selection),
            "t_peak_hourly": iso(episode.t_peak_hourly),
            "aqi_24h_at_t0_selection": aqi.loc[episode.t0_selection],
            "aqi_category_at_t0_selection": categories.loc[episode.t0_selection],
            "aqi_24h_at_t_peak_hourly": aqi.loc[episode.t_peak_hourly],
            "aqi_category_at_t_peak_hourly": categories.loc[episode.t_peak_hourly],
            "aqi_24h_max_pm72h": int(local.max()) if not local.empty else pd.NA,
            "aqi_24h_max_time_pm72h": iso(local_max_time) if pd.notna(local_max_time) else "",
            "aqi_24h_max_category_pm72h": categories.loc[local_max_time] if pd.notna(local_max_time) else pd.NA,
        })
    top_summary = pd.DataFrame(top_rows).sort_values("rank")
    top_summary.to_csv(OUT / "top10_aqi_summary.csv", index=False, float_format="%.6f")

    spans24 = events.loc[events.duration_hours.ge(24)].copy()
    aqi_upper = max(325.0, float(np.nanmax(aqi.values)) + 15.0)
    fig, ax = plt.subplots(figsize=(18, 6.6), constrained_layout=True)
    add_aqi_background(ax, aqi_upper)
    ax.plot(aqi.index, aqi, color="#202020", linewidth=0.55, label="EPA-scale PM2.5 AQI (24 h rolling)")
    first = True
    for row in spans24.itertuples(index=False):
        ax.axvspan(pd.Timestamp(row.start_utc), pd.Timestamp(row.end_utc) + pd.Timedelta(hours=1),
                   color="#4daf4a", alpha=0.23, label="Sustained event ≥24 h" if first else None)
        first = False
    top_dates = pd.to_datetime(top_summary.t0_selection, utc=True)
    ax.scatter(top_dates, aqi.reindex(top_dates), color="#b2182b", edgecolor="white", linewidth=0.5,
               s=30, zorder=4, label="Fixed top-10 t0")
    ax.set(xlim=(FULL_START, FULL_END), ylim=(0, aqi_upper), xlabel="UTC", ylabel="EPA-scale PM2.5 AQI",
           title="Regional 24-hour PM2.5 expressed on the EPA AQI scale")
    ax.grid(axis="y", alpha=0.2); ax.legend(frameon=False, loc="upper left")
    fig.savefig(OUT / "pm25_aqi_epa_timeline.png", dpi=180)
    plt.close(fig)

    fig, (ax_pm, ax_aqi) = plt.subplots(2, 1, figsize=(18, 8.5), sharex=True, constrained_layout=True)
    ax_pm.plot(hourly.index, hourly, color="#404040", linewidth=0.45)
    ax_pm.set(ylabel="Hourly regional PM2.5 (µg/m³)", title="Hourly PM2.5 versus complete 24-hour mean and EPA-scale AQI")
    ax_pm.grid(axis="y", alpha=0.2)
    pm_line = ax_aqi.plot(pm25_24h.index, pm25_24h, color="#377eb8", linewidth=0.65, label="Complete 24 h PM2.5 mean")
    ax_aqi.set(ylabel="24 h PM2.5 (µg/m³)", xlabel="UTC", xlim=(FULL_START, FULL_END))
    ax_aqi.grid(axis="y", alpha=0.2)
    aqi_axis = ax_aqi.twinx()
    aqi_line = aqi_axis.plot(aqi.index, aqi, color="#cc0033", linewidth=0.55, alpha=0.85, label="EPA-scale PM2.5 AQI")
    aqi_axis.set(ylim=(0, aqi_upper), ylabel="EPA-scale PM2.5 AQI")
    add_aqi_background(aqi_axis, aqi_upper, labels=False)
    ax_aqi.legend(pm_line + aqi_line, [x.get_label() for x in pm_line + aqi_line], frameon=False, loc="upper left")
    fig.savefig(OUT / "pm25_hourly_vs_24h_aqi_timeline.png", dpi=180)
    plt.close(fig)

    figure_events = spans24[["event_id", "duration_hours", "pm25_max", "pm25_mean", "max_rolling_mean_24h", "aqi_max", "aqi_max_category"]].copy()
    figure_events.columns = ["Event", "h", "PM2.5 max", "PM2.5 mean", "PM2.5 24 h max", "AQI max", "AQI category max"]
    for column in ["PM2.5 max", "PM2.5 mean", "PM2.5 24 h max"]:
        figure_events[column] = figure_events[column].map(lambda x: "NA" if pd.isna(x) else f"{x:.1f}")
    figure_events["AQI max"] = figure_events["AQI max"].astype("Int64").astype(str)
    fig_height = max(5.2, 0.36 * (len(figure_events) + 3))
    fig, ax = plt.subplots(figsize=(15, fig_height), constrained_layout=True)
    ax.axis("off")
    table = ax.table(cellText=figure_events.values, colLabels=figure_events.columns, cellLoc="center", loc="center")
    table.auto_set_font_size(False); table.set_fontsize(8); table.scale(1, 1.3)
    for (row, _col), cell in table.get_celld().items():
        if row == 0:
            cell.set_facecolor("#d9eaf7"); cell.set_text_props(weight="bold")
    ax.set_title("Fixed sustained events ≥24 h: PM2.5 and EPA-scale 24-hour AQI", pad=14)
    fig.savefig(OUT / "sustained_events_aqi_comparison.png", dpi=180)
    plt.close(fig)

    metadata = {
        "source": str(SOURCE.relative_to(ROOT)), "source_sha256": sha256(SOURCE),
        "variable": "pm25_regional_median", "timezone": "UTC",
        "period": [iso(FULL_START), iso(FULL_END)], "valid_hour_count": int(hourly.notna().sum()),
        "nan_hour_count": int(hourly.isna().sum()), "rolling_window": "trailing 24 hourly observations, exactly 24/24 valid",
        "not_official_aqi": "EPA-scale PM2.5 AQI equivalent on regional median; not an official station AQI and not NowCast.",
        "breakpoints": [dict(c_low=a, c_high=b, i_low=c, i_high=d, category=e) for a, b, c, d, e in BREAKPOINTS],
        "concentration_handling": "truncate PM2.5 24-hour mean to 0.1 ug/m3 before interpolation",
        "index_handling": "linear interpolation then round AQI to nearest integer",
        "above_325p4": "EPA TAD hazardous-category instruction: continue Equation 1 using 325.4 ug/m3 as the AQI-500 concentration.",
        "breakpoint_validation": validation,
        "event_catalog": str(SUSTAINED.relative_to(ROOT)), "event_count_all": int(len(events)),
        "event_count_duration_ge_24h": int(len(spans24)), "top10_count": int(len(top_summary)),
    }
    (OUT / "analysis_metadata.json").write_text(json.dumps(metadata, indent=2))

    with (OUT / "README.md").open("w") as handle:
        handle.write("# EPA-scale PM2.5 AQI on regional median, 2019–2020\n\n")
        handle.write("This is **not an official station AQI** and not EPA NowCast. It is an EPA-scale PM2.5 AQI equivalent computed from the trailing, complete 24-hour mean of `pm25_regional_median`. Consecutive hourly values overlap by 23 hours.\n\n")
        handle.write("## Method\n\n")
        handle.write("Each complete 24-hour mean is truncated to 0.1 µg/m³, mapped by the standard linear AQI equation, then rounded to the nearest integer. The 2024 PM2.5 breakpoints are 0.0–9.0/0–50, 9.1–35.4/51–100, 35.5–55.4/101–150, 55.5–125.4/151–200, 125.5–225.4/201–300, and 225.5–325.4/301–500. For a value above 325.4 µg/m³, EPA instructs use of Equation 1 with 325.4 as the AQI-500 concentration.\n\n")
        handle.write("The sustained-event catalog is read unchanged; no event is detected, re-ranked, or attributed here. Counts of AQI categories are overlapping hourly rolling-window values, not independent days.\n\n")
        handle.write("## Official EPA sources\n\n")
        handle.write("- EPA, *Technical Assistance Document for the Reporting of Daily Air Quality – the AQI* (May 2024): https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P101AP0Q.TXT\n")
        handle.write("- EPA AQS, *AQI Breakpoints* (PM2.5, 24-hour): https://aqs.epa.gov/aqsweb/documents/codetables/aqi_breakpoints.html\n")
        handle.write("- EPA, *Final Updates to the AQI for Particulate Matter* (2024): https://www.epa.gov/system/files/documents/2024-02/pm-naaqs-air-quality-index-fact-sheet.pdf\n")

    print(json.dumps({"valid_hours": int(hourly.notna().sum()), "events_all": int(len(events)),
                      "events_ge24": int(len(spans24)), "aqi_max": int(aqi.max()),
                      "categories_present": categories.dropna().value_counts().to_dict()}, indent=2))


if __name__ == "__main__":
    main()
