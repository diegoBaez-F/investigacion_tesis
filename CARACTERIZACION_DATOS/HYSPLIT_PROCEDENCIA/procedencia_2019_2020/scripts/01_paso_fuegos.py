"""Tiempo equivalente que el aire llegado a Asuncion paso, bajo 2000 m, sobre celdas con fuego detectado +-12 h. No lee PM2,5, AOD ni METAR."""
import sys, struct, datetime as dt; sys.dont_write_bytecode=True
from pathlib import Path
import multiprocessing as mp, numpy as np, pandas as pd
H=Path.home(); P=H/'paso4_humo_serie_20261227'; sys.path.insert(0,str(P/'scripts')); import cdump
N=Path(__file__).resolve().parents[1]; T0=pd.Timestamp('2019-03-24'); NH=int((pd.Timestamp('2021-01-01')-T0)/pd.Timedelta(hours=1))
NIV=[100,500,1000,2000,3000,5000]; LAT=-40+.5*np.arange(91); LON=-80+.5*np.arange(91); VOL=cdump.volumen(LAT,NIV)[:,:,0]
KM=6371*2*np.arcsin(np.sqrt(np.sin(np.radians(LAT[:,None]+25.3)/2)**2+np.cos(np.radians(25.3))*np.cos(np.radians(LAT[:,None]))*np.sin(np.radians(LON[None]+57.63)/2)**2))
def fuegos():
    v=pd.read_parquet(H/'pm25_ml_experiment/03_data_curated/firms_viirs_snpp_curated.parquet',columns=['datetime_utc','latitude','longitude','confidence','type'],filters=[('datetime_utc','>=',pd.Timestamp('2019-01-01',tz='UTC')),('datetime_utc','<',pd.Timestamp('2021-01-01',tz='UTC'))])
    v=v[(v.type==0)&(v.confidence!='l')]; v['utc']=v.datetime_utc.dt.tz_localize(None); L=[v]
    for f in sorted(H.glob('historia_fisica_E0*_20261231/datos/firms_modis_20*.csv')):
        m=pd.read_csv(f); m=m[(m.type==0)&(m.confidence>=30)]; m['utc']=pd.to_datetime(m.acq_date+m.acq_time.astype(str).str.zfill(4),format='%Y-%m-%d%H%M'); L.append(m)
    f=pd.concat([x[['utc','latitude','longitude']] for x in L]); i=np.round((f.latitude+40)/.5).astype(int); j=np.round((f.longitude+80)/.5).astype(int); k=(i>=0)&(i<91)&(j>=0)&(j<91); return f.utc[k],i[k].values,j[k].values
def malla(utc,i,j):
    h=((utc-T0)/pd.Timedelta(hours=1)).values; k=(h>=0)&(h<NH); g=np.zeros((NH+1,91,91),'i4'); np.add.at(g,(h[k].astype(int)+1,i[k],j[k]),1); g=np.cumsum(g,0,dtype='i4')
    a=np.clip(np.arange(NH)-12,0,NH); b=np.clip(np.arange(NH)+13,0,NH); return g[b]-g[a]
def uno(t):
    try: d=open(P/'runs'/t.strftime('%Y%m%d%H')/'cdump','rb').read()
    except OSError: return [t]+[np.nan]*8
    p=0; R=[]
    while p<len(d): n=struct.unpack('>i',d[p:p+4])[0]; R.append((p+4,n)); p+=n+8
    q=2+0
    # cabecera: general, 1 localizacion, malla, niveles, especies
    q=5; o=np.zeros(8)
    while q<len(R):
        a=struct.unpack('>5i',d[R[q][0]:R[q][0]+20]); z=struct.unpack('>5i',d[R[q+1][0]:R[q+1][0]+20]); u=min(dt.datetime(2000+a[0],*a[1:]),dt.datetime(2000+z[0],*z[1:])); h=int((u-T0.to_pydatetime()).total_seconds()//3600)
        for k in range(6):
            s,n=R[q+2+k]; c=struct.unpack('>i',d[s+8:s+12])[0]
            if k>3 or not c: continue
            x=np.frombuffer(d,dtype=[('i','>i2'),('j','>i2'),('c','>f4')],count=c,offset=s+12); i=x['j'].astype(int)-1; j=x['i'].astype(int)-1; m=x['c']*VOL[k,i]; far=KM[i,j]>100; f=G[h,i,j]; g=C[h,i,j]
            o+=[m.sum(),m[far].sum(),m[far&(f>=1)].sum(),m[far&(f>=5)].sum(),m[~far&(f>=1)].sum(),m[far&(g>=1)].sum(),m[far&(g>=5)].sum(),(m*(LAT[i]>-25.3))[far].sum()]
        q+=8
    return [t,*o]
if __name__=='__main__':
    u,i,j=fuegos(); print('detecciones',len(u)); G=malla(u,i,j); w=u.where(u.dt.year!=2019,u+pd.Timedelta(days=366)).where(u.dt.year!=2020,u-pd.Timedelta(days=366)); C=malla(w,i,j)
    ts=list(pd.date_range('2019-03-30','2020-12-31 21:00',freq='h').to_pydatetime())
    if len(sys.argv)>1: ts=ts[::int(sys.argv[1])]
    with mp.get_context('fork').Pool(40) as p: r=p.map(uno,ts,chunksize=8)
    d=pd.DataFrame(r,columns='llegada_utc h_bajo2km h_lejos f1 f5 f1_cerca c1 c5 h_norte'.split()); d.to_csv(N/('salidas/paso_fuegos.csv' if len(sys.argv)<2 else 'salidas/prueba_paso.csv'),index=False,float_format='%.4f')
    print(d.describe(percentiles=[.1,.25,.5,.75,.9]).round(1).to_string()); print(d.groupby(d.llegada_utc.dt.to_period('M'))[['h_lejos','f1','f5','c1','c5']].median().round(1).to_string())
