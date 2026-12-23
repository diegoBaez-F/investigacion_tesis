# PM2.5 sustained episodes, 2019–2020

Exploratory PM2.5-only catalog. Fire products, HYSPLIT and external causal information are not used.

Source: `04_features/experiments/exp01_pm25_only/data/matrix_fiuna_pm25_only_2019_2020_relaxed.parquet`; variable: `pm25_regional_median`; timezone: UTC. Observed non-null coverage is 2019-04-01T04:00:00Z through 2020-12-31T23:00:00Z.

Primary detections are uninterrupted (`gap=0`) runs above empirical hourly P75/P80/P85/P90, evaluated at minimum persistence 6/12/24 h. `gap=1` is a fixed sensitivity analysis only. Overlapping primary detections are consolidated deterministically into temporal connected components.

Rolling 6/12/24 h maxima in the catalog are calculated within each consolidated event and require the complete window; therefore 12 h or 24 h values may be missing for shorter events.
