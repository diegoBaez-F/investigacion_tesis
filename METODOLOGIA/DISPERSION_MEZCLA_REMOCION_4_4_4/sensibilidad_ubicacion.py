"""Contraste de dos coordenadas documentales de 86218 en las mismas horas WRF."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from netCDF4 import Dataset, chartostring

from extraer_modelos import ROOT, receptor, array
from observaciones import dinac, write


def extract(project, ep):
    pattern=f'06_wrf/WRF_EPISODIC_2019_2020/{ep}_*/run/wrfout_d01_*'
    files=sorted(project.glob(pattern))
    targets=pd.DataFrame([
        dict(site='catálogo Meteostat 2019–2020',latitud=-25.2667,longitud=-57.6333),
        dict(site='ficha histórica WRF 2024',latitud=-25.2399,longitud=-57.5191)])
    results=[]
    for path in files:
        with Dataset(path) as nc:
            t=pd.to_datetime(np.char.replace(chartostring(nc['Times'][:]),'_','T'),utc=True)
            lat=array(nc,'XLAT',np.s_[0,:,:])
            lon=array(nc,'XLONG',np.s_[0,:,:])
            for target in targets.itertuples():
                y,x,km=receptor(lat,lon,target)
                ix=np.s_[:,y,x]
                u,v=array(nc,'U10',ix),array(nc,'V10',ix)
                co=float(nc['COSALPHA'][0,y,x])
                si=float(nc['SINALPHA'][0,y,x])
                results.append(pd.DataFrame(dict(time=t,episode=ep,location=target.site,
                    wrf_lat=lat[y,x],wrf_lon=lon[y,x],km=km,hgt=float(nc['HGT'][0,y,x]),
                    u=u*co-v*si,v=v*co+u*si,tmp=array(nc,'T2',ix)-273.15,pblh=array(nc,'PBLH',ix))))
    if not results:
        raise ValueError(f'Archivos WRF ausentes para {ep}')
    return pd.concat(results,ignore_index=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project',type=Path)
    parser.add_argument('dinac_file',type=Path)
    parser.add_argument('out',type=Path)
    parser.add_argument('episodes',nargs='+')
    args=parser.parse_args()
    obs=dinac(args.dinac_file)
    windows=pd.read_csv(ROOT/'ventanas.csv').set_index('episode')
    rows=[]
    for ep in args.episodes:
        start,end=pd.to_datetime(windows.loc[ep,['window_start','window_end_exclusive']].tolist(),utc=True)
        f=extract(args.project,ep)
        f=f.loc[(f.time>=start)&(f.time<end)].merge(obs[['time','speed','temp','wdir']],on='time',validate='many_to_one')
        f['wind']=np.hypot(f.u,f.v)
        f['direction']=(np.degrees(np.arctan2(-f.u,-f.v))+360)%360
        f['temp_diff']=f.tmp-f.temp
        f['wind_diff']=f.wind-f.speed
        f['dir_diff']=((f['direction']-f.wdir+180)%360-180).where((f.speed>.5)&(f.wind>.5))
        for field in ('temp_diff','wind_diff','dir_diff'):
            common=f.pivot(index='time',columns='location',values=field).dropna().index
            for location,x in f.loc[f.time.isin(common)].groupby('location'):
                rows.append(dict(episode=ep,location=location,variable=field,n=len(x),
                    mae=x[field].abs().mean(),wrf_lat=x.wrf_lat.iloc[0],wrf_lon=x.wrf_lon.iloc[0],
                    distance_km=x.km.iloc[0],terrain_m=x.hgt.iloc[0]))
    args.out.mkdir(parents=True,exist_ok=True)
    write(pd.DataFrame(rows),args.out,'06_wrf_sensibilidad_ubicacion_'+'_'.join(args.episodes))


if __name__=='__main__':
    main()
