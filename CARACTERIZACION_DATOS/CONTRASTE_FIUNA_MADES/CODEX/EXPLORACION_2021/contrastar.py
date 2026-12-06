#!/usr/bin/env python3
"""Contrastes descriptivos sobre el reloj escrito, sin convertir husos."""
import argparse
from hashlib import file_digest
from pathlib import Path
import sys

import numpy as np
import pandas as pd

VARIABLES=('PM25','PM10','D10')
SCHEMES=('numericos','no_negativos')
THRESHOLDS=(.50,.75,.90)
OFFSETS=(-6,-3,-1,0,1,3,6)
DAYS=pd.date_range('2021-01-01','2021-12-31',name='fecha')


def save(frame, dest, name):
    frame.to_csv(dest/f'{name}.tsv',sep='\t',index=False,na_rep='',float_format='%.10g')


def daily(frame,offset=0):
    # A una marca repetida se le asigna un único peso diario. D10 usa pares de la misma fila.
    stamp=frame.groupby('marca',sort=True)[list(VARIABLES)].mean()
    by_date=(stamp.index+pd.Timedelta(hours=offset)).normalize()
    counts=stamp.groupby(by_date).count().reindex(DAYS,fill_value=0)
    agg=stamp.groupby(by_date).mean().reindex(DAYS)
    return pd.concat({'valor':agg,'n':counts},axis=1)


def prep(frame, scheme):
    z=frame[['marca','PM25','PM10']].copy()
    if scheme=='no_negativos':
        for v in VARIABLES[:2]:
            z[v]=z[v].where(z[v]>=0)
    z['D10']=z.PM10-z.PM25
    return z


def inversion(frame,name,variant):
    both=frame.dropna(subset=list(VARIABLES[:2]))
    g=both.groupby(both.marca.dt.strftime('%Y-%m'))
    return [dict(fuente=name,variante=variant,mes=m,pares=len(x),inversiones=int(x.D10.lt(0).sum()),
                 iguales=int(x.D10.eq(0).sum()),ceros_ambos=int((x.PM25.eq(0)&x.PM10.eq(0)).sum()),
                 negativos_alguno=int((x.PM25.lt(0)|x.PM10.lt(0)).sum())) for m,x in g]


def pair(f,m,v,c):
    a=f['valor'][v].where(f['n'][v]>=int(np.ceil(288*c)))
    b=m['valor'][v].where(m['n'][v]>=int(np.ceil(24*c)))
    return pd.DataFrame({'fiuna':a,'mades':b,'n_fiuna':f['n'][v],'n_mades':m['n'][v]}).dropna()


def description(g):
    ratio=g.fiuna/g.mades.where(g.mades>0)
    return dict(dias=len(g),media_fiuna=g.fiuna.mean(),media_mades=g.mades.mean(),
                mediana_fiuna=g.fiuna.median(),mediana_mades=g.mades.median(),
                diferencia_media=(g.fiuna-g.mades).mean(),dias_cociente=int(ratio.count()),
                mediana_cociente=ratio.median() if ratio.notna().any() else np.nan)


def corr(g):
    if len(g)<3 or g.fiuna.nunique()<2 or g.mades.nunique()<2:
        return np.nan,np.nan
    return g.fiuna.corr(g.mades),g.fiuna.rank().corr(g.mades.rank())


def execute(a):
    sys.path[:0]=[str(a.fexp),str(a.mexp)]
    from analizar_transiciones import load_year, read_hashes
    from caracterizar import read
    root=a.salida
    tables=root/'tablas'
    tables.mkdir(parents=True,exist_ok=True)
    provenance=[]
    m,_=read(a.xls,tables)
    md={}; inversions=[]
    for scheme in SCHEMES:
        z=prep(m,scheme)
        inversions.extend(inversion(z,'MADES',scheme))
        for offset in OFFSETS:
            md[scheme,offset]=daily(z,offset)
    hist=pd.read_csv(a.fexp/'tablas'/'diario.tsv',sep='\t',usecols=['estacion','fecha','marcas_presentes'],
                     parse_dates=['fecha']).set_index(['estacion','fecha'])
    anchors=pd.read_csv(a.fexp/'ventanas.tsv',sep='\t',parse_dates=['ancla'])
    anchors=anchors[anchors.estacion.isin([3,6,11])]
    monthly=[]; peaks=[]; peak_dates=[]; lags=[]; windows=[]; comparison=[]; daily_rows=[]
    expected=read_hashes(a.fexp)
    for (scheme,offset),d in md.items():
        for v in VARIABLES:
            daily_rows.append(pd.DataFrame(dict(fecha=DAYS,fuente='MADES',variante=scheme,desplazamiento=offset,
                                                variable=v,media=d['valor'][v].values,n=d['n'][v].values)))
    for s in range(1,12):
        path=a.raw/f'Datos 2021/Estacion{s}.csv'
        with path.open('rb') as f: sha=file_digest(f,'sha256').hexdigest()
        assert sha==expected[str(path.relative_to(a.raw))]
        df,_=load_year(path,2021)
        assert df.groupby(df.marca.dt.normalize()).marca.nunique().reindex(DAYS,fill_value=0).eq(
            hist.loc[s].marcas_presentes.reindex(DAYS)).all()
        for v in VARIABLES[:2]: df[v]=df[v].astype(float)/1000
        provenance.append(dict(estacion=s,archivo=str(path),sha256=sha,filas_fechadas=len(df)))
        ordinary=prep(df,'numericos'); fd=daily(ordinary)
        inversions.extend(inversion(ordinary,f'FIUNA_{s}','numericos'))
        for v in VARIABLES:
            daily_rows.append(pd.DataFrame(dict(fecha=DAYS,fuente=f'FIUNA_{s}',variante='numericos',
                                               desplazamiento=0,variable=v,media=fd['valor'][v].values,
                                               n=fd['n'][v].values)))
        for scheme in SCHEMES:
            for c in THRESHOLDS:
                for v in VARIABLES:
                    q={offset:pair(fd,md[scheme,offset],v,c) for offset in OFFSETS}
                    common=q[0].index
                    for g in q.values(): common=common.intersection(g.index)
                    key=dict(estacion=s,variante=scheme,cobertura=c,variable=v)
                    for offset,g in q.items():
                        for support,b in [('propio',g),('comun_todos_desplazamientos',g.loc[common])]:
                            pear,spear=corr(b)
                            lags.append(dict(key,desplazamiento_horas=offset,soporte=support,dias=len(b),
                                             pearson=pear,spearman=spear))
                    b=q[0]
                    if c==.75:
                        item=b.assign(**key).reset_index()
                        item['cociente']=item.fiuna/item.mades.where(item.mades>0) if v!='D10' else np.nan
                        comparison.append(item)
                    for month,g in b.groupby(b.index.month):
                        summary=description(g)
                        if v=='D10': summary.update(dias_cociente=0,mediana_cociente=np.nan)
                        monthly.append(dict(key,mes=month,**summary))
                    if v!='D10' and len(b):
                        p=b.quantile(.90,numeric_only=True)
                        x,y=b.fiuna.gt(p.fiuna),b.mades.gt(p.mades)
                        both=x&y
                        peaks.append(dict(key,dias=len(b),p90_fiuna=p.fiuna,p90_mades=p.mades,
                                          elevados_fiuna=int(x.sum()),elevados_mades=int(y.sum()),
                                          coincidencias=int(both.sum()),
                                          jaccard=both.sum()/(x|y).sum() if (x|y).any() else np.nan))
                        if c==.75:
                            for date,record in b[x|y].iterrows():
                                peak_dates.append(dict(key,fecha=date,fiuna=record.fiuna,mades=record.mades,
                                                       elevado_fiuna=bool(x[date]),elevado_mades=bool(y[date])))
                    for arow in anchors[anchors.estacion==s].itertuples():
                        t=arow.ancla.normalize()
                        for days in (7,14):
                            for label,lo,hi in [('antes',t-pd.Timedelta(days=days),t),
                                                ('despues',t+pd.Timedelta(days=1),t+pd.Timedelta(days=days+1))]:
                                summary=description(b[(b.index>=lo)&(b.index<hi)])
                                if v=='D10': summary.update(dias_cociente=0,mediana_cociente=np.nan)
                                windows.append(dict(key,episodio=arow.episodio,fecha_ancla=t,
                                                    radio_dias=days,tramo=label,**summary))
        print(f'Estación {s}: huella y marcas cotejadas',flush=True)
    assert int(md['numericos',0]['n'].PM25.sum())==7182
    assert int(md['numericos',0]['n'].PM10.sum())==7201
    assert int(md['no_negativos',0]['n'].PM25.sum())==7048
    assert int(md['no_negativos',0]['n'].PM10.sum())==7173
    for name,data in [('insumos_fiuna',provenance),('mensual_pareado',monthly),('episodios',peaks),
                      ('fechas_elevadas',peak_dates),('desplazamientos',lags),('transiciones',windows),
                      ('inversiones',inversions),('diario',pd.concat(daily_rows,ignore_index=True)),
                      ('pares_diarios_75',pd.concat(comparison,ignore_index=True))]:
        save(pd.DataFrame(data),tables,name)
    print('Conteos de MADES validados para ambos tratamientos.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('raw','xls','fexp','mexp','salida'): p.add_argument(name,type=Path)
    args=p.parse_args()
    for source in (args.raw,args.xls.parent):
        if args.salida.resolve()==source.resolve() or source.resolve() in args.salida.resolve().parents:
            p.error('La salida debe estar fuera de las carpetas originales.')
    execute(args)
