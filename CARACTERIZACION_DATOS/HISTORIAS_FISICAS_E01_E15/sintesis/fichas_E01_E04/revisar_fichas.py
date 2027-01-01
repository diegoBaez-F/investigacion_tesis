"""Coteja las tablas de las fichas E01-E04 con las series y calcula nucleo, picos (criterio de E05) y extremos por estacion."""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
import re, numpy as np, pandas as pd
from scipy.signal import find_peaks
H=Path.home(); O=Path(__file__).resolve().parent
W={'E01':('2019-07-18 20:00','2019-07-25 19:00'),'E02':('2019-08-18 20:00','2019-08-28 19:00'),'E03':('2019-09-05 20:00','2019-09-12 19:00'),'E04':('2019-09-11 20:00','2019-09-19 19:00')}
ix=pd.read_csv(H/'historia_humo_indice_E01_E04_20261231/salidas/indice_humo.csv',parse_dates=['local']); P=[];X=[];S=[]
num=lambda s:float(s.replace('.','').replace(',','.')) if ',' in s else float(s)
for e,(a,b) in W.items():
    R=H/f'historia_fisica_{e}_20261231'; d=pd.read_csv(R/f'salidas/pm25_horario_estacion_{e}.csv',parse_dates=['local']); d=d[d.n>=6].pivot(index='local',columns='est',values='pm25')
    c=[k for k in d if 2<=int(k)<=10]; nu=d[c].median(axis=1).where(d[c].notna().sum(axis=1)>=5); ce=d[11]; i=ix[ix.episodio==e].set_index('local').indice; cr=pd.read_csv(R/'salidas/cronologia_horaria.csv',parse_dates=['local']).set_index('local')
    print(f'\n== {e}: cotejo de la tabla'); 
    for l in (R/'ficha.md').read_text().splitlines():
        m=re.match(r'\| (\d\d)/(\d\d) (\d\d:\d\d), ([^|]+)\| ([\d,]+) \| ([\d,]+) \| ([\d,]+) \|',l)
        if not m: continue
        t=pd.Timestamp(f'2019-{m[2]}-{m[1]} {m[3]}'); f=[num(m[k]) for k in(5,6,7)]; r=[nu.get(t,np.nan),ce.get(t,np.nan),i.get(t,np.nan)]
        ok=[abs(f[0]-r[0])<=(.51 if e!='E01' else .006),abs(f[1]-r[1])<=.006,abs(f[2]-r[2])<=.0001]
        print(t,m[4].strip(),'ficha',f,'| tabla',np.round(r,4),'| dentro' if pd.Timestamp(a)<=t<=pd.Timestamp(b) else '| FUERA DE VENTANA','' if all(ok) else f'<-- difiere {ok}')
    T=pd.date_range(a,b,freq='h')
    for n,s in(('nucleo',nu.reindex(T)),('cerrito',ce.reindex(T))):
        print(n,'horas',s.notna().sum(),'de',len(T),'min',round(s.min(),2),s.idxmin(),'max',round(s.max(),2),s.idxmax()); z=s.interpolate(limit=3); k,p=find_peaks(z.fillna(z.min()).to_numpy(),prominence=8,distance=12)
        for j,q in zip(k,p['prominences']):
            o=k[list(k).index(j)-1] if list(k).index(j) else 0; u=k[list(k).index(j)+1] if list(k).index(j)+1<len(k) else len(T)-1; pre=s.iloc[o:j+1]; pos=s.iloc[j:u+1]; t=T[j]
            P.append([e,n,t,s.iloc[j],q,pre.idxmin(),pre.min(),pos.idxmin(),pos.min(),i.get(t,np.nan)]+[cr[v].get(t,np.nan) if v in cr else np.nan for v in('CL_s','CL_era','PM_s')])
    for k in d: s=d[k].reindex(T).dropna(); S.append([e,k,len(s)]+([s.min(),s.idxmin(),s.max(),s.idxmax()] if len(s) else [np.nan]*4))
    nu.reindex(T).round(2).rename('nucleo').to_frame().assign(cerrito=ce.reindex(T)).to_csv(O/f'nucleo_horario_{e}.csv',index_label='local')
P=pd.DataFrame(P,columns='episodio serie pico pm25 prominencia min_previo_hora min_previo min_post_hora min_post indice_humo capa_wrf_m capa_era5_m chimere_centro'.split()); S=pd.DataFrame(S,columns='episodio estacion horas min hora_min max hora_max'.split())
P.to_csv(O/'picos_criterio_E05.csv',index=False,float_format='%.2f'); S.to_csv(O/'extremos_estaciones.csv',index=False,float_format='%.2f'); pd.set_option('display.width',250,'display.max_columns',30); print(P.round(2).to_string()); print(S.round(2).to_string())
