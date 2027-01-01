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
# --- OMM 86218
o=pd.read_csv(H/'tesis/data/meteostat_2019_2020/estaciones/86218_2019_2020.csv.gz',parse_dates=['time']).set_index('time')
o['wspd']/=3.6; hrs=[]; dias=[]; ses=[]
circ=lambda a,b:(a-b+180)%360-180
for ep in EP:
    m=pd.read_csv(H/f'entrega_meteo_E01_E15/{ep}/serie_horaria_asuncion.csv'); m.index=pd.to_datetime(m.hora_utc,utc=True)
    x=m[['temperatura_wrf_c','hr_wrf_pct','pnm_wrf_hpa','rapidez_wrf_ms','direccion_wrf_deg','u_wrf_ms','v_wrf_ms','capa_limite_centro_wrf_m']].join(o[['temp','rhum','pres','wspd','wdir']])
    x.columns=['T_s','HR_s','P_s','V_s','D_s','u','v','CL_s','T_o','HR_o','P_o','V_o','D_o']; x.loc[x.V_o.eq(0),'D_o']=np.nan
    x.insert(0,'local',x.index.tz_convert(TZ).strftime('%Y-%m-%d %H:%M')); x.insert(0,'ep',ep); hrs.append(x)
    x['dia']=x.local.str[:10]
    for dia,q in x.groupby('dia'):
        f=dict(ep=ep,dia=dia)
        for c in ('T','HR','P','V'):
            k=q[[c+'_o',c+'_s']].dropna(); f['n_'+c]=len(k)
            f.update({c+'o_med':k[c+'_o'].mean(),c+'s_med':k[c+'_s'].mean(),c+'o_min':k[c+'_o'].min(),c+'s_min':k[c+'_s'].min(),c+'o_max':k[c+'_o'].max(),c+'s_max':k[c+'_s'].max()})
        k=q.dropna(subset=['D_o']); uo=-np.sin(np.deg2rad(k.D_o))*k.V_o; vo=-np.cos(np.deg2rad(k.D_o))*k.V_o
        f['Do_vec']=np.degrees(np.arctan2(-uo.mean(),-vo.mean()))%360; f['Ds_vec']=np.degrees(np.arctan2(-q.u.mean(),-q.v.mean()))%360; f['n_D']=len(k)
        f['calma_o']=int((q.V_o<1.5).sum()); f['calma_s']=int((q.V_s<1.5).sum()); dias.append(f)
    for c in ('T','HR','P','V'):
        k=x[[c+'_o',c+'_s']].dropna(); e=k[c+'_s']-k[c+'_o']; ses.append(dict(ep=ep,var=c,n=len(k),sesgo=e.mean(),mae=e.abs().mean(),rmse=(e**2).mean()**.5,r=k.corr().iloc[0,1]))
    k=x.dropna(subset=['D_o']); e=circ(k.D_s,k.D_o); ses.append(dict(ep=ep,var='D',n=len(k),sesgo=np.degrees(np.arctan2(np.sin(np.deg2rad(e)).mean(),np.cos(np.deg2rad(e)).mean())),mae=e.abs().mean(),rmse=(e**2).mean()**.5))
pd.concat(hrs).round(2).to_csv(OUT/'omm86218_horaria.tsv',sep='\t',index_label='hora_utc')
pd.DataFrame(dias).round(1).to_csv(OUT/'omm86218_diaria.tsv',sep='\t',index=False); pd.DataFrame(ses).round(2).to_csv(OUT/'omm86218_sesgos.tsv',sep='\t',index=False)
# --- PM2,5
p=pd.read_csv(H/'ciclo_diario_E01_E15_20261228/datos/pares_estacion_E01_E15.csv',parse_dates=['utc_h']); p=p[p.episodio.isin(EP)&(p.n_lect>=6)].copy()
nu=p[p.station_id.between(2,10)].groupby(['episodio','utc_h']).agg(n=('obs','count'),obs=('obs','median'),sim=('sim','median')); nu=nu[nu.n>=5].reset_index(); nu['station_id']=0
s=pd.read_csv(H/'ciclo_diario_E01_E15_20261228/datos/series_emparejadas.csv',parse_dates=['utc_h']); s=s[(s.ambito=='nucleo')&s.episodio.isin(EP)]
c=nu.merge(s,on=['episodio','utc_h'],suffixes=('','_p')); assert len(c)==len(nu)==len(s) and np.allclose(c.obs,c.obs_p,atol=2e-3) and np.allclose(c.sim,c.sim_p,atol=2e-3)
a=pd.concat([p,nu]); a['local']=a.utc_h.dt.tz_convert(TZ); a['dia']=a.local.dt.strftime('%Y-%m-%d'); a['hora']=a.local.dt.hour
rr=[]
for (e,dia,st),q in a.groupby(['episodio','dia','station_id']):
    io,im=q.obs.idxmax(),q.sim.idxmax(); q=q.reset_index(drop=True); io,im=q.obs.idxmax(),q.sim.idxmax()
    rr.append(dict(ep=e,dia=dia,est=st,n=len(q),obs_med=q.obs.mean(),sim_med=q.sim.mean(),obs_max=q.obs[io],h_obs=q.hora[io],sim_max=q.sim[im],h_sim=q.hora[im]))
pd.DataFrame(rr).round(1).to_csv(OUT/'pm25_diaria_estacion.tsv',sep='\t',index=False)
a.assign(local=a.local.dt.strftime('%Y-%m-%d %H:%M'))[['episodio','local','station_id','n_lect','obs','sim']].round(2).to_csv(OUT/'pm25_horaria_estacion.tsv',sep='\t',index=False)
# valores aislados: obs>=40, >=3 veces la mediana de las demás estaciones 2-10 a esa hora
piv=p[p.station_id!=0].pivot_table(index='utc_h',columns='station_id',values='obs'); al=[]
FI=H/'pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_intermedio_propio_v1/D'
if not (FI/'Estacion1.parquet').exists(): FI=next(FI.rglob('Estacion1.parquet')).parent
crudo={i:pd.read_parquet(FI/f'Estacion{i}.parquet',columns=['utc','pm25']) for i in piv.columns}
for st in piv:
    ot=piv[[k for k in range(2,11) if k!=st and k in piv]].median(axis=1)
    for t in piv.index[(piv[st]>=40)&(piv[st]>=3*ot)]:
        q=crudo[st]; q=pd.to_numeric(q[(q.utc>=t)&(q.utc<t+pd.Timedelta(hours=1))].pm25,errors='coerce').dropna(); h=pd.Timedelta(hours=1)
        al.append(dict(local=t.tz_convert(TZ).strftime('%Y-%m-%d %H:%M'),est=st,obs=piv.at[t,st],previa=piv[st].get(t-h),siguiente=piv[st].get(t+h),mediana_otras=ot[t],n=len(q),min5=q.min(),mediana5=q.median(),max5=q.max()))
pd.DataFrame(al).sort_values(['est','local']).round(1).to_csv(OUT/'valores_aislados.tsv',sep='\t',index=False)
