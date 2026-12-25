"""Extrae columnas WRF y diagnósticos CHIMERE existentes. No ejecuta los modelos."""
import argparse
import hashlib
from pathlib import Path

import numpy as np
import pandas as pd
from netCDF4 import Dataset, chartostring, num2date

ROOT = Path(__file__).resolve().parent
G = 9.81


def array(ds, name, index):
    return np.ma.asarray(ds[name][index], dtype=float).filled(np.nan)


def receptor(lat, lon, target):
    distance = np.sin(np.deg2rad(lat-target.latitud)/2)**2 + (
        np.cos(np.deg2rad(lat))*np.cos(np.deg2rad(target.latitud))
        * np.sin(np.deg2rad(lon-target.longitud)/2)**2
    )
    y, x = np.unravel_index(np.nanargmin(distance), distance.shape)
    return y, x, 12742*np.arcsin(np.sqrt(distance[y, x]))


def clock(ds, name, values):
    variable = ds[name]
    return pd.to_datetime([str(value) for value in num2date(
        values, variable.units, getattr(variable, 'calendar', 'standard')
    )], utc=True)


def signature(frame):
    return hashlib.sha256(frame.to_csv(index=False, float_format='%.12g').encode()).hexdigest()


def wrf(folder, targets, start, end):
    files = sorted(path for path in folder.glob('wrfout_d01_*') if not path.name.endswith('.partial'))
    surface, profile, inventory, maps = [], [], [], []
    for path in files:
        with Dataset(path) as ds:
            times = pd.to_datetime(np.char.replace(chartostring(ds['Times'][:]), '_', 'T'), utc=True)
            lat = array(ds, 'XLAT', (0, slice(None), slice(None)))
            lon = array(ds, 'XLONG', (0, slice(None), slice(None)))
            cases = {'2019-09-06': '2019-09-10T00Z', '2019-09-27': '2019-10-02T08Z'}
            ref = cases.get(start.strftime('%Y-%m-%d'))
            if ref:
                mask = (lat >= -33) & (lat <= -19) & (lon >= -64) & (lon <= -49)
                for i, t in enumerate(times):
                    if abs(t-pd.Timestamp(ref)) == pd.Timedelta(hours=3):
                        s = np.s_[i, :, :]
                        u0, v0 = array(ds, 'U10', s), array(ds, 'V10', s)
                        co, si = array(ds,'COSALPHA',s), array(ds,'SINALPHA',s)
                        mask_sample = mask.copy()
                        mask_sample[np.indices(mask.shape)[0] % 4 != 0] = False
                        mask_sample[np.indices(mask.shape)[1] % 4 != 0] = False
                        maps.append(pd.DataFrame(dict(time=t, lat=lat[mask_sample], lon=lon[mask_sample],
                            t2=array(ds,'T2',s)[mask_sample]-273.15, psfc=array(ds,'PSFC',s)[mask_sample]/100,
                            u=(u0*co-v0*si)[mask_sample], v=(v0*co+u0*si)[mask_sample])))
            points = {}
            for target in targets.itertuples():
                y, x, km = receptor(lat, lon, target)
                if (y, x) not in points:
                    s = np.s_[:, y, x]
                    fields = {key: array(ds, key, s) for key in (
                        'T2', 'PSFC', 'Q2', 'PBLH', 'U10', 'V10', 'RAINC', 'RAINNC',
                        'RAINSH', 'HFX', 'UST', 'HGT', 'SINALPHA', 'COSALPHA')}
                    si, co = fields.pop('SINALPHA'), fields.pop('COSALPHA')
                    if not np.allclose(si*si+co*co, 1, atol=1e-5):
                        raise ValueError(f'Rotación inconsistente en {path}')
                    ug, vg = fields.pop('U10'), fields.pop('V10')
                    celsius = fields['T2'] - 273.15
                    vapor = fields['PSFC']*fields['Q2']/(0.622+fields['Q2'])
                    fields['hr'] = 100*vapor/(611.2*np.exp(17.67*celsius/(celsius+243.5)))
                    fields['temp'] = celsius
                    fields['u'], fields['v'] = ug*co-vg*si, vg*co+ug*si
                    points[y, x] = pd.DataFrame(fields)
                surface.append(points[y, x].assign(
                    time=times, site=target.site, cell_lat=lat[y,x], cell_lon=lon[y,x],
                    distance_km=km, simulation=getattr(ds,'SIMULATION_START_DATE',''),
                    bucket_mm=float(getattr(ds,'BUCKET_MM',np.nan)),
                    restart=int(getattr(ds,'RESTART',-1))))
                if target.site != '86218':
                    continue
                s = np.s_[:, :, y, x]
                interface = (array(ds,'PH',s)+array(ds,'PHB',s))/G - points[y,x]['HGT'].to_numpy()[:,None]
                z = (interface[:,:-1]+interface[:,1:])/2
                theta = array(ds,'T',s)+300
                p = array(ds,'P',s)+array(ds,'PB',s)
                q = array(ds,'QVAPOR',s)
                theta_v = theta*(1+q/0.622)/(1+q)
                temp = theta*(p/100000)**(287.05/1004)-273.15
                sat = 611.2*np.exp(17.67*temp/(temp+243.5))
                rh = 100*p*q/(0.622+q)/sat
                ug = (array(ds,'U',s)+array(ds,'U',np.s_[:,:,y,x+1]))/2
                vg = (array(ds,'V',s)+array(ds,'V',np.s_[:,:,y+1,x]))/2
                co = array(ds,'COSALPHA',np.s_[:,y,x])[:,None]
                si = array(ds,'SINALPHA',np.s_[:,y,x])[:,None]
                u, v = ug*co-vg*si, vg*co+ug*si
                condensate = sum(array(ds,key,s) for key in ('QCLOUD','QICE') if key in ds.variables)
                turbulence = array(ds,'TKE_PBL',s) if 'TKE_PBL' in ds.variables else np.full(z.shape,np.nan)
                if turbulence.shape[1] == z.shape[1]+1:
                    turbulence = (turbulence[:,:-1]+turbulence[:,1:])/2
                index = pd.MultiIndex.from_product([times, range(1,z.shape[1]+1)],names=['time','level'])
                profile.append(pd.DataFrame({k: np.broadcast_to(val,z.shape).ravel() for k,val in dict(
                    z=z, bottom=interface[:,:-1], top=interface[:,1:], theta_v=theta_v, theta=theta,
                    temp=temp, pressure_pa=p, rh=rh, condensate=condensate, u=u, v=v, tke=turbulence
                ).items()},index=index).reset_index())
            inventory.append(dict(family='WRF', path=str(path), size=path.stat().st_size,
                first=times[0], last=times[-1], n=len(times),
                config=str({k: str(getattr(ds,k,'')) for k in (
                    'TITLE','BL_PBL_PHYSICS','CU_PHYSICS','MP_PHYSICS','DX','DY','BUCKET_MM',
                    'SIMULATION_START_DATE','RESTART')}), extraction=signature(pd.concat(list(points.values())))))
    if not surface:
        return None, None, inventory, None
    s = pd.concat(surface, ignore_index=True)
    p = pd.concat(profile, ignore_index=True)
    s = s.loc[s.time.between(start,end)]
    p = p.loc[(p.time >= start)&(p.time < end)]
    if s.duplicated(['time','site']).any() or p.duplicated(['time','level']).any():
        raise ValueError(f'Tiempos duplicados {folder}')
    return s, p, inventory, pd.concat(maps) if maps else None


def deposition(folder, target, start, end):
    rows, inventory, metadata, chemistry = [], [], [], []
    for day in pd.date_range(start,end,inclusive='left',freq='D'):
        name = f'chim_paraguay_fnl_cams_gfas_{day:%Y%m%d}00_24_dep.nc'
        path = folder / name
        out_file = path.with_name(name.replace('_dep.nc','_out.nc'))
        if out_file.is_file():
            with Dataset(out_file) as ds:
                y,x,km = receptor(array(ds,'nav_lat',np.s_[:,:]),array(ds,'nav_lon',np.s_[:,:]),target)
                times = clock(ds,'time_counter',ds['time_counter'][:])
                frame = pd.DataFrame(dict(time=times, pm25_first=array(ds,'PM25',np.s_[:,0,y,x]),
                    pm25_level4=array(ds,'PM25',np.s_[:,3,y,x]), distance_km=km))
                chemistry.append(frame)
                inventory.append(dict(family='CHIMERE_out',path=str(out_file),size=out_file.stat().st_size,
                    first=times[0],last=times[-1],n=len(times),extraction=signature(frame)))
        if not path.is_file():
            continue
        with Dataset(path) as ds:
            t = ds['time_counter']
            times = clock(ds,'time_counter',t[:])
            bounds = ds[t.bounds][:]
            lo, hi = [clock(ds,'time_counter',bounds[:,i]) for i in (0,1)]
            support = 'bounds_6h' if ((hi-lo)==pd.Timedelta(hours=6)).all() else 'bounds_no_6h'
            y,x,km = receptor(array(ds,'XLAT' if 'XLAT' in ds.variables else 'nav_lat',np.s_[:,:]),
                              array(ds,'XLONG' if 'XLONG' in ds.variables else 'nav_lon',np.s_[:,:]), target)
            names = [k for k in ds.variables if '_aerbin' in k]
            names += [k for k in ('topc','topc_dep','vaero','vsed','aerr','O3_gasWET','O3_gasDRY') if k in ds.variables]
            for k in names:
                variable = ds[k]
                metadata.append(dict(variable=k, units=getattr(variable,'units',''), dimensions=' '.join(variable.dimensions)))
            values = {'time': times, 'start_bound': lo, 'end_bound': hi, 'support': support,
                      'distance_km': km, 'y': y, 'x': x}
            for k in names:
                values_k = array(ds,k,(slice(None), Ellipsis, y, x))
                if '_aerbin' in k:
                    values[k] = values_k.sum(axis=1)
                    if k.startswith(('BCAR','OCAR','PPM','DUST')):
                        for b in range(values_k.shape[1]):
                            values[f'{k}_{b+1:02}'] = values_k[:,b]
                elif values_k.ndim==1:
                    values[k]=values_k
                elif k=='vaero':
                    for b in range(values_k.shape[1]):
                        values[f'{k}_{b+1:02}']=values_k[:,b]
            cuts = array(ds,'cut_off_diameters',slice(None))
            metadata.extend(dict(variable=f'cutoff_{i:02}',units='m',dimensions=str(value)) for i,value in enumerate(cuts))
            df = pd.DataFrame(values)
            rows.append(df)
            inventory.append(dict(family='CHIMERE_dep',path=str(path),size=path.stat().st_size,
                first=times[0], last=times[-1], n=len(times), extraction=signature(df)))
    return (pd.concat(rows,ignore_index=True) if rows else None), inventory, metadata, (pd.concat(chemistry,ignore_index=True) if chemistry else None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project',type=Path)
    parser.add_argument('out',type=Path)
    parser.add_argument('episodes',nargs='+')
    parser.add_argument('--solo-quimica',action='store_true')
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    targets = pd.read_csv(ROOT/'estaciones_fiuna.tsv',sep='\t').assign(site=lambda f:'Estacion'+f.id.astype(str))
    targets = pd.concat([targets,pd.DataFrame([dict(site='86218',latitud=-25.2667,longitud=-57.6333),
        dict(site='Asuncion',latitud=-25.2867,longitud=-57.6470)])])
    windows = pd.read_csv(ROOT/'ventanas.csv').set_index('episode')
    for episode in args.episodes:
        row = windows.loc[episode]
        start,end = pd.to_datetime([row.window_start,row.window_end_exclusive],utc=True)
        folders = list((args.project/'06_wrf/WRF_EPISODIC_2019_2020').glob(f'{episode}_*/run'))
        if len(folders)!=1:
            raise ValueError(f'Carpeta WRF ambigua o ausente: {episode}')
        if args.solo_quimica:
            s,p,inv,maps=None,None,[],None
        else:
            s,p,inv,maps = wrf(folders[0],targets,start,end)
        dep,dep_inv,meta,chemistry = deposition(args.project/'08_chimere_runs_2019_2020',
            targets.iloc[-1],start,end)
        for suffix,frame in dict(wrf=s,profile=p,dep=dep,map=maps,
                                 inventory=pd.DataFrame(inv+dep_inv), chem=chemistry,
                                 depmeta=pd.DataFrame(meta).drop_duplicates()).items():
            if frame is not None and not frame.empty:
                label='quimica_inventory' if args.solo_quimica and suffix=='inventory' else suffix
                frame.to_csv(args.out/f'{episode}_{label}.tsv',sep='\t',index=False,float_format='%.12g')
        print(episode, len(s) if s is not None else 0, len(dep) if dep is not None else 0, flush=True)


if __name__=='__main__':
    main()
