"""Construye soportes observacionales y obtiene BLH de los archivos locales."""
import hashlib
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import pyarrow as pa
from netCDF4 import Dataset

from extraer_modelos import ROOT, array, clock, signature

START = pd.Timestamp('2019-04-01',tz='UTC')
END = pd.Timestamp('2020-05-01',tz='UTC')
REF_START = pd.Timestamp('2019-01-01',tz='UTC')
REF_END = pd.Timestamp('2021-01-01',tz='UTC')
PM = ['pm1','pm25','pm10']


def write(frame, dest, name):
    frame.to_csv(dest/f'{name}.tsv',sep='\t',index=False,float_format='%.10g')


def dinac(path):
    d = pd.read_csv(path,parse_dates=['time']).set_index('time')
    expected = pd.date_range(REF_START,REF_END,inclusive='left',freq='h')
    if not d.index.is_unique or not d.index.isin(expected).all():
        raise ValueError('Reloj DINAC fuera de retícula o duplicado')
    d = d.reindex(expected.rename('time')).reset_index()
    d['speed'] = d['wspd'].where(d.wspd>=0)/3.6
    d['wdir'] = d.wdir.where(d.wdir.between(0,360)) % 360
    angle = np.deg2rad(d['wdir'])
    d['u'] = (-d['speed']*np.sin(angle)).mask(d.speed.eq(0),0)
    d['v'] = (-d['speed']*np.cos(angle)).mask(d.speed.eq(0),0)
    d['sector'] = np.floor(((d.wdir+22.5)%360)/45).where(d.speed>=0.5)
    return phase(d)


def phase(frame):
    local = frame.time.dt.tz_convert('America/Asuncion')
    return frame.assign(hour=local.dt.hour, phase=local.dt.hour//6,
                        month=local.dt.strftime('%Y-%m'), semester=(local.dt.month-1)//6+1,
                        week=(frame.time-REF_START).dt.days//7)


def fiuna(hourly, raw):
    f = pd.read_parquet(hourly).rename(columns={'inicio_utc':'time','estacion':'id'})
    expected = pd.date_range(START,END,inclusive='left',freq='h')
    if not f.time.isin(expected).all() or f.duplicated(['time','id']).any() or set(f.id)!=set(range(1,12)):
        raise ValueError('Producto FIUNA fuera de población o duplicado')
    if not (f[PM].count()==96423).all():
        raise ValueError('Soporte FIUNA difiere de la base publicada')
    pieces, provenance = [], []
    for station, data in f.groupby('id'):
        path = raw / f'Estacion{station}.parquet'
        arrow_type = pa.timestamp('ns',tz='UTC')
        table = pq.read_table(path,columns=['utc','hay_observacion','temp','pres','hum']+PM,
                              filters=[('utc','>=',pa.scalar(START,type=arrow_type)),
                                       ('utc','<',pa.scalar(END,type=arrow_type))])
        data_raw = table.to_pandas()
        if not ((data_raw.utc>=START)&(data_raw.utc<END)).all() or data_raw.utc.duplicated().any():
            raise ValueError(f'UTC fuera de desarrollo o duplicado: {station}')
        provenance.append(dict(family='FIUNA_D_desarrollo',path=str(path),n=len(data_raw),
                               extraction=signature(data_raw)))
        data_raw = data_raw.loc[data_raw.hay_observacion].copy()
        data_raw['time'] = data_raw.utc.dt.floor('h')
        hr_ok = data_raw.hum.between(0,100,inclusive='right')
        data_raw['hr_valid'] = data_raw.hum.where(hr_ok)
        for measure in PM:
            data_raw[f'{measure}_joint'] = data_raw[measure].where(hr_ok)
            data_raw[f'hr_{measure}_joint'] = data_raw['hr_valid'].where(data_raw[measure].notna())
        channels = ['temp','pres','hr_valid'] + [f'{p}_joint' for p in PM]+[f'hr_{p}_joint' for p in PM]
        means = data_raw.groupby('time')[channels].mean()
        counts = data_raw.groupby('time')[channels].count()
        first = data_raw.assign(pm_hr_time=data_raw.utc.where(hr_ok & data_raw.pm25.notna()))
        endpoints = first.groupby('time')['pm_hr_time'].agg(['min','max'])
        means = means.where(counts>=6).join(counts.add_suffix('_n'))
        means['pm25_hr_span_min'] = (endpoints['max']-endpoints['min']).dt.total_seconds()/60
        pieces.append(data.merge(means,left_on='time',right_index=True,how='left',validate='one_to_one'))
    f = phase(pd.concat(pieces,ignore_index=True))
    f['site'] = 'Estacion'+f.id.astype(str)
    f['hr'] = f.hum.where(f.hum.between(0,100,inclusive='right'))
    f['hr_c9'] = f.hum_c9.where(f.hum_c9.between(0,100,inclusive='right'))
    return f, provenance


def era5(folder, long_path, targets):
    files = sorted(folder.glob('era5_surface_*.nc'))
    if len(files)!=24:
        raise ValueError('Se esperan 24 bloques locales ERA5')
    observations, provenance = [], []
    for path in files:
        with Dataset(path) as nc:
            times = clock(nc,'valid_time',nc['valid_time'][:])
            if nc['blh'].units!='m':
                raise ValueError('Unidad BLH inesperada')
            lat,lon = nc['latitude'][:],nc['longitude'][:]
            points=[(t.site,np.argmin(abs(lat-t.latitud)),np.argmin(abs(lon-t.longitud)))
                    for t in targets.itertuples()]
            low_y,high_y=min(iy for _,iy,_ in points),max(iy for _,iy,_ in points)
            low_x,high_x=min(ix for _,_,ix in points),max(ix for _,_,ix in points)
            cube=array(nc,'blh',np.s_[:,low_y:high_y+1,low_x:high_x+1])
            parts=[pd.DataFrame(dict(time=times,site=site,blh=cube[:,iy-low_y,ix-low_x],
                         lat=float(lat[iy]),lon=float(lon[ix]))) for site,iy,ix in points]
            d=pd.concat(parts,ignore_index=True)
        observations.append(d)
        provenance.append(dict(family='ERA5_blh',path=str(path),size=path.stat().st_size,n=len(times),
                               first=times[0],last=times[-1],extraction=signature(d)))
    d=phase(pd.concat(observations,ignore_index=True))
    expected=pd.date_range(REF_START,REF_END,inclusive='left',freq='h')
    if d.duplicated(['site','time']).any() or not d.time.isin(expected).all():
        raise ValueError('Reloj ERA5 fuera de soporte')
    d['blh']=d.blh.where(d.blh>=0)
    long=pd.read_parquet(long_path).rename(columns={'datetime_utc':'time'})
    if long.time.duplicated().any():
        raise ValueError('Duplicados BLH largo')
    cross=long.merge(d.loc[d.site.isin(['H1','BLH_largo']),['time','site','blh','lat','lon']],
                     on='time',validate='one_to_many')
    cross['diff']=cross.blh_m-cross.blh
    return d,long,cross,provenance


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def regional(catalog, folder, out):
    """Contexto observacional en el rectángulo de los mapas frontales."""
    c=pd.read_csv(catalog,sep='\t',dtype={'id':str})
    c=c.loc[c.latitude.between(-33,-19)&c.longitude.between(-64,-49)]
    rows=[]
    for t in c.itertuples():
        path=folder/f'{t.id}_2019_2020.csv.gz'
        if not path.exists():
            continue
        data=pd.read_csv(path,parse_dates=['time']).set_index('time')
        if not data.index.is_unique:
            raise ValueError(f'Duplicados en {path}')
        for episode,center in [('E03',pd.Timestamp('2019-09-10T00Z')),('E05',pd.Timestamp('2019-10-02T08Z'))]:
            before,after=[center+pd.Timedelta(hours=k) for k in (-3,3)]
            x=data.reindex([before,after])
            for time,line in x.iterrows():
                row={key:line.get(key,np.nan) for key in ['temp','dwpt','rhum','wspd','wdir','pres']}
                rows.append(dict(episode=episode,time=time,id=t.id,latitude=t.latitude,longitude=t.longitude,
                    elevation=t.elevation,source_sha256=sha(path),**row))
    write(pd.DataFrame(rows),out,'04_contexto_regional_observado')
