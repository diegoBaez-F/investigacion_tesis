"""Humo frente a PM2,5 observado en picos, minimos y correlaciones."""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
import pandas as pd
H=Path.home(); N=Path(__file__).resolve().parents[1]; d=pd.read_csv(N/'salidas/humo_por_region.csv',parse_dates=['local']); REG=list(d.columns[4:10]); ED=list(d.columns[10:13])
MES={'jul':7,'ago':8,'sep':9}; o=[];c=[];dd=[]
for e,g in d.groupby('episodio'):
    R=H/f'historia_fisica_{e}_20261231'; v=pd.read_csv(R/f'salidas/pm25_horario_estacion_{e}.csv',parse_dates=['local']).pivot(index='local',columns='est',values='pm25')
    g=g.set_index('local'); g['nucleo']=v[list(range(2,11))].median(axis=1); g['cerrito']=v[11]; g['pct']=g.humo.rank(pct=True)*100; g['pct_pm']=g.nucleo.rank(pct=True)*100
    for x in sorted((R/'hysplit').iterdir(),key=lambda x:x.name.split('_')[1][2:5]+x.name.split('_')[1]+x.name.split('_')[2]):
        a=x.name.split('_')
        if a[0]=='modelo': continue
        t=pd.Timestamp(2019,MES[a[1][2:]],int(a[1][:2]),int(a[2][:2])); r=g.loc[t]; p=r.pct if a[0]=='max' else 100-r.pct
        reg=r[REG].astype(float).sort_values(ascending=False); w=g.humo[t-pd.Timedelta(hours=3):t+pd.Timedelta(hours=3)]
        o.append([e,a[0]+('_Cerrito' if 'Cerrito' in x.name else ''),t,r.nucleo,r.cerrito,r.humo,w.min(),w.max(),r.pct,'acompaña' if p>=67 else 'no acompaña' if p<=33 else 'intermedio',' + '.join(f'{k} {q/r.humo*100:.0f}%' for k,q in reg.items() if q/r.humo>=.1),' / '.join(f'{r[k]/r.humo*100:.0f}' for k in ED)])
    q=g[['nucleo','humo']].dropna(); D=g[['nucleo','humo']].resample('D').agg(['mean','count']); D=D[(D['nucleo','count']>=18)&(D['humo','count']>=18)]; D=pd.DataFrame({'nucleo':D['nucleo','mean'],'humo':D['humo','mean']})
    s=g[REG].sum()/g.humo.sum()*100
    c.append([e,len(q),q.corr().iloc[0,1],q.corr('spearman').iloc[0,1],len(D),D.corr('spearman').iloc[0,1],q.nucleo.mean(),q.humo.mean(),q.humo.max(),q.humo.idxmax(),q.nucleo.idxmax(),(q.humo>q.nucleo).sum(),*s.round(0)]); D.insert(0,'episodio',e); dd.append(D)
o=pd.DataFrame(o,columns='episodio tipo local nucleo cerrito humo humo_min_3h humo_max_3h percentil regla origen edad_0_24_72_120'.split()); o.round(1).to_csv(N/'salidas/picos.csv',index=False)
c=pd.DataFrame(c,columns='episodio n_h pearson_h spearman_h n_d spearman_d nucleo_med humo_med humo_max hora_max_humo hora_max_nucleo horas_humo_mayor'.split()+REG); c.round(3).to_csv(N/'salidas/correlaciones.csv',index=False); dd=pd.concat(dd); dd.round(2).to_csv(N/'salidas/diario.csv')
pd.set_option('display.width',300,'display.max_columns',40,'display.max_colwidth',90); print(o.round(1).to_string()); print(c.round(2).T.to_string()); print(dd.round(1).to_string())
