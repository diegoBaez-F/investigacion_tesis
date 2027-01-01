"""TROPOMI: CO total (qa>=0,5) e indice de aerosol (354/388) cerca de Asuncion y en cajas de la region."""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
import numpy as np, pandas as pd, netCDF4 as nc
from concurrent.futures import ProcessPoolExecutor
R=Path(__file__).resolve().parents[1]
C={'Asuncion_50km':(-25.74,-24.84,-58.13,-57.13),'Asuncion_100km':(-26.19,-24.39,-58.63,-56.63),'22-24S_59-57O':(-24,-22,-59,-57),'19-22S_59-57O':(-22,-19,-59,-57),'15-19S_62-58O':(-19,-15,-62,-58),'27-29S_60-57O':(-29,-27,-60,-57)}
def f(p):
    d=nc.Dataset(p); g=d['PRODUCT']; la=g['latitude'][0].filled(np.nan); lo=g['longitude'][0].filled(np.nan); q=g['qa_value'][0]; q=np.ma.filled(q,0.)
    co='L2__CO' in p.name; v=(g['carbonmonoxide_total_column'][0] if co else g['aerosol_index_354_388'][0]); v=np.ma.filled(v.astype(float),np.nan); s=1e3 if co else 1
    o=[]; u=str(g['time_utc'][0][int(np.nanargmin(np.abs(np.nanmean(la,1)+25)))])[:16]
    for n,(a,b,c,e) in C.items():
        k=(la>a)&(la<b)&(lo>c)&(lo<e)
        if k.sum()==0: continue
        w=k&(q>=.5)&np.isfinite(v); w8=k&np.isfinite(v)
        o.append(dict(prod='CO mmol/m2' if co else 'AI',utc=u,caja=n,px=int(k.sum()),validos=int(w.sum()),mediana=np.median(v[w])*s if w.any() else np.nan,p90=np.percentile(v[w],90)*s if w.any() else np.nan))
    return o
with ProcessPoolExecutor(6) as e: r=[x for y in e.map(f,sorted((R/'datos/s5p').glob('*.nc'))) for x in y]
d=pd.DataFrame(r); d.round(3).to_csv(R/'salidas/s5p_cajas.csv',index=False); pd.set_option('display.width',200); print(d.round(2).sort_values(['prod','caja','utc']).to_string(index=False))
