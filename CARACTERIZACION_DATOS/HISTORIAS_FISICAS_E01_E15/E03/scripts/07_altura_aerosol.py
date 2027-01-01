"""TROPOMI AER_LH v2.4 (RPRO): altura de la capa de aerosol cerca de Asuncion y por franjas de latitud, 9 y 10/09/2019."""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
import numpy as np, pandas as pd, netCDF4 as nc
R=Path(__file__).resolve().parents[1]; o=[]
for f in sorted((R/'datos/s5p').glob('*.nc')):
    d=nc.Dataset(f)['PRODUCT']; la=d['latitude'][0]; lo=d['longitude'][0]; k=(la>-34)&(la<-14)&(lo>-64)&(lo<-52)
    if k.sum()<100: print(f.name[20:52],'sin cobertura'); continue
    g=lambda v: np.ma.filled(d[v][0][k].astype(float),np.nan)
    t=d['time_utc'][0][np.where(k.any(1))[0][len(np.where(k.any(1))[0])//2]]
    a=pd.DataFrame(dict(orb=f.name[52:57],utc=str(t)[:16],lat=la[k],lon=lo[k],h=g('aerosol_mid_height'),p=g('aerosol_mid_pressure')/100,qa=g('qa_value'),prec=g('aerosol_mid_height_precision'))); o.append(a)
a=pd.concat(o); a.dropna(subset=['h']).round(3).to_csv(R/'salidas/altura_aerosol_region.csv.gz',index=False); a['km']=np.hypot((a.lat+25.29)*111.2,(a.lon+57.63)*111.2*.904)
print(a.groupby('utc').qa.describe().round(2).to_string())
for q in (0.,.5):
    b=a[a.h.notna()&(a.qa>q)]; 
    for r in (50,100,150): print('qa>',q,'km<',r,b[b.km<r].groupby('utc').h.describe(percentiles=[.25,.5,.75]).round(0).to_string())
b=a[a.h.notna()&(a.qa>.5)&a.lon.between(-60,-55)]; print(b.groupby(['utc',pd.cut(b.lat,range(-34,-13,2))],observed=False).h.agg(['count','median']).round(0).unstack(0).iloc[::-1].to_string())
