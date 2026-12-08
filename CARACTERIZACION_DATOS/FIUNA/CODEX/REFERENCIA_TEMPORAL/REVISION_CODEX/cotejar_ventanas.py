"""Comprueba ventanas de 2020 con identidad FIUNA y soportes apareados."""
import argparse
from pathlib import Path
import sys
import numpy as np
import pandas as pd


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('carbon',type=Path)
    p.add_argument('salida',type=Path)
    a=p.parse_args()
    sys.path.insert(0,str(a.carbon))
    from evaluar_hipotesis_temporales import (load_dinac_references,load_era5_station_series,
        build_station_hypotheses_df,resolve_fiuna_raw_dir,HYPOTHESES)
    dn=load_dinac_references()['DINAC_2019_2025']
    en,_=load_era5_station_series()
    comp=pd.read_csv(a.carbon/'tablas/bloques_compensatorios_22.tsv',sep='\t')
    cuts=pd.read_csv(a.carbon/'tablas/ajustes_estacionales_red.tsv',sep='\t')
    cases=[
        ('bloque_08mar','2020-03-08 03:00','2020-03-08 05:00'),
        ('marzo_pre','2020-03-09','2020-03-21 23:00'),
        ('marzo_div','2020-03-22','2020-03-23 11:45'),
        ('marzo_post','2020-03-23 14:00','2020-04-07'),
        ('octubre_div','2020-10-03','2020-10-04')]
    result=[]
    for sid in (4,8,9):
        f=build_station_hypotheses_df(resolve_fiuna_raw_dir(),sid,comp,cuts)
        f=f[f.anio_archivo.eq(2020)].copy()
        maps={}
        for h in HYPOTHESES:
            kept=f.dropna(subset=h).drop_duplicates(h)
            idx=pd.DatetimeIndex(kept[h])
            uid=kept.obs_uid.to_numpy()
            vu=kept[['pres_num','temp_num']].to_numpy()
            ix=pd.DataFrame(vu,index=idx,columns=['pres','temp']).sort_index().asfreq('5min')
            previous=pd.Series(uid,index=idx).reindex(idx-pd.Timedelta(hours=1)).to_numpy()
            maps[h]=(idx,uid,ix,previous)
        for ref in ('DINAC','ERA5'):
            obs=dn if ref=='DINAC' else en[sid]
            for var in ('pres','temp','dpres','dtemp'):
                level=not var.startswith('d')
                field=var.removeprefix('d')
                for scheme,end in [('puntual',None),('centrada',25),('izquierda',55)]:
                    by_h={}
                    for h,(idx,uid,ix,prev) in maps.items():
                        hour=idx.minute==0
                        values=ix[field]
                        if end is not None:
                            values=values.rolling(12,min_periods=12).mean()
                            values.index=values.index-pd.Timedelta(minutes=end)
                        if not level:
                            values=values-values.shift(12)
                        by_h[h]=pd.DataFrame(dict(x=values.reindex(idx[hour]).to_numpy(),
                            y=obs[var].reindex(idx[hour]).to_numpy(),prev=prev[hour]),index=uid[hour])
                    j=pd.concat(by_h,axis=1,join='inner')
                    if scheme=='puntual' and not level:
                        # Control más estricto que el original: también la identidad FIUNA previa.
                        prev=j.xs('prev',axis=1,level=1)
                        same=prev.eq(prev.iloc[:,0],axis=0).all(axis=1)
                        j=j[same]
                    j=j.drop(columns='prev',level=1).dropna()
                    for case,lo,hi in cases:
                        raw=f.set_index('obs_uid').dt_raw.reindex(j.index)
                        jj=j[raw.ge(lo)&raw.lt(hi)]
                        if len(jj)<2:continue
                        for h in HYPOTHESES:
                            err=jj[h].x-jj[h].y
                            if level:err=err-err.mean()
                            result.append(dict(referencia=ref,estacion=sid,ventana=case,variable=var,
                                esquema=scheme,hipotesis=h,n=len(err),rmse=np.sqrt(np.mean(err**2))))
    pd.DataFrame(result).to_csv(a.salida/'ventanas_2020_pareadas.tsv',sep='\t',index=False)

if __name__=='__main__':
    main()
