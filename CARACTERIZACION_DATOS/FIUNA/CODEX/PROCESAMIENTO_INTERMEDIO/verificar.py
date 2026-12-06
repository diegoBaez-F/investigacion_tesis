"""Verifica identidades de conteo, integridad de insumos y resultados archivados."""
import argparse
from pathlib import Path

import pandas as pd

from auditar import sha


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('deposito', type=Path)
    parser.add_argument('tablas', type=Path)
    args = parser.parse_args()

    def load(name):
        return pd.read_csv(args.tablas/f'{name}.tsv', sep='\t')

    # Control de definición cuando una hora no cae sobre la cuadrícula.
    stamps = pd.to_datetime(['2020-01-01 10:01Z','2020-01-01 10:02Z','2020-01-01 10:12Z'])
    series = pd.Series([2.,4.,0.],index=stamps)
    bins = series.resample('5min', closed='left', label='left').mean()
    assert bins.iloc[0] == 3 and pd.isna(bins.iloc[1]) and bins.iloc[2] == 0
    assert not bins.index.isin(stamps).any()
    assert stamps[-1].ceil('5min') == bins.index[-1]+pd.Timedelta(minutes=5)
    print('Control de bins: media con datos posteriores a la etiqueta, vacío y cero diferenciados.')

    for row in load('insumos').itertuples():
        path = args.deposito/row.archivo
        assert path.stat().st_size == row.bytes and sha(path) == row.sha256, row.archivo
    f = load('flujo')
    assert len(f) == 32 and not f.duplicated(['estacion','anio']).any()
    assert (f.crudos == f.validos_utc+f.local_invalida+f.utc_invalida_con_local).all()
    assert (f.validos_utc == f.marcas_retenidas+f.duplicados_descartados).all()
    assert (f.filas_publicadas == f.marcas_retenidas-f.marcas_fuera_reticula+
            f.bandera_ausente).all()
    assert (f.reporte_ausencias == f.bandera_ausente+f.solo_reporte).all()
    assert f.filas_publicadas.sum() == 3_090_138
    assert f.reporte_ausencias.sum() == 194_090
    assert f.bandera_ausente.sum() == 194_090
    assert f.filas_distintas_tolerancia.sum() == 0
    groups = load('duplicados')
    assert int((groups.n-1).sum()) == f.duplicados_descartados.sum()
    assert groups.query('estacion == "Estacion9" and anio == 2021').n.sum() == 90
    assert f.retrocesos.sum() == len(load('retrocesos'))
    c25 = load('periodicidad_2020')
    top = c25.query('7 <= mes <= 9').sum(numeric_only=True)
    assert top.huecos_25_crudo == 29_125
    assert top.pares_inicios_a_50min == 29_072
    assert top.marcas_en_intermedio == top.marcas_pm_completamente_vacio == top.marcas_esperadas
    assert top.marcas_en_intermedio == top.marcas_bandera_ausente == top.marcas_informe_ausencias
    print('Huellas y tamaños de insumos verificados después del cotejo.')
    print('Balances, duplicados, retrocesos y periodicidad julio–septiembre verificados.')
    cols = ['crudos','local_invalida','utc_invalida_con_local','duplicados_descartados',
            'marcas_retenidas','filas_publicadas','bins_vacios','bandera_ausente',
            'bandera_con_numero','reporte_ausencias','solo_reporte','filas_distintas_exactas']
    print(f.groupby('anio')[cols].sum().T.to_string())
    print('\nTotal')
    print(f[cols].sum().to_string())


if __name__ == '__main__':
    main()
