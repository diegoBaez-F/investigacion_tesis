"""5 minutos alrededor de los picos: mediana de estaciones 2-10, PM1/PM2,5, PM2,5/PM10, humedad del sensor; llegada por estacion. Y serie OMM + simulado."""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
import numpy as np, pandas as pd
R=Path(__file__).resolve().parents[1]; H=Path.home(); d=pd.read_csv(R/'salidas/fiuna_5min_E03.csv',parse_dates=['local']); d['t']=d.local.dt.floor('10min')
u=d[d.est.between(2,10)].assign(r1=lambda x:x.pm1/x.pm25,r10=lambda x:x.pm25/x.pm10)
g=u.groupby([u.local.dt.floor('h')]).agg(pm=('pm25','median'),r1=('r1','median'),r10=('r10','median'),pm10=('pm10','median'),hum=('hum','median'),pres=('pres','median'),temp=('temp','median')).round(2)
m=pd.read_csv(H/'tesis/data/meteostat_2019_2020/estaciones/86218_2019_2020.csv.gz',parse_dates=['time']); m['local']=(m.time-pd.Timedelta(hours=4)).dt.tz_localize(None); m=m.set_index('local')[['temp','rhum','prcp','wspd','wdir','wpgt','pres','coco']]; m['wspd']=(m.wspd/3.6).round(1)
s=pd.read_csv(H/'entrega_meteo_E01_E15/E03/serie_horaria_asuncion.csv'); s['local']=(pd.to_datetime(s.hora_utc,utc=True)-pd.Timedelta(hours=4)).dt.tz_localize(None); s=s.set_index('local')[['rapidez_centro_wrf_ms','direccion_centro_wrf_deg','capa_limite_centro_wrf_m','capa_limite_era5_m','pm25_chimere_centro_ug_m3']]; s.columns=['V_s','D_s','CL_s','CL_era','PM_s']
x=g.join(m.rename(columns=dict(temp='To',pres='P_omm')),how='left').join(s.round(1)); x.to_csv(R/'salidas/cronologia_horaria.csv'); pd.set_option('display.width',260)
print(x['2019-09-06 05':'2019-09-06 09'].to_string()); print(x['2019-09-07 17':'2019-09-08 04'].to_string()); print(x['2019-09-09 10':'2019-09-10 12'].to_string())
v=u.pivot_table(index='t',columns='est',values='pm25').join(d[d.est==11].groupby('t').pm25.mean().rename(11)); print(v['2019-09-09 17:00':'2019-09-10 05:00'].round(0).iloc[::2].to_string())
k=d[d.local.between('2019-09-09 17:00','2019-09-09 21:00')&d.est.between(2,10)].groupby('t')[['temp','hum','pres']].median(); print(k.round(1).to_string())
