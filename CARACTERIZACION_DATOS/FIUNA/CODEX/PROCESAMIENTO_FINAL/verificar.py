"""Controles de alcance, integridad y trazabilidad de los conteos del expediente."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from auditar import aqi, LIMIT, sha


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('tablas',type=Path)
    p.add_argument('--meteo-local',type=Path)
    args=p.parse_args()

    def tab(n):
        return pd.read_csv(args.tablas/(n+'.tsv'),sep='\t')

    for row in tab('insumos').itertuples():
        path=Path(row.archivo)
        if path.name=='meteo_2019_2020.csv':
            if args.meteo_local is None:
                print('Hora Meteostat de comparación: para revalidar su huella regenere el CSV y páselo con --meteo-local.')
                continue
            path=args.meteo_local
        assert path.stat().st_size==row.bytes and sha(path)==row.sha256,row.archivo
    for k in [1,36,37,72,73,90]:
        source=pd.Series([0.,*([np.nan]*k),float(k+1)])
        out=source.interpolate(method='linear',limit=LIMIT,limit_direction='both').iloc[1:-1]
        assert out.count()==min(k,2*LIMIT)
        filled=np.flatnonzero(out.notna())+1
        assert np.allclose(out.dropna(),filled)
    edge=pd.Series([np.nan]*40+[3.]+[np.nan]*40).interpolate(limit=LIMIT,limit_direction='both')
    assert edge.count()==73 and (edge.dropna()==3).all()
    # Fija el soporte exacto del rolling par en la versión ejecutada.
    test=pd.Series(np.arange(800,dtype=float))
    assert test.rolling(288,center=True,min_periods=144).mean().iloc[300]==test.iloc[156:444].mean()
    values, labels=aqi(pd.Series([0.,12.,35.4,250.4,500.4,np.nan,-1.]),'MP2.5')
    assert np.array_equal(values[:5],[0,50,100,300,500]) and np.isnan(values[-2:]).all()
    assert list(labels[-2:])==['No data','No data']
    annual=tab('reconstrucciones_anuales')
    assert (annual.nulos_intermedio==annual.suplementados+annual.interpolados+annual.nulos_final).all()
    gaps=tab('huecos_por_duracion').groupby(['anio','estacion','variable']).sum(numeric_only=True)
    match=annual.set_index(['anio','estacion','variable']).join(gaps,how='left')
    assert (match.interpolados==match.reconstruidos.fillna(0)).all()
    assert (match.nulos_final==match.nulos_restantes.fillna(0)).all()
    periodic = tab('periodicidad_2020')
    for _, data in periodic.groupby('variable'):
        assert data.posiciones.sum()==data.interpoladas.sum()==138540
        season = data.query('7<=mes<=9')
        assert season.posiciones.sum()==season.interpoladas.sum()==116500
    comp=tab('cotejo_columnas')
    assert comp.diferencias_tolerancia.sum()==0
    assert comp.diferencias_nulos.sum()==0
    print('Huellas de insumos, regla de huecos, soporte temporal de la media, AQI y conteo de reconstrucción comprobados.')
    cols=['nulos_intermedio','suplementados','interpolados','nulos_final']
    print(annual.groupby('variable')[cols].sum().to_string())
    print('\nPor año:')
    print(annual.groupby(['anio','variable'])[cols].sum().to_string())
    print('\nPor carácter temporal de la interpolación:')
    print(gaps.groupby('variable')[['reconstruidos','con_ancla_posterior']].sum().to_string())
    print('\nCotejo numérico:')
    print(comp.groupby('modo')[['n','diferencias_exactas','diferencias_tolerancia','diferencias_nulos','diferencia_maxima']].agg(
        {'n':'sum','diferencias_exactas':'sum','diferencias_tolerancia':'sum','diferencias_nulos':'sum','diferencia_maxima':'max'}).to_string())


if __name__=='__main__':
    main()
