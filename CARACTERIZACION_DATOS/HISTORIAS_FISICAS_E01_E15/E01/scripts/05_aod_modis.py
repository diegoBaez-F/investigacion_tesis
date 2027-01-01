"""AOD 550 nm MODIS coleccion 6.1 (MOD04/MYD04 L2 locales): alrededor de Asuncion y mapa regional por dia."""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
import numpy as np, pandas as pd
from pyhdf.SD import SD,SDC
from concurrent.futures import ProcessPoolExecutor
R=Path(__file__).resolve().parents[1]; B=Path.home()/'tesis/data/modis/aod/raw'
def lee(f):
    p=f.name.split('.'); hh=int(p[2][:2])
    if not 12<=hh<=20: return None
    try:
        s=SD(str(f),SDC.READ); la=s.select('Latitude')[:]; lo=s.select('Longitude')[:]
        k=(la>-33)&(la<-14)&(lo>-66)&(lo<-46)
        if k.sum()<50: return None
        v=s.select('AOD_550_Dark_Target_Deep_Blue_Combined'); a=v[:]*v.attributes()['scale_factor']; q=s.select('AOD_550_Dark_Target_Deep_Blue_Combined_QA_Flag')[:]
        return pd.DataFrame(dict(sat=p[0][:3],utc=pd.Timestamp(2019,1,1)+pd.Timedelta(days=int(p[1][5:])-1,hours=hh,minutes=int(p[2][2:])),lat=la[k],lon=lo[k],aod=np.where(a[k]<-.06,np.nan,a[k]),qa=q[k]))
    except Exception as e: return str(e)+f.name
if __name__=='__main__':
    fs=[f for d in range(199,207) for m in('MOD04_L2','MYD04_L2') for f in (B/m/'2019'/f'{d}').glob('*.hdf')]
    with ProcessPoolExecutor(16) as e: r=list(e.map(lee,fs,chunksize=8))
    print([x for x in r if isinstance(x,str)][:3]); d=pd.concat([x for x in r if isinstance(x,pd.DataFrame)]); d['local']=d.utc-pd.Timedelta(hours=4); d.to_csv(R/"salidas/aod_modis_region.csv.gz",index=False)
    d['km']=np.hypot((d.lat+25.29)*111.2,(d.lon+57.63)*111.2*np.cos(np.radians(25.29))); c=d[d.km<50]; print(c.groupby(['local','sat']).agg(px=('aod','size'),validos=('aod','count'),qa3=('qa',lambda x:(x==3).sum()),mediana=('aod','median'),mx=('aod','max')).round(3).to_string())
