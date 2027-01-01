"""5 minutos alrededor de los picos: mediana de estaciones 2-10, PM1/PM2,5, PM2,5/PM10, humedad del sensor; llegada por estacion. Y serie OMM + simulado."""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
import numpy as np, pandas as pd
R=Path(__file__).resolve().parents[1]; H=Path.home(); d=pd.read_csv(R/'salidas/fiuna_5min_E02.csv',parse_dates=['local']); d['t']=d.local.dt.floor('10min')
u=d[d.est.between(2,10)].assign(r1=lambda x:x.pm1/x.pm25,r10=lambda x:x.pm25/x.pm10)
g=u.groupby([u.local.dt.floor('h')]).agg(pm=('pm25','median'),r1=('r1','median'),r10=('r10','median'),pm10=('pm10','median'),hum=('hum','median'),pres=('pres','median'),temp=('temp','median')).round(2)
m=pd.read_csv(H/'tesis/data/meteostat_2019_2020/estaciones/86218_2019_2020.csv.gz',parse_dates=['time']); m['local']=(m.time-pd.Timedelta(hours=4)).dt.tz_localize(None); m=m.set_index('local')[['temp','rhum','prcp','wspd','wdir','wpgt','pres','coco']]; m['wspd']=(m.wspd/3.6).round(1)
s=pd.read_csv(H/'entrega_meteo_E01_E15/E02/serie_horaria_asuncion.csv'); s['local']=(pd.to_datetime(s.hora_utc,utc=True)-pd.Timedelta(hours=4)).dt.tz_localize(None); s=s.set_index('local')[['rapidez_centro_wrf_ms','direccion_centro_wrf_deg','capa_limite_centro_wrf_m','capa_limite_era5_m','pm25_chimere_centro_ug_m3']]; s.columns=['V_s','D_s','CL_s','CL_era','PM_s']
x=g.join(m.rename(columns=dict(temp='To',pres='P_omm')),how='left').join(s.round(1)); x.to_csv(R/'salidas/cronologia_horaria.csv'); pd.set_option('display.width',260)
for a,b in(('2019-08-22 08','2019-08-22 23'),('2019-08-23 00','2019-08-23 09'),('2019-08-23 17','2019-08-24 03'),('2019-08-25 18','2019-08-27 09')): print(x[a:b].to_string())
v=u.pivot_table(index='t',columns='est',values='pm25').join(d[d.est==11].groupby('t').pm25.mean().rename(11))
print(v['2019-08-23 00:00':'2019-08-23 08:00'].round(0).iloc[::2].to_string()); print(v['2019-08-26 06:00':'2019-08-26 14:00'].round(0).iloc[::2].to_string())
c=d[d.est==11].assign(r1=lambda x:x.pm1/x.pm25,r10=lambda x:x.pm25/x.pm10).groupby(d.local.dt.floor('h'))[['pm25','r1','r10','hum','temp','pm10']].mean().round(2)
for a,b in(('2019-08-22 12','2019-08-22 18'),('2019-08-23 00','2019-08-23 09'),('2019-08-26 06','2019-08-27 08')): print(c[a:b].to_string())
