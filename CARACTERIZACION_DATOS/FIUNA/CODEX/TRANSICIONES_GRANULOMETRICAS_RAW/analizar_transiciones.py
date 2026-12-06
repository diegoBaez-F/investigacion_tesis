#!/usr/bin/env python3
"""Diagnósticos granulométricos de FIUNA. Lee los CSV originales en solo lectura."""
import argparse
from hashlib import file_digest
from pathlib import Path

import numpy as np
import pandas as pd

STATIONS = tuple(range(1, 12))
YEARS = (2019, 2020, 2021)
PM = ('PM1','PM25','PM10')
PAIRS = {'D25': ('PM1','PM25'), 'D10': ('PM25','PM10')}
QS = (.05,.25,.5,.75,.95,.99)
QN = ('p05','p25','p50','p75','p95','p99')
RAW_COLS = ('id','fecha','hora',*PM,'temperatura','hr','presion','bateria')
DECIMAL = r'[+-]?\d+\.\d{3}'
START = '2019-01-01'
STOP = '2021-12-31'


def rate(a,b):
    return 100*a/b if b else np.nan


def parse_milli(s):
    """Devuelve milésimas enteras anulables, sin inferir el sentido de puntos adicionales."""
    accepted = s.str.fullmatch(DECIMAL)
    return s.where(accepted).str.replace('.','',regex=False).astype('Int64')


def raw_paths(raw, station):
    for year in YEARS:
        path = raw/f'Datos {year}'/f'Estacion{station}.csv'
        if path.is_file():
            yield year,path


def load_year(path, year):
    df = pd.read_csv(path,sep=';',header=None,names=RAW_COLS,usecols=list(RAW_COLS[:6]),
                     dtype=str,encoding='utf-8-sig',na_filter=False)
    n = len(df)
    form = '%d-%m-%Y %H:%M' if year==2019 else '%d/%m/%Y %H:%M'
    marca = pd.to_datetime(df.fecha+' '+df.hora,format=form,errors='coerce')
    ok = marca.notna()
    assert df.loc[~ok,list(RAW_COLS[:6])].eq('').all().all()
    data = pd.DataFrame(dict(marca=marca[ok], id=df.loc[ok,'id'].astype('int64'),
                             linea=df.index[ok]+1))
    for field in PM:
        data[field] = parse_milli(df.loc[ok,field])
    assert (data.marca.dt.year==year).all() and (data.marca.dt.minute%5==0).all()
    return data,n


def stats(x, prefix, out):
    out[f'{prefix}_n'] = x.size
    if x.size:
        quantiles = np.quantile(x,QS,method='inverted_cdf')
        out.update({f'{prefix}_{k}_milli':int(v) for k,v in zip(QN,quantiles)})
        out.update({f'{prefix}_min_milli':int(x.min()),f'{prefix}_max_milli':int(x.max())})
    return out


def pair_values(g, lo, hi):
    has_both = g[lo].notna() & g[hi].notna()
    left = g.loc[has_both,lo].to_numpy(dtype=np.int64)
    right = g.loc[has_both,hi].to_numpy(dtype=np.int64)
    return left,right,g.loc[has_both,'marca']


def pair_counts(g, name, lo, hi, out):
    a,b,t = pair_values(g,lo,hi)
    delta=b-a
    eq=delta==0
    pos=(a>0)&(b>0)
    zero=(a==0)&(b==0)
    n_pos=int(pos.sum())
    count_pos_eq=int((eq&pos).sum())
    stats(delta,name,out)
    stats(delta[pos],name+'_ambas_positivas',out)
    q_positive=delta[delta>0]
    stats(q_positive,name+'_salto_positivo',out)
    n_eq_zero=int(zero.sum())
    distinct_n=t.nunique()
    identical=delta.size-distinct_n
    w=1/t.groupby(t,sort=False).transform('size').to_numpy() if identical else np.ones(delta.size)
    out.update({f'{name}_{k}':v for k,v in dict(
        marcas_elegibles=distinct_n, iguales=int(eq.sum()), iguales_pct=rate(int(eq.sum()),delta.size),
        iguales_positivas=count_pos_eq, iguales_positivas_pct_de_pares=rate(count_pos_eq,delta.size),
        ambas_positivas=n_pos, iguales_pct_entre_positivas=rate(count_pos_eq,n_pos),
        ambas_cero=n_eq_zero, ambas_cero_pct=rate(n_eq_zero,delta.size),
        diferencias_negativas=int((delta<0).sum()), diferencia_1_milli=int((delta==1).sum()),
        diferencia_2_a_10_milli=int(((delta>=2)&(delta<=10)).sum()),
        diferencia_1_a_10_pct_de_d_positivas=rate(int(((delta>0)&(delta<=10)).sum()),q_positive.size),
        peso_marca_iguales_pct=rate(w[eq].sum(),w.sum()),
        peso_marca_iguales_pct_entre_positivas=rate(w[eq&pos].sum(),w[pos].sum()),
    ).items()})
    assert eq.sum() == count_pos_eq+n_eq_zero
    return out


def summarize(g,key):
    out=dict(key,filas_fechadas=len(g),marcas_presentes=g.marca.nunique())
    complete=g[list(PM)].notna().all(axis=1)
    trip=g.loc[complete,list(PM)].to_numpy(dtype=np.int64)
    n=len(trip)
    zeros=int((trip==0).all(axis=1).sum())
    eq_pos=int(((trip[:,0]>0)&(trip[:,0]==trip[:,1])&(trip[:,1]==trip[:,2])).sum())
    out.update(tripletas=n,triples_ceros=zeros,triples_ceros_pct=rate(zeros,n),
               triples_iguales_positivas=eq_pos,triples_iguales_positivas_pct=rate(eq_pos,n))
    for v in PM:
        stats(g[v].dropna().to_numpy(dtype=np.int64),v,out)
    for name,(lo,hi) in PAIRS.items():
        pair_counts(g,name,lo,hi,out)
    return out


def daily_coverage(support):
    with np.load(support/'reticula.npz') as f:
        field=f['estados'].reshape((11,-1,288))
    span=(field>=0).sum(axis=2)
    present=(field>0).sum(axis=2)
    return span,present


def read_hashes(prior):
    data=pd.read_csv(prior/'tablas'/'fuentes_raw.tsv',sep='\t')
    return dict(zip(data.archivo,data.sha256))


def save(path, rows):
    pd.DataFrame(rows).to_csv(path,sep='\t',index=False,na_rep='',float_format='%.12g',
                              lineterminator='\n')


def daily(raw, prior, support, output):
    expected=read_hashes(prior)
    span,present=daily_coverage(support)
    dates=pd.date_range(START,STOP)
    rows, years, sources = [], [], []
    for station in STATIONS:
        day_data={}
        for year,path in raw_paths(raw,station):
            ref=str(path.relative_to(raw))
            with path.open('rb') as stream:
                sha=file_digest(stream,'sha256').hexdigest()
            assert expected[ref]==sha, f'Huella discrepante: {ref}'
            data,n=load_year(path,year)
            years.append(summarize(data,dict(estacion=station,anio=year)))
            sources.append(dict(estacion=station,anio=year,archivo=ref,sha256=sha,filas=n,fechadas=len(data)))
            day_data.update({d:summarize(g,dict(estacion=station,fecha=d.date().isoformat()))
                             for d,g in data.groupby(data.marca.dt.normalize(),sort=True)})
        for i,d in enumerate(dates):
            row=day_data.get(d,dict(estacion=station,fecha=d.date().isoformat(),filas_fechadas=0,
                                     marcas_presentes=0,tripletas=0))
            assert row['marcas_presentes']==present[station-1,i]
            row.update(esperadas_en_intervalo=int(span[station-1,i]),
                       cobertura_pct=rate(present[station-1,i],span[station-1,i]))
            rows.append(row)
        print(f'Estación {station}: {len(day_data)} días con filas',flush=True)
    assert len(sources)==len(expected)==32
    assert sum(r['filas'] for r in sources)==2901003 and sum(r['fechadas'] for r in sources)==2900931
    assert sum(r['tripletas'] for r in rows)==2900836
    assert sum(r['tripletas'] for r in years)==2900836
    for name,table in [('diario',rows),('anual',years),('fuentes_raw',sources)]:
        save(output/f'{name}.tsv',table)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('raw',type=Path)
    ap.add_argument('estabilidad',type=Path)
    ap.add_argument('cobertura',type=Path)
    ap.add_argument('salida',type=Path)
    a=ap.parse_args()
    raw,output=a.raw.resolve(),a.salida.resolve()
    if raw==output or raw in output.parents:
        ap.error('La salida debe quedar fuera del árbol de datos originales.')
    tables=output/'tablas'
    tables.mkdir(parents=True,exist_ok=True)
    daily(raw,a.estabilidad,a.cobertura,tables)


if __name__=='__main__':
    main()
