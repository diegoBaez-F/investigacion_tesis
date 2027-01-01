"""Lee archivos cdump existentes y cruza series guardadas. No ejecuta HYSPLIT."""
import multiprocessing as mp
from pathlib import Path
import sys
sys.dont_write_bytecode = True

import numpy as np
import pandas as pd
from ventana import T_UTC, T_LOCAL_ISO, H1

H = Path.home()
O = Path(__file__).resolve().parents[1] / 'salidas'
P = H / 'paso4_humo_serie_20261227'
sys.path.insert(0, str(P / 'scripts'))
import cdump


def residencia(arrival):
    lat, lon, niv, frames = cdump.leer(P / 'runs' / arrival.strftime('%Y%m%d%H') / 'cdump')
    assert len(frames) == 120
    assert niv[:4] == [100, 500, 1000, 2000]
    volume = cdump.volumen(lat, niv)[:4]
    field = sum((c[:4] * volume).sum(axis=0) for _, _, c in frames)
    return lat, lon, field


if __name__ == '__main__':
    arrivals = T_UTC + H1
    paths = H / 'procedencia_aire_hysplit_2019_2020_20261231/salidas'
    fire = pd.read_csv(paths / 'paso_fuegos.csv', parse_dates=['llegada_utc']).set_index('llegada_utc').loc[arrivals]
    smoke = pd.read_csv(P / 'salidas/humo_horario.csv', parse_dates=['llegada_utc']).set_index('llegada_utc').loc[arrivals]

    x = fire[['h_bajo2km', 'h_lejos', 'h_norte', 'f5']].rename(columns={'f5': 'paso_por_fuegos_h'}).copy()
    x.index.name = 'llegada_utc'
    x['utc'] = T_UTC
    x['local'] = T_LOCAL_ISO
    x['indice'] = smoke.humo_ugm3 / smoke.humo_ugm3.max()
    x['clase_paso'] = np.select(
        [x.paso_por_fuegos_h >= 6, x.paso_por_fuegos_h < 2],
        ['Con paso', 'Sin paso'],
        default='Intermedio',
    )

    with mp.get_context('fork').Pool(4) as pool:
        result = pool.map(residencia, arrivals)

    lat, lon, _ = result[0]
    field = np.asarray([r[2] for r in result])
    np.testing.assert_allclose(field.sum(axis=(1, 2)), x.h_bajo2km, atol=0.000051, rtol=0)
    x.to_csv(O / 'procedencia_humo_horaria.csv')
    np.savez_compressed(
        O / 'residencia_hysplit.npz',
        lat=lat,
        lon=lon,
        utc=T_UTC.astype(str).to_numpy(dtype=str),
        local=T_LOCAL_ISO.to_numpy(dtype=str),
        horas=field.astype('f4'),
    )
    print('Procesadas llegadas HYSPLIT:', len(x), 'max humo:', smoke.humo_ugm3.max(), 'en', smoke.humo_ugm3.idxmax())
