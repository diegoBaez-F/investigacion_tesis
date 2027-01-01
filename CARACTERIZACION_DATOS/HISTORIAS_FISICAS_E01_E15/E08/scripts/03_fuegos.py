"""Fuegos VIIRS S-NPP y MODIS (FIRMS archivo): por dia y zona; distancia y rumbo a Asuncion."""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
import numpy as np, pandas as pd
from ventana import INICIO_UTC, FIN_UTC, OFFSET, H1
start=INICIO_UTC-120*H1; stop=FIN_UTC+H1
R=Path(__file__).resolve().parents[1]; H=Path.home(); A=(-25.29,-57.63)
v=pd.read_parquet(H/'pm25_ml_experiment/03_data_curated/firms_viirs_snpp_curated.parquet',filters=[('datetime_utc','>=',start.tz_localize('UTC')),('datetime_utc','<',stop.tz_localize('UTC'))])
v=v.assign(sat='VIIRS_SNPP',utc=v.datetime_utc.dt.tz_localize(None))[['sat','utc','latitude','longitude','frp','confidence','type','daynight']]
firms = [f for origin in ('historia_fisica_E01_20261231','historia_fisica_E02_E15_20261231')
         for year in range(start.year,stop.year+1)
         for f in sorted((H/origin/'datos').glob(f'firms_modis_{year}_*.csv'))]
assert all(any(f.name.startswith(f'firms_modis_{year}_') for f in firms) for year in range(start.year,stop.year+1))
m=pd.concat([pd.read_csv(f) for f in firms]); m=m[m.acq_date.between(start.strftime('%Y-%m-%d'),stop.strftime('%Y-%m-%d'))]
m['utc']=pd.to_datetime(m.acq_date+' '+m.acq_time.astype(str).str.zfill(4),format='%Y-%m-%d %H%M'); m['sat']='MODIS_'+m.satellite; m=m[m.utc.between(start,stop,inclusive='left')]
f=pd.concat([v,m[v.columns.intersection(m.columns)]]).query('-33<latitude<-14 and -66<longitude<-46').copy()
print('tipos',f.groupby('sat').type.value_counts().to_dict()); conf = pd.to_numeric(f.confidence, errors='coerce')
f=f[f.type.eq(0) & ((f.sat.eq('VIIRS_SNPP') & f.confidence.isin(['n','h'])) | (f.sat.str.startswith('MODIS') & conf.ge(30)))].copy()
la,lo=np.radians(f.latitude),np.radians(f.longitude); a,b=np.radians(A[0]),np.radians(A[1]); dl=lo-b
f['km']=6371*2*np.arcsin(np.sqrt(np.sin((la-a)/2)**2+np.cos(a)*np.cos(la)*np.sin(dl/2)**2)); f['rumbo']=np.degrees(np.arctan2(np.sin(dl)*np.cos(la),np.cos(a)*np.sin(la)-np.sin(a)*np.cos(la)*np.cos(dl)))%360
f['local']=f.utc-OFFSET; f['dia']=f.local.dt.strftime('%m-%d'); f.round(3).to_csv(R/'salidas/fuegos_region.csv',index=False)
f['zona']=pd.cut(f.km,[0,25,50,100,300,600,3000],labels=['0-25','25-50','50-100','100-300','300-600','>600']); f['fam']=f.sat.str[:5]
pd.set_option('display.width',250)
for s,g in f.groupby('fam'): print(s); print(g.pivot_table(index='dia',columns='zona',values='frp',aggfunc=['count','sum'],observed=False).fillna(0).round(0).astype(int).to_string())
g=f[(f.km<50)&f.utc.between(INICIO_UTC,stop,inclusive='left')].sort_values(['local','km']); print(g[['sat','local','latitude','longitude','frp','km','rumbo']].round(2).to_string(index=False))
