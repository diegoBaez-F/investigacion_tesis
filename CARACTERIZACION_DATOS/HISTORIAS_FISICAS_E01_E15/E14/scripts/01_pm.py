"""PM2,5 observado por estación: 5 minutos y horas (>=6 lecturas) con UTC continuo y hora oficial."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import pandas as pd
from ventana import EP, INICIO_UTC, FIN_UTC, H1, TZ, T_UTC

H = Path.home()
O = Path(__file__).resolve().parents[1] / 'salidas'
F = next((H / 'pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_intermedio_propio_v1/D').rglob('Estacion1.parquet')).parent

partes = []
for i in range(1, 12):
    d = pd.read_parquet(F / f'Estacion{i}.parquet')
    d = d[(d.utc >= INICIO_UTC.tz_localize('UTC')) & (d.utc < (FIN_UTC + H1).tz_localize('UTC'))].copy()
    d['est'] = i
    partes.append(d)

d = pd.concat(partes, ignore_index=True)
for c in ('pm1', 'pm25', 'pm10', 'temp', 'hum', 'pres'):
    d[c] = pd.to_numeric(d[c], errors='coerce')

d['local'] = d.utc.dt.tz_convert(TZ).map(lambda t: t.isoformat())
d['utc_naive'] = d.utc.dt.tz_convert('UTC').dt.tz_localize(None)
d[['utc', 'local', 'est', 'pm1', 'pm25', 'pm10', 'temp', 'hum', 'pres']].to_csv(
    O / f'fiuna_5min_{EP}.csv', index=False
)

d['utc_h'] = d['utc_naive'].dt.floor('h')
h = (
    d.groupby(['est', 'utc_h'])
    .agg(
        n=('pm25', 'count'),
        pm1=('pm1', 'mean'),
        pm25=('pm25', 'mean'),
        pm10=('pm10', 'mean'),
        pmax=('pm25', 'max'),
        pmed=('pm25', 'median'),
        hum=('hum', 'mean'),
        temp=('temp', 'mean'),
    )
    .query('n >= 6')
    .reset_index()
    .rename(columns={'utc_h': 'utc'})
)
h['local'] = h['utc'].dt.tz_localize('UTC').dt.tz_convert(TZ).map(lambda t: t.isoformat())
h = h[['est', 'utc', 'local', 'n', 'pm1', 'pm25', 'pm10', 'pmax', 'pmed', 'hum', 'temp']]
h.to_csv(O / f'pm25_horario_estacion_{EP}.csv', index=False)

v = h.pivot(index='utc', columns='est', values='pm25').reindex(index=T_UTC, columns=range(1, 12))
core_n = v[list(range(2, 11))].count(axis=1)
v['nucleo'] = v[list(range(2, 11))].median(axis=1).where(core_n >= 5)
print('Horas válidas por estación:', {c: int(v[c].notna().sum()) for c in range(1, 12)})
print('Estaciones en núcleo (distribución):', core_n.value_counts().sort_index().to_dict())
print('Núcleo válidas:', int(v['nucleo'].notna().sum()), '/', len(T_UTC), '| sin núcleo:', int(v['nucleo'].isna().sum()))
print('Cerrito válidas:', int(v[11].notna().sum()), '/', len(T_UTC))
if v[11].isna().any():
    falt = v.index[v[11].isna()]
    print('Cerrito ausentes (UTC -> local):', [(str(t), t.tz_localize('UTC').tz_convert(TZ).isoformat()) for t in falt])
