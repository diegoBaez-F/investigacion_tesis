"""AOD MODIS (Terra y Aqua) a menos de 50 km de Asuncion, cada pasada diurna 2019-04 a 2020-12."""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
import numpy as np, pandas as pd
from pyhdf.SD import SD,SDC
from concurrent.futures import ProcessPoolExecutor
N=Path(__file__).resolve().parents[1]; B=Path.home()/'tesis/data/modis/aod/raw'
def lee(f):
    p=f.name.split('.')
    try:
        s=SD(str(f),SDC.READ); la=s.select('Latitude')[:]
        if la.max()<-25 or la.min()>-25.6: return None
        lo=s.select('Longitude')[:]; k=np.hypot((la+25.29)*111.2,(lo+57.63)*100.5)<50
        if k.sum()<10: return None
        v=s.select('AOD_550_Dark_Target_Deep_Blue_Combined'); a=v[:][k]*v.attributes()['scale_factor']; q=s.select('AOD_550_Dark_Target_Deep_Blue_Combined_QA_Flag')[:][k]; b=a[(q==3)&(a>-.06)]
        return p[0][:3],pd.Timestamp(int(p[1][1:5]),1,1)+pd.Timedelta(days=int(p[1][5:])-1,hours=int(p[2][:2]),minutes=int(p[2][2:])),int(k.sum()),len(b),float(np.median(b)) if len(b) else np.nan
    except Exception as e: return f.name+str(e)
if __name__=='__main__':
    y=sys.argv[1]; fs=[f for m,hh in(('MOD04_L2',('12','13','14','15')),('MYD04_L2',('16','17','18','19'))) for f in (B/m/y).glob('*/*.hdf') if f.name.split('.')[2][:2] in hh]; print(y,len(fs),flush=True)
    with ProcessPoolExecutor(12) as e: r=list(e.map(lee,fs,chunksize=64))
    x=[a for a in r if isinstance(a,str)]; print('errores',len(x),x[:3]); d=pd.DataFrame([a for a in r if isinstance(a,tuple)],columns='sat utc px n aod'.split()).sort_values('utc'); d.to_csv(N/f'salidas/aod_{y}.csv',index=False); print(len(d),(d.n>=10).sum())
