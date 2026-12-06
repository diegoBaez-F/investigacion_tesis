#!/usr/bin/env python3
"""Cotejo independiente de concentraciones crudas en enteros de milésima."""
import argparse
from collections import Counter
from pathlib import Path
import re

import pandas as pd

from analizar_estabilidad import PM, constant_runs

NUM = re.compile(rb'[+-]?\d+\.\d{3}\Z')


def table(root,name):
    return pd.read_csv(root/'tablas'/f'{name}.tsv',sep='\t')


def independent(raw):
    counts = Counter()
    for path in sorted(raw.glob('Datos */Estacion*.csv')):
        with path.open('rb') as source:
            for line in source:
                fields = line.rstrip(b'\r\n').split(b';')
                if not fields[1]:
                    counts['filas_vacias']+=1
                    continue
                counts['fechadas']+=1
                tokens = [s.strip(b'"') for s in fields[3:6]]
                vals = [int(v.replace(b'.', b'')) if NUM.fullmatch(v) else None for v in tokens]
                for i,v in enumerate(vals):
                    label=PM[i]
                    counts[f'no_numericos_{label}']+=v is None
                    counts[f'ceros_{label}']+=v==0
                    counts[f'negativos_{label}']+=v is not None and v<0
                for i,j in ((0,1),(0,2),(1,2)):
                    if vals[i] is not None and vals[j] is not None:
                        counts[f'inversiones_{PM[i]}_{PM[j]}']+=vals[i]>vals[j]
                if all(v is not None for v in vals):
                    counts['tripletas']+=1
                    counts['tripletas_invertidas']+=not(vals[0]<=vals[1]<=vals[2])
    return counts


def verify(raw, root):
    counts=independent(raw)
    level=table(root,'concentraciones_mensuales')
    order=table(root,'orden_mensual')
    provenance=table(root,'fuentes_raw')
    assert int(provenance.filas_sin_marca.sum())==counts['filas_vacias']==72
    assert int(provenance.filas_fechadas.sum())==counts['fechadas']==2900931
    for var in PM:
        rows=level[level.variable==var]
        for lab in ('no_numericos_o_no_elegibles','ceros','negativos'):
            key='no_numericos' if lab=='no_numericos_o_no_elegibles' else lab
            assert int(rows[lab].sum())==counts[f'{key}_{var}']
    for name in ('inversiones_PM1_PM25','inversiones_PM1_PM10','inversiones_PM25_PM10',
                 'tripletas','tripletas_invertidas'):
        assert int(order[name].sum())==counts[name]
    total_ratios=table(root,'cocientes_mensuales').groupby('variable').numericos.sum().to_dict()
    support=table(root,'soporte_cocientes')
    assert total_ratios==support.groupby('variable').pares_elegibles.sum().to_dict()
    assert (support.ambos_numericos==support.denominador_no_positivo+support.pares_elegibles).all()
    synthetic=pd.DataFrame({'marca':pd.to_datetime(['2020-01-01 00:00','2020-01-01 00:05',
                                                '2020-01-01 00:05','2020-01-01 00:10',
                                                '2020-01-01 00:15','2020-01-01 00:30',
                                                '2020-01-01 00:30','2020-01-01 00:35']),
                           'PM25':[1,1,2,1,1,1,1,1]})
    freq,hist,_=constant_runs(synthetic,'sintetica','PM25')
    assert [(r['marcas_contiguas'],r['episodios']) for r in hist]==[(2,2)]
    assert freq[0]['pares_elegibles']==freq[0]['pares_iguales']==2
    print('Cotejo de enteros y control de secuencias: correctos')
    for k,v in sorted(counts.items()):
        print(k,v)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('raw',type=Path)
    parser.add_argument('resultado',type=Path)
    args=parser.parse_args()
    verify(args.raw,args.resultado)
