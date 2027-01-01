"""Fuegos VIIRS/MODIS a <=50 km de cada retrotrayectoria, detectados entre 6 h antes y 3 h despues del paso, con altura del paso."""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
import numpy as np, pandas as pd
R=Path(__file__).resolve().parents[1]; f=pd.read_csv(R/'salidas/fuegos_region.csv',parse_dates=['utc']); T=[];o=[]
for d in sorted((R/'hysplit').iterdir()):
    L=(d/'tdump').read_text().split('\n'); i=next(k for k,l in enumerate(L) if 'PRESSURE' in l)
    for l in L[i+1:]:
        p=l.split()
        if p: T.append((d.name,int(p[0]),pd.Timestamp(2000+int(p[2]),int(p[3]),int(p[4]),int(p[5])),float(p[8]),float(p[9]),float(p[10]),float(p[11])))
t=pd.DataFrame(T,columns='caso tr utc edad lat lon alt'.split()); t['llegada_m']=t.tr.map({1:100,2:500,3:1000,4:1500}); t.to_csv(R/'salidas/retrotrayectorias.csv',index=False)
for (c,h),g in t.groupby(['caso','llegada_m']):
    S=set(); fr=[]
    for r in g.itertuples():
        k=f[(f.utc>=r.utc-pd.Timedelta(hours=6))&(f.utc<=r.utc+pd.Timedelta(hours=3))]; k=k[np.hypot((k.latitude-r.lat)*111.2,(k.longitude-r.lon)*111.2*np.cos(np.radians(r.lat)))<=50]
        for x in k.itertuples():
            if x.Index not in S: S.add(x.Index); fr.append((r.edad,r.alt,x.frp,x.latitude,x.longitude))
    z=pd.DataFrame(fr,columns='edad alt frp lat lon'.split())
    for a,b in((0,-12),(-12,-24),(-24,-48),(-48,-72)):
        w=z[(z.edad<=a)&(z.edad>b)]; 
        o.append(dict(caso=c,llegada_m=h,tramo=f'{-a}-{-b}h',n=len(w),frp=w.frp.sum(),alt_med=w.alt.median(),lat=w.lat.median(),lon=w.lon.median()))
o=pd.DataFrame(o).round(1); o.to_csv(R/'salidas/fuegos_en_trayectorias.csv',index=False); pd.set_option('display.width',200); print(o[o.n>0].to_string(index=False))
