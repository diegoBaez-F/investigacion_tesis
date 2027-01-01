"""Humo horario por region de origen y edad, con las salidas del paso 4 (solo lectura)."""
import sys, datetime as dt; sys.dont_write_bytecode=True
from pathlib import Path
import multiprocessing as mp, numpy as np, pandas as pd, eccodes as ec, shapefile
from shapely.geometry import shape, Point
from shapely.prepared import prep
H=Path.home(); sys.path.insert(0,str(H/'paso4_humo_serie_20261227/scripts')); import serie as S, cdump
N=Path(__file__).resolve().parents[1]; NE=H/'.local/share/cartopy/shapefiles/natural_earth/cultural'
V={'E01':('2019-07-18','2019-07-25'),'E02':('2019-08-19','2019-08-28'),'E03':('2019-09-05','2019-09-12'),'E04':('2019-09-11','2019-09-19')}
REG=['Paraguay Occidental','Paraguay Oriental','Argentina','Bolivia','Brasil','Otros']
def mascara():
    f=N/'salidas/mascara_regiones.npy'
    if f.exists(): return np.load(f)
    G={}
    for r in shapefile.Reader(str(NE/'ne_10m_admin_0_countries.shp')).iterShapeRecords():
        n=r.record['ADMIN']
        if n in('Paraguay','Argentina','Bolivia','Brazil'): G[n]=prep(shape(r.shape.__geo_interface__))
    ch=[shape(r.shape.__geo_interface__) for r in shapefile.Reader(str(NE/'ne_10m_admin_1_states_provinces.shp')).iterShapeRecords() if r.record['admin']=='Paraguay' and r.record['name'] in('Presidente Hayes','Boquerón','Alto Paraguay')]
    assert len(ch)==3,len(ch); ch=[prep(c) for c in ch]
    M=np.full((265,310),5,'i1')
    for i,y in enumerate(S.PLAT):
        for j,x in enumerate(S.PLON):
            p=Point(x,y)
            if G['Paraguay'].contains(p): M[i,j]=0 if any(c.contains(p) for c in ch) else 1
            elif G['Argentina'].contains(p): M[i,j]=2
            elif G['Bolivia'].contains(p): M[i,j]=3
            elif G['Brazil'].contains(p): M[i,j]=4
    np.save(f,M); return M
W={}
def emision(dias,M):
    A,B=S.reparto(S.PLAT,S.HLAT),S.reparto(S.PLON,S.HLON); L={}
    area=S.R**2*np.radians(.1)*(np.sin(np.radians(S.PLAT+.05))-np.sin(np.radians(S.PLAT-.05)))[:,None]
    for y,m in sorted({(d.year,d.month) for d in dias}):
        with open(S.GFAS.format(y,m),'rb') as f:
            while (g:=ec.codes_grib_new_from_file(f)) is not None:
                c=ec.codes_get(g,'shortName'); d=dt.datetime.strptime(str(ec.codes_get(g,'dataDate')),'%Y%m%d').date()
                if c in('pm2p5fire','apt') and d in dias:
                    v=ec.codes_get_values(g).reshape(265,310); v[v==ec.codes_get(g,'missingValue')]=np.nan; L[d,c]=v
                ec.codes_release(g)
    for d in dias:
        Q=np.nan_to_num(L[d,'pm2p5fire'])*area*3600; a=L[d,'apt']; h=np.clip(np.where(np.isfinite(a),a,0),500,5000)
        W[d]=np.stack([np.stack([A@(Q*(M==r)*np.clip(np.minimum(h,z)-b,0,None)/h)@B.T for b,z in zip(S.BASES,S.NIVELES)]) for r in range(6)])
def uno(t):
    r=np.zeros((6,3))
    for a,_,C in cdump.leer(S.N/'runs'/t.strftime('%Y%m%d%H')/'cdump')[3]:
        k=(t-a).total_seconds()/3600; r[:,0 if k<=24 else 1 if k<=72 else 2]+=(W[a.date()]*C[None]).sum((1,2,3))
    return t,1e9*r
if __name__=='__main__':
    T=[(e,t) for e,(a,b) in V.items() for t in pd.date_range(pd.Timestamp(a)+pd.Timedelta(hours=5),pd.Timestamp(b)+pd.Timedelta(hours=28),freq='h').to_pydatetime()]
    ts=sorted({t for _,t in T}); emision(set(S.dias_necesarios(ts[:192]))|{d for t in ts for d in S.dias_necesarios([t])},mascara())
    with mp.get_context('fork').Pool(24) as p: R=dict(p.map(uno,ts,chunksize=4))
    s=pd.read_csv(S.N/'salidas/humo_horario.csv',index_col=0,parse_dates=True).humo_ugm3; o=[]
    for e,t in T: o.append([e,t,t-dt.timedelta(hours=5),s[t],*R[t].sum(1),*R[t].sum(0)])
    d=pd.DataFrame(o,columns=['episodio','llegada_utc','local','humo']+REG+['0-24 h','24-72 h','72-120 h'])
    print('horas',len(d),'dif max con la serie',(d[REG].sum(axis=1)-d.humo).abs().max(),'nan',d.humo.isna().sum())
    d.to_csv(N/'salidas/humo_por_region.csv',index=False,float_format='%.5f')
