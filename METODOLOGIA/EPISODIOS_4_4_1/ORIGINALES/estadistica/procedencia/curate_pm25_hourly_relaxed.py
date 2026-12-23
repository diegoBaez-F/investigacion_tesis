#!/usr/bin/env python3
from pathlib import Path
import pandas as pd
import numpy as np

IN = Path("03_data_curated/dib_pm25_intermediate_5min.parquet")
OUT = Path("03_data_curated/pm25_hourly_relaxed.parquet")

EXPECTED_RECORDS_PER_HOUR = 12


def main():
    df = pd.read_parquet(IN)

    df["datetime_utc"] = pd.to_datetime(df["datetime_utc"], utc=True).dt.floor("h")

    hourly = (
        df.groupby(["station_id", "datetime_utc"], observed=True)
        .agg(
            records_total=("pm25", "size"),

            pm1_mean=("pm1", "mean"),
            pm1_median=("pm1", "median"),
            pm1_count=("pm1", "count"),

            pm25_mean=("pm25", "mean"),
            pm25_median=("pm25", "median"),
            pm25_std=("pm25", "std"),
            pm25_min=("pm25", "min"),
            pm25_max=("pm25", "max"),
            pm25_count=("pm25", "count"),

            pm10_mean=("pm10", "mean"),
            pm10_median=("pm10", "median"),
            pm10_count=("pm10", "count"),

            temperature_mean=("temperature", "mean"),
            temperature_median=("temperature", "median"),
            temperature_count=("temperature", "count"),

            relative_humidity_mean=("relative_humidity", "mean"),
            relative_humidity_median=("relative_humidity", "median"),
            relative_humidity_count=("relative_humidity", "count"),

            atmospheric_pressure_mean=("atmospheric_pressure", "mean"),
            atmospheric_pressure_median=("atmospheric_pressure", "median"),
            atmospheric_pressure_count=("atmospheric_pressure", "count"),

            battery_level_mean=("battery_level", "mean"),
            battery_level_min=("battery_level", "min"),
            battery_level_count=("battery_level", "count"),

            was_missing_frac=("was_missing", "mean"),
            qc_pm25_negative_any=("qc_pm25_negative", "max"),
            qc_pm10_negative_any=("qc_pm10_negative", "max"),
            qc_rh_out_of_range_any=("qc_rh_out_of_range", "max"),
            qc_pressure_out_of_range_any=("qc_pressure_out_of_range", "max"),
        )
        .reset_index()
    )

    hourly["pm1_coverage"] = hourly["pm1_count"] / EXPECTED_RECORDS_PER_HOUR
    hourly["pm25_coverage"] = hourly["pm25_count"] / EXPECTED_RECORDS_PER_HOUR
    hourly["pm10_coverage"] = hourly["pm10_count"] / EXPECTED_RECORDS_PER_HOUR
    hourly["temperature_coverage"] = hourly["temperature_count"] / EXPECTED_RECORDS_PER_HOUR
    hourly["relative_humidity_coverage"] = hourly["relative_humidity_count"] / EXPECTED_RECORDS_PER_HOUR
    hourly["atmospheric_pressure_coverage"] = hourly["atmospheric_pressure_count"] / EXPECTED_RECORDS_PER_HOUR

    # Criterio anterior, conservado solo como diagnóstico.
    hourly["is_valid_pm25_hour_strict_9of12"] = hourly["pm25_count"] >= 9

    # Criterio relaxed para no desperdiciar señal horaria disponible.
    hourly["is_valid_pm25_hour"] = (
        hourly["pm25_median"].notna()
        & (hourly["pm25_median"] >= 0)
        & ~hourly["qc_pm25_negative_any"].fillna(False).astype(bool)
    )

    hourly["pm25_hour_quality"] = np.select(
        [
            hourly["pm25_count"] >= 9,
            hourly["pm25_count"] >= 6,
            hourly["pm25_count"] >= 3,
            hourly["pm25_count"] >= 1,
        ],
        [
            "high_9plus",
            "medium_6_8",
            "low_3_5",
            "very_low_1_2",
        ],
        default="none",
    )

    hourly = hourly.sort_values(["station_id", "datetime_utc"]).reset_index(drop=True)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    hourly.to_parquet(OUT, index=False)

    print(f"input rows: {len(df)}")
    print(f"output rows: {len(hourly)}")
    print(f"stations: {hourly['station_id'].nunique()}")
    print(f"time min: {hourly['datetime_utc'].min()}")
    print(f"time max: {hourly['datetime_utc'].max()}")
    print(f"strict valid pm25 hours: {hourly['is_valid_pm25_hour_strict_9of12'].sum()}")
    print(f"relaxed valid pm25 hours: {hourly['is_valid_pm25_hour'].sum()}")
    print(f"recovered station-hours: {(hourly['is_valid_pm25_hour'] & ~hourly['is_valid_pm25_hour_strict_9of12']).sum()}")
    print("\nquality counts:")
    print(hourly["pm25_hour_quality"].value_counts(dropna=False).sort_index())
    print(f"\noutput: {OUT}")


if __name__ == "__main__":
    main()
