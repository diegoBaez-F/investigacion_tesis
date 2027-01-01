"""Extrae la capa límite ERA5 curada (celda 25,25° S, 57,50° O) para las 792 h de E13."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import pandas as pd
from ventana import T_UTC, T_LOCAL_ISO

H = Path.home()
O = Path(__file__).resolve().parents[1] / 'salidas'
src = H / 'pm25_ml_experiment/03_data_curated/era5_blh_asu_hourly.parquet'

df = pd.read_parquet(src)
df['utc'] = pd.to_datetime(df['datetime_utc'], utc=True).dt.tz_localize(None)
df = df.set_index('utc').reindex(T_UTC)
assert df['blh_m'].notna().all(), f"Faltan {df['blh_m'].isna().sum()} horas ERA5 BLH"

out = pd.DataFrame({
    'utc': T_UTC,
    'local': T_LOCAL_ISO,
    'capa_limite_era5_m': df['blh_m'].to_numpy(),
    'latitud_deg': df['era5_latitude'].to_numpy(),
    'longitud_deg': df['era5_longitude'].to_numpy(),
    'archivo_era5': df['source_file'].to_numpy(),
})
out.to_csv(O / 'capa_limite_era5_asuncion.csv', index=False, float_format='%.6f')
print('ERA5 BLH extraídas:', len(out), 'celda:', out.latitud_deg.iloc[0], out.longitud_deg.iloc[0],
      'rango:', round(out.capa_limite_era5_m.min(), 2), '-', round(out.capa_limite_era5_m.max(), 2), 'm')
