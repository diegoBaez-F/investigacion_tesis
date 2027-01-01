"""Lluvia CMORPH 0,25 grados horaria (NOAA/NCEI v1.0 ajustada) en la celda de Asuncion y vecinas."""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
import numpy as np, pandas as pd, netCDF4 as nc
from ventana import INICIO_UTC, FIN_UTC, OFFSET
R=Path(__file__).resolve().parents[1]; o=[]; units="mm/h"
for hour in pd.date_range(INICIO_UTC,FIN_UTC,freq='h'):
    f = Path.home()/f'historia_fisica_E02_E15_20261231/datos/cmorph/CMORPH_V1.0_ADJ_0.25deg-HLY_{hour:%Y%m%d%H}.nc'
    if not f.is_file():
        f = R / "datos/cmorph" / f.name
    if not f.is_file():
        o.append((hour,hour-OFFSET,np.nan,np.nan,np.nan))
        continue
    with nc.Dataset(f) as d:
        la=d['lat'][:]; lo=d['lon'][:]
        j=int(np.abs(la+25.29).argmin()); i=int(np.abs(lo-(360-57.63)).argmin())
        b=np.ma.filled(d['cmorph'][0,j-1:j+2,i-1:i+2].astype(float),np.nan)
        units=d['cmorph'].units
        t=pd.to_datetime(f.stem[-10:],format='%Y%m%d%H')
        assert nc.num2date(d['time'][0], d['time'].units).strftime('%Y%m%d%H') == f.stem[-10:]
        o.append((t,t-OFFSET,b[1,1],np.nanmean(b),np.nanmax(b)))
d=pd.DataFrame(o,columns='utc local celda media_3x3 max_3x3'.split()).round(2); print(units); d.to_csv(R/'salidas/lluvia_cmorph_asuncion.csv',index=False); print(d[d.max_3x3>0.05].to_string()); print(d.groupby(d.local.dt.date)[['celda','media_3x3']].sum(min_count=1))
