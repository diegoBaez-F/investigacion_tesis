"""Tabla comparativa E01-E15: una fila por episodio, mismas definiciones. Solo lectura de productos existentes."""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
import numpy as np, pandas as pd
H=Path.home(); OUT=Path(__file__).resolve().parent; TZ='America/Asuncion'
EM=H/'entrega_meteo_E01_E15'; E3=H/'estructura_3d_E01_E15_20261228/salidas'; CD=H/'ciclo_diario_E01_E15_20261228'
EPS=[f'E{i:02d}' for i in range(1,16)]; R=8; SEC=['N','NE','E','SE','S','SO','O','NO']
o=pd.read_csv(H/'tesis/data/meteostat_2019_2020/estaciones/86218_2019_2020.csv.gz',parse_dates=['time']).set_index('time')
assert o.index.is_unique
o['wspd']/=3.6; o.loc[o.wspd.eq(0),'wdir']=np.nan
gir=pd.read_csv(E3/'giros_sur_E01_E15.tsv',sep='\t')
# PM2,5: >=6 lecturas por hora; nucleo = mediana de estaciones 2-10 con >=5
p=pd.read_csv(CD/'datos/pares_estacion_E01_E15.csv',parse_dates=['utc_h']); p=p[p.n_lect>=6]
nu=p[p.station_id.between(2,10)].groupby(['episodio','utc_h']).agg(n=('obs','count'),obs=('obs','median'),sim=('sim','median')).query('n>=5').reset_index()
ce=p[p.station_id==11][['episodio','utc_h','obs','sim']]
ref=pd.read_csv(CD/'datos/series_emparejadas.csv',parse_dates=['utc_h'])
for d,a in ((nu,'nucleo'),(ce,'11')):
    s=ref[ref.ambito.astype(str)==a]; c=d.merge(s,on=['episodio','utc_h'],suffixes=('','_p'))
    print(a,'horas',len(d),len(s),len(c),'dif max obs',(c.obs-c.obs_p).abs().max(),'sim',(c.sim-c.sim_p).abs().max())
    assert len(d)==len(s)==len(c) and np.allclose(c.obs,c.obs_p,atol=2e-3) and np.allclose(c.sim,c.sim_p,atol=2e-3)
def pred(d,v):
    d=d[v>=1.5].dropna(); f=(((d+22.5)%360)//45).astype(int).value_counts()
    return SEC[f.index[0]],100*f.iloc[0]/len(d)
filas=[]; giros_det=[]
for ep in EPS:
    m=pd.read_csv(EM/ep/'serie_horaria_asuncion.csv'); m.index=pd.to_datetime(m.hora_utc,utc=True); assert m.index.is_unique
    x=m.join(o[['temp','rhum','pres','wspd','wdir']]); loc=x.index.tz_convert(TZ)
    f=dict(episodio=ep,inicio_local=loc[0].strftime('%Y-%m-%d %H:%M'),fin_local=loc[-1].strftime('%Y-%m-%d %H:%M'),horas_wrf=len(x))
    for nom,co,cs in (('T','temp','temperatura_wrf_c'),('HR','rhum','hr_wrf_pct'),('P','pres','pnm_wrf_hpa'),('V','wspd','rapidez_wrf_ms')):
        k=x[[co,cs]].dropna(); f['n_'+nom]=len(k); f[nom+'_media_obs']=k[co].mean(); f[nom+'_media_sim']=k[cs].mean()
        if nom=='T': f['T_max_obs']=k[co].max(); f['T_max_sim']=k[cs].max()
        if nom=='V': f['calma_h_dia_obs']=24*(k[co]<1.5).mean(); f['calma_h_dia_sim']=24*(k[cs]<1.5).mean()
    k=x.dropna(subset=['wdir','wspd']); f['n_dir']=len(k)
    f['dir_obs'],f['dir_obs_pct']=pred(k.wdir,k.wspd); f['dir_sim'],f['dir_sim_pct']=pred(k.direccion_wrf_deg,k.rapidez_wrf_ms)
    g=gir[gir.episodio==ep]; fr=g[g.cumple_frente=='sí']; ne=g.detalle.str.startswith('no evaluable')
    f['frentes_sur']=len(fr); f['frentes_inicio_local']='; '.join(f'{a} ({h} h)' for a,h in zip(fr.inicio_local,fr.duracion_h)) or 'ninguno'
    f['giros_no_cumplen']=int(((g.cumple_frente!='sí')&~ne).sum()); f['giros_no_evaluables']=int(ne.sum())
    d=pd.read_csv(EM/ep/'tabla_diaria_asuncion.csv'); q=d.max_rapidez_bajo_1500m_03local_ms.dropna(); j=q[q>=12]
    f['chorro_noches']=len(j); f['chorro_evaluadas']=len(q); f['chorro_media_ms']=j.mean(); f['max_bajo_1500m_media_todas_ms']=q.mean()
    c=pd.read_csv(E3/ep/'serie_columna_asuncion.tsv',sep='\t'); c['u']=pd.to_datetime(c.hora_utc,utc=True); h=c.u.dt.tz_convert(TZ).dt.hour
    i3=c.tiene_inversion[h==3].dropna(); no=c.tiene_inversion[(h>=19)|(h<=6)].dropna()
    f['inversion_03h_noches']=int(i3.sum()); f['inversion_evaluadas']=len(i3); f['inversion_pct_horas_19_06']=100*no.mean()
    for a,t in (('nucleo',nu),('cerrito',ce)):
        k=t[t.episodio==ep]
        f.update({f'pm_{a}_n':len(k),f'pm_{a}_media_obs':k.obs.mean(),f'pm_{a}_media_sim':k.sim.mean(),f'pm_{a}_max_obs':k.obs.max(),f'pm_{a}_max_sim':k.sim.max(),f'pm_{a}_r':k.obs.corr(k.sim),f'pm_{a}_rho':k.obs.rank().corr(k.sim.rank())})
    z=c[c.u>=c.u.iloc[0]+pd.Timedelta(hours=24)]; col=['masa_0_1km_mg_m2','masa_1_2.5km_mg_m2','masa_2.5_4km_mg_m2']
    s=z.pm25_superficie_ug_m3; f['columna_horas']=int(z[col].notna().all(axis=1).sum()); f['columna_horas_previstas']=len(z)
    for a,b in zip(('masa_0_1','masa_1_2_5','masa_2_5_4'),col): f[a+'_media']=z[b].mean()
    f['pm_sup_celda_max_sim']=s.max(); f['pm_sup_celda_max_hora']=z.hora_local[s.idxmax()]
    filas.append(f)
t=pd.DataFrame(filas)
dec={c:(3 if c.endswith(('_r','_rho')) else 1 if c.endswith('pct') or 'pct_horas' in c or c.startswith(('T_','HR_','P_','calma')) else 2) for c in t.columns if t[c].dtype.kind=='f'}
for c,n in dec.items(): t[c]=t[c].map(lambda v:'NA' if pd.isna(v) else f'{v:.{n}f}')
t.to_csv(OUT/'tabla_comparativa_E01_E15.csv',index=False,na_rep='NA')
# --- cotejos
e=pd.read_csv(CD/'salidas/01_estadisticos_E01_E15.tsv',sep='\t'); print(e.columns.tolist()); print(e.head(2).to_string())
for ep in ('E10','E11','E12','E13','E14','E15'):
    r='E10_E12' if ep<'E13' else 'E13_E15'; b=pd.read_csv(H/f'recorrido_{r}_20261231/tablas/omm86218_sesgos.tsv',sep='\t').query('ep==@ep').set_index('var')
    q=t[t.episodio==ep].iloc[0]
    print(ep,[(v,int(q['n_'+v])-int(b.n[v]),round(float(q[v+'_media_sim'])-float(q[v+'_media_obs'])-b.sesgo[v],2)) for v in ('T','HR','P','V')])
rs=pd.read_csv(E3/'resumen_E01_E15.tsv',sep='\t')
for a,b in zip(rs.itertuples(),t.itertuples()):
    print(a.episodio,'max celda resumen',a.pm25_max_sup_ug_m3,a.hora_pm25_max_sup,'| tabla',b.pm_sup_celda_max_sim,b.pm_sup_celda_max_hora,'| frentes',a.frentes_sur_cumple,b.frentes_sur)
# OMM incluida en las entregas E01-E10 frente al archivo
for ep in EPS[:10]:
    m=pd.read_csv(EM/ep/'serie_horaria_asuncion.csv'); m.index=pd.to_datetime(m.hora_utc,utc=True); m=m.join(o)
    print(ep,[(len(m[a].dropna()),len(m[b].dropna()),round((m[a]-m[b]).abs().max(),3)) for a,b in (('temperatura_86218_c','temp'),('hr_86218_pct','rhum'),('pnm_86218_hpa','pres'),('rapidez_86218_ms','wspd'))])
