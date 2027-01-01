"""PM2,5 observado por estacion en E08: horas (>=6 lecturas) y 5 minutos alrededor del pico."""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
import pandas as pd
from ventana import INICIO_UTC, FIN_UTC, H1, OFFSET
H=Path.home(); O=Path(__file__).resolve().parents[1]/'salidas'
F=next((H/'pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_intermedio_propio_v1/D').rglob('Estacion1.parquet')).parent
a=[]
for i in range(1,12):
    d=pd.read_parquet(F/f'Estacion{i}.parquet'); d=d[(d.utc>=INICIO_UTC.tz_localize('UTC'))&(d.utc<(FIN_UTC+H1).tz_localize('UTC'))].copy(); d['est']=i; a.append(d)
d=pd.concat(a); 
for c in ('pm1','pm25','pm10','temp','hum','pres'): d[c]=pd.to_numeric(d[c],errors='coerce')
d['local']=(d.utc-OFFSET).dt.tz_localize(None); d[['utc','local','est','pm1','pm25','pm10','temp','hum','pres']].to_csv(O/'fiuna_5min_E08.csv',index=False)
h=d.groupby(['est',d.local.dt.floor('h')]).agg(n=('pm25','count'),pm1=('pm1','mean'),pm25=('pm25','mean'),pm10=('pm10','mean'),pmax=('pm25','max'),pmed=('pm25','median'),hum=('hum','mean'),temp=('temp','mean')).query('n>=6')
h.to_csv(O/'pm25_horario_estacion_E08.csv')
v=h.pm25.unstack('est'); v['nucleo']=v[list(range(2,11))].median(axis=1).where(v[list(range(2,11))].count(axis=1)>=5)
pd.set_option('display.width',250); print(v.round(0).to_string())
