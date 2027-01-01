"""Comparaciones A y B segun reglas.md."""
import sys, re, hashlib; sys.dont_write_bytecode=True
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import rankdata
H=Path.home(); N=Path(__file__).resolve().parents[1]; assert hashlib.sha256((N/'reglas.md').read_bytes()).hexdigest()==(N/'reglas.sha256').read_text().split()[0]
h1=pd.Timedelta(hours=1); TR={'T1':('2019-04-01','2020-05-01'),'T2':('2020-05-01','2021-01-01')}; REP=2000
def tabla():
    f=N/'salidas/base_horaria.csv'
    if f.exists(): return pd.read_csv(f,index_col=0,parse_dates=True)
    x=pd.read_csv(N/'salidas/paso_fuegos.csv',parse_dates=['llegada_utc']); x.index=x.llegada_utc-h1
    s=pd.read_csv(H/'paso4_humo_serie_20261227/salidas/humo_horario.csv',index_col=0,parse_dates=True).humo_ugm3; s.index-=h1; x['humo']=s
    F=next((H/'pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_intermedio_propio_v1/D').rglob('Estacion1.parquet')).parent; o={}
    for i in range(2,11):
        d=pd.read_parquet(F/f'Estacion{i}.parquet',columns=['utc','pm25']); d.pm25=pd.to_numeric(d.pm25,errors='coerce'); d=d.dropna(); g=d.groupby(d.utc.dt.tz_localize(None).dt.floor('h')).pm25.agg(['mean','count']); o[i]=g['mean'].where(g['count']>=6)
    o=pd.DataFrame(o); x['pm']=o.median(axis=1).where(o.notna().sum(axis=1)>=5)
    m=pd.concat([pd.read_csv(f,on_bad_lines='skip') for f in(N/'datos/SGAS_a.csv',H/'historia_fisica_E02_E15_20261231/datos/metar/SGAS.csv',N/'datos/SGAS_b.csv')]).drop_duplicates(['valid','metar']); r=[]
    for t,b in zip(m.valid,m.metar):
        w=re.search(r' (\d{3}|VRB)(\d{2,3})(?:G\d+)?KT',b); c=b.split('KT',1)[1] if w else ' '+b.split(' ',2)[-1]; c=re.split(r' (?:TEMPO|BECMG|NOSIG|RMK)',c)[0]
        v=10000. if 'CAVOK' in c or ' 9999' in c else float(q[1]) if (q:=re.search(r' (\d{4})(?= )',c)) else np.nan
        q=re.search(r' (M?\d{2})/(M?\d{2})',c); T,D=[float(z.replace('M','-')) for z in q.groups()] if q else (np.nan,np.nan)
        sp=float(w[2])*.5144 if w else np.nan
        if sp>25: sp=np.nan
        r.append((pd.Timestamp(t),np.nan if not w or w[1]=='VRB' else float(w[1]),bool(w) and w[1]=='VRB',sp,v,bool(re.search(r' (?:VC)?FU ',c)),bool(re.search(r' [+-]?(?:VC|MI|BC|PR|DR|BL|SH|TS|FZ)*(?:RA|DZ|TS|SH|FG|DU|SA|GR|PO|SS|SQ)+ ',c)),100*np.exp(17.625*D/(243.04+D)-17.625*T/(243.04+T))))
    m=pd.DataFrame(r,columns='t dir vrb v vis fu met hr'.split()).sort_values('t'); x=x.sort_index(); k=pd.DataFrame({'c':x.index+pd.Timedelta(minutes=30)}); k.c=k.c.astype(m.t.dtype); k=pd.merge_asof(k,m,left_on='c',right_on='t',direction='nearest',tolerance=pd.Timedelta(minutes=45)); k.index=x.index; x=x.join(k.drop(columns=['c','t'])); x['dir']=x['dir'].astype(float)
    n=(x.dir>=270)|(x.dir<=90); w=np.where((x.v<=1.5)|(x.vrb==True),'calma',np.where(n,'N','S')).astype(object); w[(x.v.isna()|(x.dir.isna()&(x.vrb!=True)&(x.v>1.5))).values]=None
    x['viento3']=w; x['viento']=[a if a in(None,'calma') else a+('d' if q<4 else 'f') for a,q in zip(w,x.v)]; x.to_csv(f); return x
def bl(ix,dias=5): return ((ix-pd.Timestamp('2019-04-01'))//pd.Timedelta(days=dias)).values
rng=np.random.default_rng(20261231)
def sorteo(b):
    u,k=np.unique(b,return_inverse=True); return k,rng.multinomial(len(u),np.ones(len(u))/len(u),REP)
def dif(d,y,expo,est,alto,bajo,nmin,dias=5):
    """diferencia estratificada, IC por bloques; expo puede ser lista [real, control] con los mismos sorteos"""
    ex=[]; res=[]; d=d[d[y].notna()&d[est].notna().all(axis=1)]; k,W=sorteo(bl(d.index,dias)); e0=pd.factorize(pd.MultiIndex.from_frame(d[est].astype(str)))[0]; Y=d[y].values
    for c in expo:
        a=(d[c]>=alto).values; z=(d[c]<bajo).values; E=e0.max()+1; n1=np.bincount(e0[a],minlength=E); n0=np.bincount(e0[z],minlength=E); ok=(n1>=nmin)&(n0>=nmin); a=a&ok[e0]; z=z&ok[e0]
        def st(w):
            A=np.bincount(e0[a],w[a],E);Z=np.bincount(e0[z],w[z],E);SA=np.bincount(e0[a],w[a]*Y[a],E);SZ=np.bincount(e0[z],w[z]*Y[z],E); q=(A>0)&(Z>0); p=A[q]*Z[q]/(A[q]+Z[q]); return ((SA[q]/A[q]-SZ[q]/Z[q])*p).sum()/p.sum() if p.sum() else np.nan
        ex.append((st(np.ones(len(d))),np.array([st(w[k].astype(float)) for w in W]),a.sum(),z.sum(),ok.sum(),a,z,d.index))
    return ex
def ic(v): return np.nanpercentile(v,[2.5,97.5])
def auc(d,x,pos,neg,est=None,dias=5):
    d=d[(pos|neg)&d[x].notna()]; p=pos[d.index].values; 
    if est is not None: m=d[est].notna().all(axis=1).values; d=d[m]; p=p[m]; g=pd.factorize(pd.MultiIndex.from_frame(d[est].astype(str)))[0]
    else: g=np.zeros(len(d),int)
    k,W=sorteo(bl(d.index,dias)); B=k.max()+1; A=np.zeros((B,B)); D=np.zeros((B,B)); X=d[x].values; npos=0
    for s in np.unique(g[p]):
        i=np.flatnonzero((g==s)&p); j=np.flatnonzero((g==s)&~p)
        if len(j)==0: continue
        npos+=len(i)
        for q in i: c=(X[q]>X[j])+.5*(X[q]==X[j]); np.add.at(A[k[q]],k[j],c); np.add.at(D[k[q]],k[j],1)
    f=lambda w:(w@A@w)/(w@D@w) if (w@D@w)>0 else np.nan
    return f(np.ones(B)),ic([f(w) for w in W]),npos,int(p.sum())
def spe(d,x,y,mes,dias=5):
    d=d[[x,y,'mes']].dropna(); k,W=sorteo(bl(d.index,dias))
    if mes: R=np.stack([d.groupby('mes')[c].transform(lambda v:(v.rank()-.5)/len(v)-.5).values for c in(x,y)])
    else: R=None
    def f(w):
        i=np.repeat(np.arange(len(d)),w[k]) if w is not None else np.arange(len(d)); a=R[:,i] if mes else np.stack([rankdata(d[x].values[i]),rankdata(d[y].values[i])]); return np.corrcoef(a)[0,1]
    return f(None),ic([f(w) for w in W]),len(d)
if __name__=='__main__':
    x=tabla(); x['mes']=x.index.strftime('%Y-%m'); x['h3']=x.index.hour//3; x['lpm']=np.log(x.pm.clip(lower=.5)); x['hl']=(x.index-4*h1).hour
    PM,AO=sys.argv[1]=='pm',sys.argv[1]=='aod'
    a=pd.DataFrame({'utc':pd.to_datetime([]),'n':[],'aod':[]}) if PM else pd.concat([pd.read_csv(N/f'salidas/aod_{y}.csv',parse_dates=['utc']) for y in(2019,2020)]); a=a[a.n>=10]; a.index=a.utc.dt.floor('h'); a=a.groupby(level=0).aod.mean(); O=x.join(a,how='inner')
    print('METAR sin dato',x.viento.isna().sum(),'| PM h',x.pm.notna().sum(),'| AOD pasadas',len(O),'| FU h',(x.fu==True).sum()); L=[];C=[]
    for t,(i,j) in TR.items():
        d=x[(x.index>=i)&(x.index<j)]; o=O[(O.index>=i)&(O.index<j)]; e5=['mes','h3','viento']; S=[('principal','f5','c5',6,2,e5,d,5),('>=1 deteccion, 15 h / 8 h','f1','c1',15,8,e5,d,5),('umbrales 8 h / 1 h','f5','c5',8,1,e5,d,5),('sin separar viento','f5','c5',6,2,['mes','h3'],d,5),('solo 12-17 h locales','f5','c5',6,2,e5,d[d.hl.between(12,17)],5),('bloques de 10 dias','f5','c5',6,2,e5,d,10)]
        for n,f,c,al,ba,es,q,di in S:
            if PM: r,z=dif(q,'lpm',[f,c],es,al,ba,2,di); L.append([t,'PM2,5 (cociente)',n,np.exp(r[0]),*np.exp(ic(r[1])),np.exp(z[0]),*np.exp(ic(z[1])),np.exp(r[0]-z[0]),*np.exp(ic(r[1]-z[1])),r[2],r[3],r[4]])
            es=['mes'] if 'viento' in n else ['mes','viento3']
            if 'locales' in n or PM: continue
            r,z=dif(o,'aod',[f,c],es,al,ba,1,di); L.append([t,'AOD (diferencia)',n,r[0],*ic(r[1]),z[0],*ic(z[1]),r[0]-z[0],*ic(r[1]-z[1]),r[2],r[3],r[4]])
        g=(d.pm.notna()&d.viento.notna()); print(t,'grupos disponibles con/sin/intermedio',((d.f5>=6)&g).sum(),((d.f5<2)&g).sum(),((d.f5>=2)&(d.f5<6)&g).sum(),'| medianas PM con/sin',np.round(d.pm[d.f5>=6].median(),1),np.round(d.pm[d.f5<2].median(),1),'| AOD',np.round(o.aod[o.f5>=6].median(),3),np.round(o.aod[o.f5<2].median(),3))
        fu=d.fu==True; nf=d.fu==False; sec=(d.met==False)&(d.hr<70); lo=sec&(d.vis<8000); hi=sec&(d.vis>=9999)
        for v in('humo','f5','c5'):
            for n,p,q in () if AO else (('B1 humo (FU)',fu,nf),('B2 visibilidad < 8 km',lo,hi)):
                for m,es in(('general',None),('mismo mes, hora y viento',e5)):
                    r=auc(d,v,p,q,es); C.append([t,v,n,m,'AUC',r[0],*r[1],r[2],r[3]])
            for m in () if PM else (False,True): r=spe(o,v,'aod',m); C.append([t,v,'B3 AOD','dentro del mes' if m else 'general','Spearman',r[0],*r[1],r[2],r[2]])
    L=pd.DataFrame(L,columns='tramo variable caso real r_lo r_hi control c_lo c_hi real_vs_control d_lo d_hi n_con n_sin estratos'.split()); C=pd.DataFrame(C,columns='tramo variable prueba comparacion medida valor lo hi n_usado n_total'.split())
    L.to_csv(N/f'salidas/A_{sys.argv[1]}.csv',index=False,float_format='%.4f'); C.to_csv(N/f'salidas/B_{sys.argv[1]}.csv',index=False,float_format='%.4f'); pd.set_option('display.width',260,'display.max_columns',30); print(L.round(3).to_string() if len(L) else ''); print(C.round(3).to_string())
