from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(".")
CURATED = ROOT / "03_data_curated"
OUTDIR = ROOT / "04_features" / "temporal"
OUTDIR.mkdir(parents=True, exist_ok=True)

def build_regional(
    input_path: Path,
    output_path: Path,
    network_name: str,
    pm_col: str = "pm25_median",
    valid_col: str = "is_valid_pm25_hour",
    extra_invalid_col: str | None = None,
):
    print(f"\n=== {network_name} ===")
    print(f"input: {input_path}")

    df = pd.read_parquet(input_path)
    df["datetime_utc"] = pd.to_datetime(df["datetime_utc"], utc=True)

    required = {"station_id", "datetime_utc", pm_col, valid_col}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns in {input_path}: {missing}")

    # Base validity
    mask = df[valid_col].fillna(False).astype(bool)
    mask &= df[pm_col].notna()
    mask &= df[pm_col] >= 0

    # Optional: MADES negative flag
    if extra_invalid_col and extra_invalid_col in df.columns:
        mask &= ~df[extra_invalid_col].fillna(False).astype(bool)

    df_valid = df.loc[mask, ["station_id", "datetime_utc", pm_col]].copy()
    df_valid = df_valid.rename(columns={pm_col: "pm25"})

    # Total stations observed per hour before validity filter
    total_by_hour = (
        df.groupby("datetime_utc")["station_id"]
        .nunique()
        .rename("n_stations_total")
    )

    g = df_valid.groupby("datetime_utc")["pm25"]

    stations_valid = (
        df_valid.groupby("datetime_utc")["station_id"]
        .apply(lambda s: ",".join(sorted(map(str, s.unique()))))
        .rename("stations_valid_list")
    )

    out = pd.DataFrame({
        "pm25_regional_mean": g.mean(),
        "pm25_regional_median": g.median(),
        "pm25_regional_p25": g.quantile(0.25),
        "pm25_regional_p75": g.quantile(0.75),
        "pm25_regional_min": g.min(),
        "pm25_regional_max": g.max(),
        "pm25_regional_std": g.std(),
        "n_stations_valid": df_valid.groupby("datetime_utc")["station_id"].nunique(),
        "pm25_count_valid": g.count(),
    }).reset_index()

    out["pm25_regional_iqr"] = (
        out["pm25_regional_p75"] - out["pm25_regional_p25"]
    )

    out = out.merge(total_by_hour.reset_index(), on="datetime_utc", how="left")
    out = out.merge(stations_valid.reset_index(), on="datetime_utc", how="left")
    out["station_coverage"] = out["n_stations_valid"] / out["n_stations_total"]
    out["network"] = network_name

    # Ordenar columnas
    cols = [
        "network",
        "datetime_utc",
        "pm25_regional_mean",
        "pm25_regional_median",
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
    out = out[cols].sort_values("datetime_utc").reset_index(drop=True)

    out.to_parquet(output_path, index=False)

    print(f"output: {output_path}")
    print(f"shape: {out.shape}")
    print(f"time: {out.datetime_utc.min()} -> {out.datetime_utc.max()}")
    print(f"median n_stations_valid: {out.n_stations_valid.median()}")
    print(f"median coverage: {out.station_coverage.median():.3f}")
    print(f"pm25 median stats:")
    print(out["pm25_regional_median"].describe(percentiles=[0.5, 0.9, 0.95, 0.99]))

    return out

fiuna = build_regional(
    input_path=CURATED / "pm25_hourly_relaxed.parquet",
    output_path=OUTDIR / "fiuna_pm25_regional_hourly_relaxed.parquet",
    network_name="fiuna_lowcost",
    pm_col="pm25_median",
    valid_col="is_valid_pm25_hour",
)


print("\n=== relaxed FIUNA only ===")
print(fiuna.head())
print(fiuna.tail())
