"""Perfiles completos de desfase residual sobre el candidato horario de Carbon."""
import argparse
from pathlib import Path
import sys
import numpy as np
import pandas as pd

SHIFTS = np.arange(-60, 81, 5)
B = 399
RANGES = [(-30, 25), (0,55)]
HOUR = pd.Timedelta(hours=1)


def sample(s, anchor, shift_sign):
    idx = anchor.to_numpy()[:,None] + shift_sign*SHIFTS*np.timedelta64(1,'m')
    return s.reindex(pd.DatetimeIndex(idx.ravel())).to_numpy().reshape(idx.shape)


def aggregates(s):
    # Medias de 12 marcas consecutivas completas. No se rellenan ausencias.
    roll=s.rolling(12,min_periods=12).mean()
    for name,last in [('puntual',0),('centrada',25),('izquierda',55)]:
        if name=='puntual':
            yield name,s
        else:
            a=roll.copy()
            a.index=a.index-pd.Timedelta(minutes=last)
            yield name,a


def bootstrap(err, days, centered, sizes, rng):
    stamp=(days-days[0]).astype('timedelta64[D]').astype(int)
    n=1+stamp[-1]
    count=np.bincount(stamp,minlength=n)
    sums=np.stack([np.bincount(stamp,weights=col,minlength=n) for col in err.T],axis=1)
    squares=np.stack([np.bincount(stamp,weights=col**2,minlength=n) for col in err.T],axis=1)
    for size in sizes:
        if n<3*size: continue
        blocks=(n+size-1)//size
        starts=rng.integers(0,n-size+1,size=(B,blocks))
        indices=(starts[:,:,None]+np.arange(size)).reshape(B,-1)[:,:n]
        weight=np.zeros((B,n),dtype=float)
        for w,i in zip(weight,indices):
            w[:]=np.bincount(i,minlength=n)
        total=weight@count
        keep=total>0
        mean=(weight[keep]@sums)/total[keep,None]
        mse=(weight[keep]@squares)/total[keep,None]
        if centered: mse-=mean**2
        opt=SHIFTS[mse.argmin(axis=1)]
        r=np.sqrt(np.maximum(mse,0))
        j=int(np.argmin(np.mean(err**2,axis=0)-(err.mean(axis=0)**2 if centered else 0)))
        delta=r[:,SHIFTS==0][:,0]-r[:,j]
        yield size,opt,delta,r


def ranges(index, seasons):
    months=index.to_period('M')
    for month in months.unique():
        yield str(month),'mes',np.asarray(months==month)
    for name,left,right in seasons:
        yield name,'regimen',np.asarray((index>=left)&(index<pd.Timestamp(right)+pd.Timedelta(days=1)))


def save_profiles(dest, station, ref, var, scheme, index, fiu, obs, seasons, weather=False, boot=False):
    err=fiu-obs
    if err.shape != (len(index),len(SHIFTS)): raise ValueError(err.shape)
    common=np.isfinite(err).all(axis=1)
    level=var in ('pres','temp')
    rng=np.random.default_rng(604)
    profiles,bests,boots=[],[],[]
    for name,ptype,period in ranges(index,seasons):
        strata=[('todos',period)]
        if weather and ptype=='regimen':
            # Variabilidad intradiaria de referencia en la variable contrastada.
            s=pd.Series(np.broadcast_to(obs,err.shape)[:,len(SHIFTS)//2],index=index)
            sd=s.resample('D').std()
            cut=sd.reindex(index[period].normalize().unique()).median()
            flag=sd.reindex(index.normalize()).to_numpy()
            strata += [('variabilidad_baja',period&(flag<=cut)),('variabilidad_alta',period&(flag>cut))]
        for met,subset in strata:
            pick=common&subset
            n=int(pick.sum())
            if n<80: continue
            x=err[pick]
            y=x-x.mean(axis=0) if level else x
            rmse=np.sqrt(np.mean(y*y,axis=0))
            j=int(rmse.argmin())
            band=SHIFTS[rmse<=rmse[j]*1.01]
            chosen=index[pick]
            nd=len(chosen.normalize().unique())
            ident=dict(estacion=station,referencia=ref,variable=var,esquema=scheme,
                       periodo=name,tipo_periodo=ptype,estrato=met,n=n,dias=nd)
            profiles.extend(ident|dict(lag=l,rmse=r) for l,r in zip(SHIFTS,rmse))
            bests.append(ident|dict(optimo=SHIFTS[j], borde=j in (0,len(SHIFTS)-1),
                rmse_min=rmse[j],rmse_cero=float(rmse[SHIFTS==0][0]),
                equiv_1pct_min=band.min(),equiv_1pct_max=band.max(),n_equiv_1pct=len(band)))
            if boot and met=='todos':
                for size,opt,delta,br in bootstrap(x,chosen.to_numpy().astype('datetime64[D]'),
                                                 level,(3,7) if ptype=='mes' else (7,14),rng):
                    lo,hi=np.quantile(opt,[.025,.975],method='nearest')
                    dg=np.quantile(delta,[.025,.975])
                    # Banda simultánea aproximada, centrada en el perfil observado.
                    # Incluye desplazamientos cuya diferencia con el óptimo es compatible con cero.
                    diff=rmse-rmse[j]
                    centered_diff=(br-br[:,j,None])-diff
                    crit=np.quantile(np.max(np.abs(centered_diff),axis=1),.95)
                    cc=SHIFTS[diff<=crit]
                    boots.append(ident|dict(bloque_dias=size,replicas=len(opt),opt_inf=lo,opt_sup=hi,
                        prop_optimo_en_borde=np.isin(opt,SHIFTS[[0,-1]]).mean(),
                        ganancia_rmse_inf=dg[0],ganancia_rmse_sup=dg[1],
                        conjunto_sim_inf=cc.min(),conjunto_sim_sup=cc.max(),n_conjunto_sim=len(cc)))
    dest[0].extend(profiles)
    dest[1].extend(bests)
    dest[2].extend(boots)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('carbon',type=Path)
    p.add_argument('salida',type=Path)
    a=p.parse_args()
    sys.path.insert(0,str(a.carbon))
    from evaluar_hipotesis_temporales import (load_dinac_references,load_era5_station_series,
        build_station_hypotheses_df,resolve_fiuna_raw_dir,REGIMES)
    # Se carga en modo lectura; se reutilizan extracción espacial, lectores y cortes de Carbon.
    a.salida.mkdir(parents=True,exist_ok=True)
    din=load_dinac_references()
    near,bilinear=load_era5_station_series()
    comp=pd.read_csv(a.carbon/'tablas/bloques_compensatorios_22.tsv',sep='\t')
    cuts=pd.read_csv(a.carbon/'tablas/ajustes_estacionales_red.tsv',sep='\t')
    root=resolve_fiuna_raw_dir()
    times={}
    for sid in range(1,11):
        f=build_station_hypotheses_df(root,sid,comp,cuts).dropna(subset=['H_Efectiva'])
        f=f.drop_duplicates('H_Efectiva').set_index('H_Efectiva').sort_index()
        times[sid]=f[['pres_num','temp_num']].rename(columns={'pres_num':'pres','temp_num':'temp'}).asfreq('5min')
    dest=([],[],[])
    availability=[]
    for sid,fi in times.items():
        print('Estacion',sid,flush=True)
        refs={'DINAC':din['DINAC_2019_2025'],'DINAC_sin_modelo':din['DINAC_NO_MODEL_19_20'],
              'ERA5_celda':near[sid],'ERA5_bilineal':bilinear[sid],
              'FIUNA_E10':times[10][times[10].index.minute==0]}
        if sid==10: refs.pop('FIUNA_E10')
        for name,r in refs.items():
            if r.index.tz is not None:
                r=r.set_axis(r.index.tz_convert("UTC").tz_localize(None))
            anchor=pd.DatetimeIndex(r.index.unique()).sort_values()
            anchor=anchor[(anchor>=fi.index.min())&(anchor<=fi.index.max())]
            for var in ('pres','temp','dpres','dtemp'):
                refvar=var.removeprefix('d')
                diff=var.startswith('d')
                base=fi[refvar]
                if diff: base=base-base.shift(12)
                obs=r[refvar]
                if diff: obs=obs-obs.reindex(obs.index-HOUR).to_numpy()
                for scheme,f in aggregates(base):
                    if scheme!='puntual' and (name not in ('DINAC','ERA5_celda') or diff): continue
                    mat=sample(f,anchor,-1)
                    z=obs.reindex(anchor).to_numpy()[:,None]
                    save_profiles(dest,sid,name,var,scheme,anchor,mat,z,REGIMES,
                                  weather=scheme=='puntual' and name in ('DINAC','ERA5_celda'),
                                  boot=scheme=='puntual' and name in ('DINAC','ERA5_celda','FIUNA_E10'))
                    if scheme=='puntual':
                        availability.extend(dict(estacion=sid,referencia=name,variable=var,lag=k,
                            n_propio=int(np.isfinite((mat-z)[:,i]).sum()),n_comun=int(np.isfinite(mat-z).all(axis=1).sum()))
                            for i,k in enumerate(SHIFTS))
                # Mismas filas FIUNA entre candidatos. La referencia interpolada es solo sensibilidad.
                if name in ('DINAC','ERA5_celda') and not diff:
                    x=base.reindex(anchor).to_numpy()[:,None]
                    dense=obs.resample('5min').asfreq().interpolate(limit=11,limit_area='inside')
                    valid=(obs.notna()&obs.shift(-1).notna()).reindex(dense.index.floor('h'),fill_value=False).to_numpy()
                    dense=dense.where(valid | ((dense.index.minute==0)&dense.index.isin(obs.dropna().index)))
                    mat=sample(dense,anchor,+1)
                    save_profiles(dest,sid,name,var,'identidad_fiuna_ref_lineal',anchor,x,mat,REGIMES)
        # Volcado por estación, permite reanudar o verificar partes.
        for name,rows in zip(('perfiles','minimos','bootstrap'),dest):
            p=a.salida/f'{name}_E{sid:02}.tsv'
            pd.DataFrame(rows).to_csv(p,sep='\t',index=False)
            rows.clear()
    pd.DataFrame(availability).to_csv(a.salida/'soporte_por_lag.tsv',sep='\t',index=False)


if __name__=='__main__':
    main()
