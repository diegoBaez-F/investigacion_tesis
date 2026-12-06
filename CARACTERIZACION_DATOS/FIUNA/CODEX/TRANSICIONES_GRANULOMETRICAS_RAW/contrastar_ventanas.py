#!/usr/bin/env python3
"""Contrastes descriptivos de separaciones y niveles antes y después de anclas declaradas."""
import argparse
from collections import Counter
from hashlib import file_digest
from pathlib import Path

import numpy as np
import pandas as pd

from analizar_transiciones import PAIRS, PM, load_year, pair_values, raw_paths, rate, read_hashes, save, summarize

PRIORITY=(2,3,4,6,11)
OTHERS=(1,5,7,8,9,10)
BIN_ENDS=(100,1000,5000,10000,25000)
BIN_NAMES=('(0,0.1]','(0.1,1]','(1,5]','(5,10]','(10,25]','>25')
METRICS=(('D25_iguales_pct_entre_positivas','D25_ambas_positivas',(50,90)),
         ('D10_iguales_pct_entre_positivas','D10_ambas_positivas',(50,90)),
         ('triples_ceros_pct','tripletas',(10,25,50)))


def runs(diario):
    rows=[]
    for st,g in diario.groupby('estacion',sort=True):
        g=g.sort_values('fecha')
        for metric,n,thresholds in METRICS:
            eligible=(g.marcas_presentes>=144)&(g[n]>=30)
            for threshold in thresholds:
                true=(eligible & (g[metric]>=threshold)).to_numpy()
                ranges=np.flatnonzero(np.diff(np.r_[False,true,False])).reshape(-1,2)
                for a,b in ranges:
                    if b-a>=4:
                        row=g.iloc[a:b]
                        rows.append(dict(estacion=st, indicador=metric, umbral_pct=threshold,
                                         inicio=row.fecha.iloc[0], fin=row.fecha.iloc[-1],
                                         dias=int(b-a), minima_tasa_pct=row[metric].min(),
                                         min_denominador=row[n].min(), min_marcas=row.marcas_presentes.min()))
    return rows


def reference_band(diario):
    other=diario[diario.estacion.isin(OTHERS)&(diario.marcas_presentes>=144)]
    series=other.groupby('fecha')['PM25_p50_milli'].agg(n='count', minimo='min', mediana='median',maximo='max')
    series.loc[series.n<3,['minimo','mediana','maximo']]=np.nan
    return series.reset_index().to_dict('records')


def contiguous_window(g, origin, width):
    limit=pd.Timedelta(days=width)
    before=g[(g.marca>=origin-limit)&(g.marca<origin)]
    after=g[(g.marca>=origin)&(g.marca<origin+limit)]
    return dict(antes=before,despues=after)


def pooled_reference(diario, anchor, nday, side):
    start=anchor.normalize()
    limit=pd.Timedelta(days=nday)
    if side=='antes':
        keep=(diario.fecha>=start-limit)&(diario.fecha<start)
    else:
        keep=(diario.fecha>start)&(diario.fecha<=start+limit)
    hits=diario[keep & diario.estacion.isin(OTHERS) & (diario.marcas_presentes>=144)]
    return hits.groupby('estacion')['PM25_p50_milli'].median()


def resolution(group, key, base, mod_rows):
    for name,(lo,hi) in PAIRS.items():
        a,b,_=pair_values(group,lo,hi)
        pos=(a>0)&(b>0)
        a,b=a[pos],b[pos]
        # Ordena cada par por su límite acumulado nominal (la fracción alta).
        class_id=np.searchsorted(BIN_ENDS,b,side='left')
        for j,label in enumerate(BIN_NAMES):
            ss=class_id==j
            x,y=a[ss],b[ss]
            delta=y-x
            n=x.size
            eq=int((delta==0).sum())
            gap=delta[delta>0]
            q95=int(np.quantile(gap,.95,method='inverted_cdf')) if gap.size else None
            base.append(dict(key, diferencia=name, rango_fraccion_alta_ugm3=label, pares_positivos=n,
                             iguales=eq, iguales_pct=rate(eq,n), d_1_milli=int((delta==1).sum()),
                             d_2_a_10_milli=int(((delta>=2)&(delta<=10)).sum()),
                             minimo_salto_positivo_milli=int(gap.min()) if gap.size else None,
                             p95_salto_positivo_milli=q95,
                             iguales_al_redondear_0_01=int((((x+5)//10)==((y+5)//10)).sum()),
                             ambas_cero_al_redondear_0_01=int(((x<5)&(y<5)).sum()),
                             iguales_al_redondear_0_1=int((((x+50)//100)==((y+50)//100)).sum()),
                             ambas_cero_al_redondear_0_1=int(((x<50)&(y<50)).sum())))
        for digit,n in sorted(Counter(((b-a)[b>a]%10).tolist()).items()):
            mod_rows.append(dict(key, grupo=name+'_saltos_positivos', ultimo_digito_mil= digit, registros=n))
    for v in PM:
        x=group[v].dropna().to_numpy(dtype=np.int64)
        for digit,n in sorted(Counter((x[x>0]%10).tolist()).items()):
            mod_rows.append(dict(key, grupo=v+'_valores_positivos', ultimo_digito_mil=digit, registros=n))


def analyze(raw, prior, source, root):
    tables=root/'tablas'
    diario=pd.read_csv(tables/'diario.tsv',sep='\t',parse_dates=['fecha'])
    anchors=pd.read_csv(source,sep='\t',parse_dates=['ancla'])
    refs=read_hashes(prior)
    all_windows,hourly,five,residue,rounds,band_by_event,repeats=[],[],[],[],[],[],[]
    for st,events in anchors.groupby('estacion',sort=False):
        needed={y for a in events.ancla for y in ((a-pd.Timedelta(days=14)).year,(a+pd.Timedelta(days=14)).year)}
        blocks=[]
        for year,path in raw_paths(raw,st):
            if year in needed:
                with path.open('rb') as stream:
                    assert file_digest(stream,'sha256').hexdigest()==refs[str(path.relative_to(raw))]
                blocks.append(load_year(path,year)[0])
        raw_station=pd.concat(blocks,ignore_index=True)
        for row in events.itertuples(index=False):
            start=row.ancla
            context=dict(episodio=row.episodio, estacion=st, ancla=start)
            for width in (7,14):
                for side,group in contiguous_window(raw_station,start,width).items():
                    key=dict(context, dias=width, fase=side)
                    sl=summarize(group,key)
                    all_windows.append(sl)
                    if width==14:
                        resolution(group,key,rounds,residue)
                    for name,val in pooled_reference(diario,start,width,side).items():
                        band_by_event.append(dict(key,estacion_comparadora=name,
                                                  mediana_de_medianas_diarias_PM25_milli=val))
            h=pd.Timedelta(hours=36)
            nearby=raw_station[(raw_station.marca>=start-h)&(raw_station.marca<start+h)]
            for hour,one in nearby.groupby(nearby.marca.dt.floor('h'),sort=True):
                hourly.append(summarize(one,dict(context,hora=hour)))
            h=pd.Timedelta(hours=8)
            segment=nearby[nearby.marca.between(start-h,start+h)].copy()
            segment['D25']=segment.PM25-segment.PM1
            segment['D10']=segment.PM10-segment.PM25
            segment['triple_cero']=segment[list(PM)].eq(0).fillna(False).all(axis=1)
            for rec in segment.to_dict('records'):
                five.append(dict(context,**rec))
            for r in nearby[nearby.marca.duplicated(keep=False)].groupby('marca',sort=True):
                t,g=r
                repeats.append(dict(context,marca=t,multiplicidad=len(g),lineas=','.join(map(str,g.linea)),
                                    ids=','.join(map(str,g.id))))
    for name, rows in [('rachas_diarias',runs(diario)),('comparadores_diarios',reference_band(diario)),
                       ('contrastes_ventanas',all_windows),('comparadores_ventanas',band_by_event),
                       ('detalle_horario',hourly),('detalle_cinco_minutos',five),('resolucion_ventanas',rounds),
                       ('digitos_ventanas',residue),('marcas_repetidas_ventanas',repeats)]:
        save(tables/f'{name}.tsv',rows)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('raw',type=Path)
    ap.add_argument('estabilidad',type=Path)
    ap.add_argument('resultado',type=Path)
    a=ap.parse_args()
    if a.raw.resolve()==a.resultado.resolve() or a.raw.resolve() in a.resultado.resolve().parents:
        ap.error('La salida debe estar fuera del árbol de datos originales.')
    analyze(a.raw,a.estabilidad,Path(__file__).with_name('ventanas.tsv'),a.resultado)
