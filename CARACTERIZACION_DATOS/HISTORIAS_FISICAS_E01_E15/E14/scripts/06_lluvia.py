"""Lluvia CMORPH 0,25° horaria (NOAA/NCEI v1.0 ajustada) en la celda de Asunción y vecinas."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import numpy as np
import pandas as pd
import netCDF4 as nc
from ventana import T_UTC, TZ, fmt_local_iso

R = Path(__file__).resolve().parents[1]
o = []
units = 'mm/h'
faltantes = 0

for hour in T_UTC:
    f = Path.home() / f'historia_fisica_E02_E15_20261231/datos/cmorph/CMORPH_V1.0_ADJ_0.25deg-HLY_{hour:%Y%m%d%H}.nc'
    if not f.is_file():
        f = R / 'datos/cmorph' / f.name
    if not f.is_file():
        faltantes += 1
        o.append((hour, fmt_local_iso(hour), np.nan, np.nan, np.nan))
        continue
    with nc.Dataset(f) as d:
        la = d['lat'][:]
        lo = d['lon'][:]
        j = int(np.abs(la + 25.29).argmin())
        i = int(np.abs(lo - (360 - 57.63)).argmin())
        b = np.ma.filled(d['cmorph'][0, j - 1:j + 2, i - 1:i + 2].astype(float), np.nan)
        units = d['cmorph'].units
        t = pd.to_datetime(f.stem[-10:], format='%Y%m%d%H')
        assert nc.num2date(d['time'][0], d['time'].units).strftime('%Y%m%d%H') == f.stem[-10:]
        assert t == hour
        o.append((t, fmt_local_iso(t), b[1, 1], np.nanmean(b), np.nanmax(b)))

d = pd.DataFrame(o, columns='utc local celda media_3x3 max_3x3'.split()).round(2)
d.to_csv(R / 'salidas/lluvia_cmorph_asuncion.csv', index=False)
print('Unidades:', units, '| Horas:', len(d), '| Faltantes:', faltantes, '| Total celda (mm):', round(d.celda.sum(min_count=1), 2))
print(d[d.max_3x3 > 0.05].to_string(index=False))
local_date = pd.to_datetime(d.utc).dt.tz_localize('UTC').dt.tz_convert(TZ).dt.strftime('%Y-%m-%d')
print(d.groupby(local_date)[['celda', 'media_3x3']].sum(min_count=1).to_string())
