from pathlib import Path
import pandas as pd

SRC = Path("04_features/temporal/fiuna_pm25_regional_hourly_relaxed.parquet")
OUTDIR = Path("04_features/experiments/exp01_pm25_only_2019_2020_relaxed")
OUTDIR.mkdir(parents=True, exist_ok=True)

OUT = OUTDIR / "matrix_fiuna_pm25_only_2019_2020_relaxed.parquet"
AUDIT = OUTDIR / "matrix_audit.csv"

START = pd.Timestamp("2019-04-01 04:00:00", tz="UTC")
END = pd.Timestamp("2021-01-01 00:00:00", tz="UTC")

df = pd.read_parquet(SRC)
df["datetime_utc"] = pd.to_datetime(df["datetime_utc"], utc=True)

df = df[
    (df["datetime_utc"] >= START) &
    (df["datetime_utc"] < END)
].copy()

df = df.sort_values("datetime_utc").reset_index(drop=True)

df["target_pm25"] = df["pm25_regional_median"]

cols_first = [
    "datetime_utc",
    "target_pm25",
    "pm25_regional_median",
    "pm25_regional_mean",
    "pm25_regional_p25",
    "pm25_regional_p75",
    "pm25_regional_iqr",
    "pm25_regional_min",
    "pm25_regional_max",
    "pm25_regional_std",
    "n_stations_total",
    "n_stations_valid",
    "station_coverage",
    "pm25_count_valid",
    "stations_valid_list",
]

cols = [c for c in cols_first if c in df.columns] + [c for c in df.columns if c not in cols_first]
df = df[cols]

df.to_parquet(OUT, index=False)

audit = pd.DataFrame([{
    "source": str(SRC),
    "output": str(OUT),
    "start": df["datetime_utc"].min(),
    "end": df["datetime_utc"].max(),
    "rows": len(df),
    "target_non_null": int(df["target_pm25"].notna().sum()),
    "target_missing": int(df["target_pm25"].isna().sum()),
    "target_p50": df["target_pm25"].median(),
    "target_p95": df["target_pm25"].quantile(0.95),
    "target_max": df["target_pm25"].max(),
    "median_n_stations_valid": df["n_stations_valid"].median(),
    "median_station_coverage": df["station_coverage"].median(),
    "period_rule": "2019-04-01 04:00 UTC <= datetime_utc < 2021-01-01 00:00 UTC",
    "excluded": "2021 excluded from baseline because PM2.5 signal is flattened",
}])

audit.to_csv(AUDIT, index=False)

print("Wrote:", OUT)
print("Shape:", df.shape)
print("Time:", df["datetime_utc"].min(), "->", df["datetime_utc"].max())
print("Target non-null:", df["target_pm25"].notna().sum())
print("Target missing:", df["target_pm25"].isna().sum())
print("Wrote:", AUDIT)
print(audit.to_string(index=False))
