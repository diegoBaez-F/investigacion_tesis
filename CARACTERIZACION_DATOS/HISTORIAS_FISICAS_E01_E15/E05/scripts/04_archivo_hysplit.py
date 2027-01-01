"""Procedencia y reparto GFAS a partir de cdump existentes. Solo lectura de HYSPLIT."""
import datetime as dt
import multiprocessing as mp
import sys
from pathlib import Path

import numpy as np
import pandas as pd

H = Path.home()
O = Path(__file__).resolve().parents[1] / 'salidas'
REFERENCE = H / 'historia_humo_hysplit_E01_E04_20261231'
sys.path.insert(0, str(REFERENCE / 'scripts'))
import importlib
regional = importlib.import_module('01_regiones')
S, cdump = regional.S, regional.cdump
SECTORS = ['N', 'NE', 'E', 'SE', 'S', 'SO', 'O', 'NO']
LAT, LON = np.meshgrid(S.HLAT, S.HLON, indexing='ij')
a, b = np.radians([-25.3, -57.63])
lat, delta_lon = np.radians(LAT), np.radians(LON) - b
DIST = 6371 * 2 * np.arcsin(np.sqrt(np.sin((lat-a)/2)**2 + np.cos(a)*np.cos(lat)*np.sin(delta_lon/2)**2))
BEARING = np.degrees(np.arctan2(np.sin(delta_lon)*np.cos(lat),np.cos(a)*np.sin(lat)-np.sin(a)*np.cos(lat)*np.cos(delta_lon)))
SECTOR = ((BEARING + 22.5) % 360 // 45).astype(int)
VOL = cdump.volumen(S.HLAT, S.NIVELES)[:4]
H1 = dt.timedelta(hours=1)

def one(arrival):
    archive = S.N / 'runs' / arrival.strftime('%Y%m%d%H') / 'cdump'
    footprint = np.zeros_like(LAT)
    smoke = np.zeros((6,3))
    below = 0.0
    for start, _, concentration in S.comprobar_cdump(archive, arrival):
        age = (arrival - start) / H1
        mass = (concentration[:4] * VOL).sum(axis=0)
        below += mass.sum()
        footprint += mass
        smoke[:,0 if age <= 24 else 1 if age <= 72 else 2] += (
            regional.W[start.date()] * concentration[None]
        ).sum(axis=(1,2,3))
    far = DIST > 100
    weights = np.bincount(SECTOR[far],weights=footprint[far],minlength=8)
    north = footprint[far & (LAT > -25.3)].sum()
    return arrival, below, north, weights, 1e9*smoke, footprint

if __name__ == '__main__':
    arrivals = list(pd.date_range('2019-09-27 01:00','2019-10-04 00:00',freq='h').to_pydatetime())
    regional.emision(S.dias_necesarios(arrivals), np.load(REFERENCE / 'salidas/mascara_regiones.npy'))
    comparison = H / 'procedencia_aire_hysplit_2019_2020_20261231/salidas'
    fire = pd.read_csv(comparison / 'paso_fuegos.csv',index_col='llegada_utc',parse_dates=True).loc[arrivals]
    saved = pd.read_csv(S.N / 'salidas/humo_horario.csv',index_col='llegada_utc',parse_dates=True).loc[arrivals]
    with mp.get_context('fork').Pool(4) as pool:
        results = list(pool.imap(one,arrivals,chunksize=4))
    rows, maps = [], []
    for t, low, north, weights, smoke, footprint in results:
        f = fire.loc[t]
        val = saved.loc[t,'humo_ugm3']
        np.testing.assert_allclose([low, weights.sum(), north],
                                   [f.h_bajo2km,f.h_lejos,f.h_norte],rtol=0,atol=0.000051)
        np.testing.assert_allclose(smoke.sum(),val,rtol=0,atol=0.000001)
        rows.append([t,t-dt.timedelta(hours=5),low,weights.sum(),f.f5,f.f1,f.f1_cerca,
                     *weights, val, *smoke.sum(axis=1), *smoke.sum(axis=0)])
        maps.append(footprint)
    columns = ['llegada_utc','local','horas_bajo_2km','horas_lejos','paso_por_fuegos_h','paso_una_deteccion_h',
               'paso_cercano_una_deteccion_h',*SECTORS,'humo',*regional.REG,'0-24 h','24-72 h','72-120 h']
    result = pd.DataFrame(rows,columns=columns)
    result['indice'] = result.humo / result.humo.max()
    result['indice_percentil'] = result.humo.rank(pct=True)
    result['clase_paso'] = np.select([result.paso_por_fuegos_h>=6,result.paso_por_fuegos_h<2],
                                    ['Con paso','Sin paso'],default='Intermedio')
    result.to_csv(O/'procedencia_humo_horaria.csv',index=False,float_format='%.7f')
    np.savez_compressed(O/'residencia_hysplit.npz',lat=S.HLAT,lon=S.HLON,
                        local=result.local.astype(str).to_numpy(dtype=str),horas=np.asarray(maps,dtype=np.float32))
    print(f'{len(rows)} llegadas archivadas verificadas. Índice máximo en {result.loc[result.indice.idxmax(),"local"]}.',flush=True)
