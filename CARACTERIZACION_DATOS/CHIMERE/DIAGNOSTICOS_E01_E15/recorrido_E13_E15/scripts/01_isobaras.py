"""Solo lectura de productos existentes; escribe en tablas/ de esta carpeta."""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
import numpy as np, pandas as pd, netCDF4 as nc
from scipy.ndimage import gaussian_filter, maximum_filter, minimum_filter
from shapefile import Reader
from matplotlib.path import Path as MP
H=Path.home(); OUT=Path(__file__).resolve().parents[1]/'tablas'
W=H/'entrega_meteo_E01_E15/.trabajo'; TZ='America/Asuncion'
g=9.80665; rd=287.05
def smooth(v,m,s):
    ok=(~m)&np.isfinite(v); y=gaussian_filter(np.where(ok,v,0.),s,mode='nearest',truncate=3); w=gaussian_filter(ok.astype(float),s,mode='nearest',truncate=3)
    return np.where(ok,y/np.where(w>0,w,1),np.nan)
r=Reader(str(H/'.local/share/cartopy/shapefiles/natural_earth/cultural/ne_50m_admin_0_countries.shp'),encoding='utf-8')
py=[s.shape for s in r.iterShapeRecords() if 'PRY' in list(s.record)][0]
poly=MP(np.array(py.points))
def dentro(la,lo): return poly.contains_points(np.c_[lo.ravel(),la.ravel()]).reshape(lo.shape)
def extremos(p,la,lo,n):
    o=[]
    for nom,f,s in (('A',maximum_filter,-np.inf),('B',minimum_filter,np.inf)):
        q=np.where(np.isfinite(p),p,s); e=(f(q,size=n)==q)&np.isfinite(p)
        e[:3]=e[-3:]=False; e[:,:3]=e[:,-3:]=False
        o+=[f'{nom}{p[j,i]:.0f}({abs(la[j,i]):.0f}S,{abs(lo[j,i]):.0f}O)' for j,i in zip(*np.where(e))]
    return ' '.join(o)
EP={'E13':('2020-09-02',33),'E14':('2020-10-11',7),'E15':('2020-11-20',7)}
ASU=(-25.29287,-57.59796); filas=[]
for ep,(a,nd) in EP.items():
    with np.load(W/f'{ep}_wrf.npz') as zz: d={k:zz[k] for k in ('mt','maps','lat','lon')}
    for k in range(2*nd):
        t=pd.Timestamp(a)+pd.Timedelta(hours=12*k); loc=t.tz_localize('UTC').tz_convert(TZ).strftime('%d/%m %H:%M')
        F=W/f'fnl_{t:%Y%m%d%H}.npz'; campos=[]
        if F.exists():
            z=np.load(F); la,lo,h,p,T=[z[f'arr_{i}'].astype(float) for i in range(5)]
            campos=[('FNL',la,lo,h,p,T,(30/27.8,30/(27.8*np.cos(np.deg2rad(27.5)))),25)]
        if ep=='E10':
            f=next(Path('/opt/apps/chimere/projects/paraguay_fire_2024/06_wrf/WRF_EPISODIC_2019_2020').glob(f'E10_*/run/wrfout_d01_{t:%Y-%m-%d}_00:00:00'))
            with nc.Dataset(f,'r') as ds:
                tt=[''.join(x) for x in ds['Times'][:].astype(str)]; i=tt.index(f'{t:%Y-%m-%d_%H:%M:%S}')
                t2,q,ps,h=[np.asarray(ds[c][i],float) for c in ('T2','Q2','PSFC','HGT')]
            p=ps/100*np.exp(g*h/(rd*(t2*(1+.61*q)+.5*.0065*h))); T=t2-273.15
        else:
            assert str(d['mt'][k])[:13]==f'{t:%Y-%m-%d %H}',d['mt'][k]; h,p,T=[d['maps'][k][i].astype(float) for i in range(3)]
        campos.append(('WRF',d['lat'],d['lon'],h,p,T,(30/9,30/9),45))
        for n,la,lo,h,p,T,s,win in campos:
            m=(h>1500)|~np.isfinite(h); ps_=smooth(p,m,s); D=dentro(la,lo)&np.isfinite(ps_)
            j,i=np.unravel_index(((la-ASU[0])**2+(lo-ASU[1])**2).argmin(),la.shape)
            jm,im=np.unravel_index(np.where(D,ps_,-9e9).argmax(),la.shape); jn,in_=np.unravel_index(np.where(D,ps_,9e9).argmin(),la.shape)
            filas.append(dict(ep=ep,local=loc,fuente=n,p_asu=ps_[j,i],T_asu=T[j,i],py_min=ps_[jn,in_],min_en=f'{-la[jn,in_]:.0f}S {-lo[jn,in_]:.0f}O',py_max=ps_[jm,im],max_en=f'{-la[jm,im]:.0f}S {-lo[jm,im]:.0f}O',extremos=extremos(ps_,la,lo,win)))
pd.DataFrame(filas).round(1).to_csv(OUT/'presion_FNL_WRF_12h.tsv',sep='\t',index=False)
