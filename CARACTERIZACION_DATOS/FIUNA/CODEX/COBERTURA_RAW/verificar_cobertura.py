#!/usr/bin/env python3
"""Coteja los resultados entre tablas y retícula y prueba el desglose de repeticiones."""
import argparse
from collections import Counter
import csv
from pathlib import Path

import numpy as np

from analizar_cobertura import ABSENT, HAS_PM, NO_PM, OUTSIDE, duplicate_stats, period, true_runs


def read_table(root, name):
    with (root/'tablas'/f'{name}.tsv').open(encoding='utf-8', newline='') as source:
        return list(csv.DictReader(source, delimiter='\t'))


def verify(root):
    sample = ['1','01-01-2020','00:00','0.000','0.000','0.000','10.0','50.0','1000.0','80']
    same_values = ['2',*sample[1:]]
    diff_values = ['3',*sample[1:4],'9.000',*sample[5:]]
    example = duplicate_stats([[tuple(row) for row in (sample,sample,same_values,diff_values)]])
    assert example['filas_completas_identicas_exceso'] == 1
    assert example['valores_identicos_exceso'] == 2
    assert example['valores_distintos_exceso'] == 1

    with np.load(root/'reticula.npz') as data:
        field = data['estados']
    stocks = read_table(root,'estacion_anio')
    assert sum(int(r['archivo']) for r in stocks) == len(read_table(root,'fuentes_raw')) == 32
    totals = Counter()
    for r in stocks:
        w = period(int(r['anio']))
        state = field[int(r['estacion'][8:])-1,w]
        if r['archivo'] == '0':
            assert np.all(state == OUTSIDE)
            continue
        counts = Counter(state.tolist())
        assert counts[HAS_PM] == int(r['con_pm25_numerico_finito'])
        assert counts[NO_PM] == int(r['presentes_sin_pm25_numerico_finito'])
        assert counts[ABSENT] == int(r['ausentes_reticula'])
        assert counts[HAS_PM]+counts[NO_PM] == int(r['unicas_en_reticula'])
        assert len(state)-counts[OUTSIDE] == int(r['esperadas_reticula'])
        assert len(true_runs(state==ABSENT)) == int(r['huecos'])
        for k in ('filas','filas_con_marca_valida','filas_sin_marca_valida','marcas_validas_unicas',
                  'registros_excedentes_repetidos','ausentes_reticula','huecos'):
            totals[k] += int(r[k])
    # Totales de filas, marcas fechadas y pares iguales del reconocimiento anterior.
    assert totals['filas']==2901003 and totals['filas_con_marca_valida']==2900931
    assert totals['filas_sin_marca_valida']==72 and totals['registros_excedentes_repetidos']==4256
    dist=read_table(root,'distribucion_huecos')
    assert sum(int(r['marcas_ausentes_totales']) for r in dist)==totals['ausentes_reticula']
    assert sum(int(r['episodios']) for r in dist)==totals['huecos']
    repeat=read_table(root,'duplicados_por_marca')
    for r in repeat:
        assert int(r['registros'])-1==int(r['excesos_valores_identicos'])+int(r['excesos_valores_distintos'])
    assert sum(int(r['registros'])-1 for r in repeat)==totals['registros_excedentes_repetidos']
    assert len(read_table(root,'retrocesos'))==72
    for y in (2019,2020,2021):
        w=period(y)
        simultaneous=(field[:,w]==ABSENT).sum(axis=0)
        hist=Counter()
        for r in read_table(root,'simultaneidad_mensual'):
            if int(r['anio'])==y:
                hist[int(r['estaciones_ausentes'])]+=int(r['marcas'])
        assert hist==Counter(simultaneous.tolist())
    print('Controles aprobados:', dict(totals))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('resultado',type=Path)
    verify(parser.parse_args().resultado)
