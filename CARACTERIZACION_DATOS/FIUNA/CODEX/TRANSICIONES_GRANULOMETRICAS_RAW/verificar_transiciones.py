#!/usr/bin/env python3
"""Control independiente de diferencias exactas y de agregación temporal."""
import argparse
from collections import Counter
from pathlib import Path
import re

import numpy as np
import pandas as pd

from analizar_transiciones import pair_counts

PATTERN = re.compile(rb'[+-]?\d+\.\d{3}\Z')


def scan(raw):
    counts = Counter()
    hist = {'D25':Counter(),'D10':Counter()}
    for f in sorted(raw.glob('Datos */Estacion*.csv')):
        with f.open('rb') as h:
            for row in h:
                cols=row.rstrip(b'\r\n').split(b';')
                if not cols[1]:
                    continue
                counts['filas_fechadas']+=1
                nums=[x.strip(b'"') for x in cols[3:6]]
                a,b,c=(int(x.replace(b'.',b'')) if PATTERN.fullmatch(x) else None for x in nums)
                if None not in (a,b,c):
                    counts['tripletas']+=1
                    counts['triples_ceros']+=a==b==c==0
                    counts['triples_iguales_positivas']+=0<a==b==c
                for pair,left,right in (('D25',a,b),('D10',b,c)):
                    if left is None or right is None:
                        continue
                    delta=right-left
                    counts[f'{pair}_n']+=1
                    counts[f'{pair}_iguales']+=delta==0
                    counts[f'{pair}_iguales_positivas']+=0<left==right
                    counts[f'{pair}_ambas_cero']+=left==right==0
                    counts[f'{pair}_ambas_positivas']+=left>0 and right>0
                    counts[f'{pair}_diferencias_negativas']+=delta<0
                    counts[f'{pair}_diferencia_1_milli']+=delta==1
                    counts[f'{pair}_diferencia_2_a_10_milli']+=2<=delta<=10
                    if 0<delta<=11:
                        hist[pair][delta]+=1
    return counts,hist


def verify(root,raw):
    metrics=['filas_fechadas','tripletas','triples_ceros','triples_iguales_positivas']
    metrics+=[f'{d}_{x}' for d in ('D25','D10') for x in
              ('n','iguales','iguales_positivas','ambas_cero','ambas_positivas','diferencias_negativas',
               'diferencia_1_milli','diferencia_2_a_10_milli')]
    observed,hist=scan(raw)
    for name in ['diario','anual']:
        table=pd.read_csv(root/'tablas'/f'{name}.tsv',sep='\t')
        sums=table[metrics].sum()
        for col,value in sums.items():
            assert value==observed[col], (name,col,value,observed[col])
        if name=='diario':
            assert len(table)==11*1096 and table.marcas_presentes.sum()==2896675
            assert (table.marcas_presentes<=table.esperadas_en_intervalo).all()
    part=pd.DataFrame({'marca':pd.to_datetime(['2021-01-01 00:00']*2+['2021-01-01 00:05']+
                                          ['2021-01-01 00:10','2021-01-01 00:15']),
                       'PM25':[10,20,0,50,51],'PM10':[10,30,0,50,60]})
    summary=pair_counts(part,'D10','PM25','PM10',{})
    assert summary['D10_iguales']==3 and summary['D10_ambas_cero']==1
    assert summary['D10_iguales_positivas']==2 and summary['D10_ambas_positivas']==4
    assert np.isclose(summary['D10_peso_marca_iguales_pct'],62.5)
    for var in ('D25','D10'):
        print(var,'conteo de diferencias positivas de hasta 11 milésimas:',dict(sorted(hist[var].items())))
    print('Cotejos independiente, interanual y de ponderación aprobados.')
    for k,v in sorted(observed.items()):
        print(k,v)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('raw',type=Path)
    ap.add_argument('resultado',type=Path)
    a=ap.parse_args()
    verify(a.resultado,a.raw)
