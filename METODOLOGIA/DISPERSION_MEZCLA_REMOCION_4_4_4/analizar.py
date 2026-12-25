"""Resume observaciones, episodios simulados y diagnósticos de deposición para §4.4.4."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from observaciones import (ROOT, START, END, REF_START, REF_END, PM, phase, dinac, fiuna,
                           era5, sha, write, regional)


def quant(data, keys, fields):
    rows=[]
    for key, group in data.groupby(keys,dropna=False,observed=True):
        keys_v = key if isinstance(key,tuple) else (key,)
        for field in fields:
            x=group[field].dropna()
            rows.append(dict(zip(keys,keys_v),variable=field, total=len(group), n=len(x),
                             q25=x.quantile(.25), med=x.median(), q75=x.quantile(.75)))
    return pd.DataFrame(rows)


def metric(group, obs, sim):
    d=(group[sim]-group[obs]).dropna()
    return dict(variable=obs,n=len(d),bias=d.mean(),mae=d.abs().mean(),rmse=(d.pow(2).mean())**.5)


def read_model(folder, label):
    frames=[]
    for path in sorted(folder.glob(f'E*_{label}.tsv')):
        d=pd.read_csv(path,sep='\t').copy().assign(episode=path.name.split('_')[0])
        if 'time' in d:
            d['time']=pd.to_datetime(d.time,utc=True)
        frames.append(d)
    return pd.concat(frames,ignore_index=True) if frames else pd.DataFrame()


def humidity(f, out):
    frames=[]
    for criterion,hum,values in [
        ('c6','hr',PM),('c9','hr_c9',[f'{p}_c9' for p in PM]),
        ('comun_5min','hr_pm25_joint',[f'{p}_joint' for p in PM])]:
        for pm,field in zip(PM,values):
            h=f[['site','id','month','phase',hum,field]].rename(columns={hum:'hr',field:'pm'}).copy()
            if criterion=='comun_5min':
                h['hr']=f[f'hr_{pm}_joint']
            h['stratum']=np.select([h.hr.isna(),h.hr>80],['sin HR','>80%'],default='≤80%')
            frames.append(quant(h,['site','month','phase','stratum'],['pm','hr']).assign(
                criterion=criterion,fraction=pm))
    write(pd.concat(frames),out,'02_fiuna_hr_por_sitio')
    support=quant(f,['site'],['temp','hr','pres','pm1','pm25','pm10','pm25_hr_span_min'])
    write(support,out,'02_fiuna_cobertura')
    # Correlación de rangos centrados dentro de cada mes y fase, con soporte conjunto por par.
    rows=[]
    for (sid,group) in f.groupby(['site','semester']):
        for pm in PM:
            d=group.dropna(subset=['hr',pm]).copy()
            ranks=d.groupby(['month','phase'])[['hr',pm]].rank(pct=True)
            for high in (False,True):
                take=d.hr.le(80) if high else pd.Series(True,index=d.index)
                if high:
                    ranks=d.loc[take].groupby(['month','phase'])[['hr',pm]].rank(pct=True)
                n=int(take.sum())
                rows.append(dict(site=sid[0],semester=sid[1],fraction=pm,support='≤80%' if high else 'conjunto',
                                 n=n,rho_within=ranks.corr().iloc[0,1] if n>=3 else np.nan))
    write(pd.DataFrame(rows),out,'02_fiuna_hr_continua')


def ventilation(f,d,blh,out):
    # DINAC como observación regional única. El mismo viento se asigna a los sitios.
    x=f.merge(d[['time','speed','sector']],on='time',validate='many_to_one')
    x=x.merge(blh[['time','site','blh']],on=['time','site'],validate='one_to_one')
    x['du']=x.groupby(['site','month','phase']).pm25.transform('median')
    x['pm_anom']=x.pm25-x.du
    rows=[]
    for q in (.25,.3333333333):
        wind_q=d.loc[(d.time>=START)&(d.time<END)].groupby(['semester','phase']).speed.quantile(q)
        h_q=x.groupby(['site','semester','phase']).blh.quantile(q)
        wind_ref=x.join(wind_q.rename('wind_q'),on=['semester','phase']).wind_q
        h_ref=x.join(h_q.rename('h_q'),on=['site','semester','phase']).h_q
        x['regime']=np.select([x.speed.isna()|x.blh.isna(),(x.speed<=wind_ref)&(x.blh<=h_ref),
                               x.speed<=wind_ref,x.blh<=h_ref],['indeterminado','ambos bajos',
                              'solo viento bajo','solo BLH baja'],default='ambos por encima')
        rows.append(quant(x,['site','regime'],['pm25','pm_anom','speed','blh']).assign(q=q,sector='todos'))
        if q==.25:
            supported=x.loc[x.sector.notna()].copy()
            rows.append(quant(supported,['site','regime','sector'],['pm_anom']).assign(q=q))
    write(pd.concat(rows),out,'03_ventilacion_y_pm')
    # Diferencia de medianas con remuestreo común de semanas de calendario.
    rng=np.random.default_rng(444)
    boot=[]
    for (site,), group in x.groupby(['site']):
        keep=group.loc[group.regime.isin(['ambos bajos','ambos por encima'])].dropna(subset=['pm_anom'])
        for width in (7,14):
            block=((keep.time-START).dt.days//width)
            by_block={k:(g.loc[g.regime.eq('ambos bajos'),'pm_anom'].to_numpy(),
                         g.loc[g.regime.eq('ambos por encima'),'pm_anom'].to_numpy())
                      for k,g in keep.groupby(block)}
            if not by_block:
                continue
            def contrast(indices):
                low=np.concatenate([by_block[i][0] for i in indices])
                high=np.concatenate([by_block[i][1] for i in indices])
                return np.median(low)-np.median(high) if len(low) and len(high) else np.nan
            blocks=list(by_block)
            observed=contrast(blocks)
            estimates=[contrast(rng.choice(blocks,size=len(blocks))) for _ in range(499)]
            boot.append(dict(site=site,q=q,days=width,blocks=len(blocks),difference=observed,
                             bound_low=np.nanquantile(estimates,.025),bound_high=np.nanquantile(estimates,.975)))
    write(pd.DataFrame(boot),out,'03_sensibilidad_bloques')


def transition(f,d,out):
    d=d.set_index('time').sort_index()
    pre=d[['u','v']].where(d.speed>=.5).shift(1).rolling(3,min_periods=3).mean()
    post=d[['u','v']].where(d.speed>=.5).rolling(3,min_periods=3).mean().shift(-2)
    angle=lambda a: np.degrees(np.arctan2(-a.u,-a.v))
    delta=(angle(post)-angle(pre)+180)%360-180
    coherence=(np.hypot(pre.u,pre.v)>=1)&(np.hypot(post.u,post.v)>=1)
    candidates=delta.loc[(delta.abs()>=90)&coherence&(delta.index>=START+pd.Timedelta(hours=3))&
                         (delta.index<END-pd.Timedelta(hours=2))]
    events=[]
    for t in candidates.index:
        if not events or t-events[-1]>=pd.Timedelta(hours=24):
            events.append(t)
    rows=[]
    fi=f.pivot(index='time',columns='site',values='pm25').sort_index()
    delta_pm=fi.rolling(3,min_periods=3).mean().shift(-2)-fi.shift(1).rolling(3,min_periods=3).mean()
    eligible=delta.loc[(delta.abs()<30)&coherence].index.intersection(fi.index)
    # Controles del mismo mes y hora UTC, distantes de todo candidato de giro fuerte.
    elapsed=np.array([min(abs(t-event) for event in events).total_seconds() for t in eligible]) if events else np.zeros(len(eligible))
    eligible=eligible[elapsed>=86400]
    labels=eligible.strftime('%Y-%m-%H')
    for t in events:
        controls=eligible[labels==t.strftime('%Y-%m-%H')]
        for site,value in delta_pm.loc[t].items():
            control=delta_pm.loc[controls,site].dropna()
            rows.append(dict(time=t,site=site,turn_deg=delta.loc[t],pm_change=value,
                             controls_n=len(control),control_median=control.median(),
                             diff=value-control.median()))
    write(pd.DataFrame(rows),out,'04_transiciones_DINAC')


def model_diagnostics(folder,f,d,blh,out):
    w=read_model(folder,'wrf')
    windows=pd.read_csv(ROOT/'ventanas.csv').set_index('episode')
    episodes=[f'E{n:02}' for n in range(1,11)]
    if set(w.episode)!=set(episodes):
        raise ValueError(f'Episodios incompletos: {sorted(set(episodes)-set(w.episode))}')
    if w.duplicated(['episode','time','site']).any():
        raise ValueError('WRF duplicado')
    inventory=read_model(folder,'inventory')
    metadata=read_model(folder,'depmeta')
    write(inventory,out,'05_modelos_procedencia')
    write(metadata.drop_duplicates(),out,'08_dep_metadatos')
    w=w.sort_values(['episode','site','time'])
    w['hr']=w.hr.where(w.hr.between(0,100,inclusive='right'))
    w['speed']=np.hypot(w.u,w.v)
    w['dir']=(np.degrees(np.arctan2(-w.u,-w.v))+360)%360
    g=w.groupby(['episode','site'])
    successor=(g.time.shift(-1)-w.time)==pd.Timedelta(hours=1)
    continu=(g.simulation.shift(-1)==w.simulation)&w.bucket_mm.le(0)&g.bucket_mm.shift(-1).le(0)
    rain_fields=['RAINC','RAINNC','RAINSH']
    increments=g[rain_fields].shift(-1)-w[rain_fields]
    usable=successor&continu&increments.ge(-1e-4).all(axis=1)
    w['rain']=increments[['RAINC','RAINNC']].clip(lower=0).sum(axis=1,min_count=2).where(usable)
    w['rainsh']=increments.RAINSH.clip(lower=0).where(usable)
    for key in ('u','v','PBLH','temp','hr'):
        w[f'{key}_interval']=((w[key]+g[key].shift(-1))/2).where(successor)
    end=pd.to_datetime(w.episode.map(windows.window_end_exclusive),utc=True)
    w=phase(w.loc[w.time<end].copy())
    w['warmup']=w.time-pd.to_datetime(w.episode.map(windows.window_start),utc=True)<pd.Timedelta(days=1)
    coverage=quant(w,['episode','site'],['PBLH','speed','temp','hr','rain','rainsh'])
    coverage['expected']=coverage.episode.map(
        lambda e:(pd.Timestamp(windows.loc[e,'window_end_exclusive'])-pd.Timestamp(windows.loc[e,'window_start'])).days*24)
    write(coverage,out,'05_wrf_cobertura')
    geo=w[['episode','site','cell_lat','cell_lon','distance_km','HGT']].drop_duplicates()
    geo['delta_h_86218']=geo.HGT.where(geo.site.eq('86218'))-101
    write(geo,out,'05_wrf_celdas')
    paired=w.loc[w.site.eq('86218')].merge(d[['time','temp','rhum','speed','wdir','u','v']],
                on='time',suffixes=('_wrf','_obs'),validate='many_to_one')
    metrics=[]
    for (e,), group in paired.groupby(['episode']):
        for warm,sl in [('todo',group),('sin24h',group.loc[~group.warmup])]:
            for obs,sim in [('temp_obs','temp_wrf'),('rhum','hr'),('speed_obs','speed_wrf'),
                            ('u_obs','u_wrf'),('v_obs','v_wrf')]:
                metrics.append(dict(episode=e,support=warm,**metric(sl,obs,sim)))
            for threshold in (0,.5,1):
                sub=sl.loc[(sl.speed_wrf>threshold)&(sl.speed_obs>threshold)].copy()
                sub['angular_error']=(sub['dir']-sub['wdir']+180)%360-180
                direction=sub.angular_error.dropna()
                metrics.append(dict(episode=e,support=warm,variable=f'dirección >{threshold:g}',
                    n=len(direction),bias=np.degrees(np.arctan2(np.sin(np.deg2rad(direction)).mean(),
                    np.cos(np.deg2rad(direction)).mean())),mae=direction.abs().mean()))
    write(pd.DataFrame(metrics),out,'06_wrf_dinac_pares')
    b=w.merge(blh[['time','site','blh']],on=['site','time'],how='left',validate='many_to_one')
    b['PBLH_menos_blh']=b.PBLH-b.blh
    z=b.loc[b.site.isin(['86218','Asuncion'])]
    write(quant(z,['episode','site','phase','warmup'],['PBLH','blh','PBLH_menos_blh']),out,'06_capa_limite_pares')
    b['speed_interval']=np.hypot(b.u_interval,b.v_interval)
    b['vent_instant']=b.PBLH*b.speed
    b['vent_interval']=b.PBLH_interval*b.speed_interval
    f2=b.merge(f[['time','site','pm25','hr','temp','pres']],on=['site','time'],suffixes=('_wrf','_fiuna'),
               validate='many_to_one')
    for variable in ('temp','hr'):
        f2[f'{variable}_diff_interval']=f2[f'{variable}_interval']-f2[f'{variable}_fiuna']
        f2[f'{variable}_diff_nominal']=f2[f'{variable}_wrf']-f2[f'{variable}_fiuna']
    write(quant(f2,['episode','site'],['pm25','temp_diff_interval','hr_diff_interval',
          'temp_diff_nominal','hr_diff_nominal','vent_instant','vent_interval']),out,'06_wrf_fiuna')
    p=read_model(folder,'profile')
    p=p.merge(w.loc[w.site.eq('86218'),['episode','time','PBLH','HFX','UST','speed','warmup']],
              on=['episode','time'],validate='many_to_one')
    p=p.loc[p.top.gt(0)].copy()
    p['height_weight']=(np.minimum(p.top,p.PBLH)-p.bottom.clip(lower=0)).clip(lower=0)
    p['u_weight']=p.u*p.height_weight
    p['v_weight']=p.v*p.height_weight
    p['pressure_hpa']=p.pressure_pa/100
    lower=p.loc[p.level.eq(1)].set_index(['episode','time'])
    upper=p.loc[p.level.eq(4)].set_index(['episode','time'])
    summary=lower[['z','theta_v','temp','rh','condensate','u','v','PBLH','HFX','UST','speed','warmup','tke']].join(
        upper[['z','theta_v','temp','rh','condensate','u','v']].add_suffix('_4'))
    summary['dz']=summary.z_4-summary.z
    summary['dtheta_v']=summary.theta_v_4-summary.theta_v
    summary['gradient']=1000*summary.dtheta_v/summary.dz.where(summary.dz>0)
    summary['dtemp']=summary.temp_4-summary.temp
    shear=(summary.u_4-summary.u)**2+(summary.v_4-summary.v)**2
    p['cloud_or_sat']=p.condensate.gt(1e-6)|p.rh.ge(95)
    humid=p.loc[p.level.le(4)].groupby(['episode','time']).cloud_or_sat.any()
    summary['near_saturation']=humid
    summary['Ri_b']=(9.81*summary.dz*summary.dtheta_v/summary.theta_v/shear).where(
        (shear>=.25)&(summary.dz>0)&~summary.near_saturation.fillna(True))
    weights=p.groupby(['episode','time'])[['height_weight','u_weight','v_weight']].sum(min_count=1)
    summary['resolved_pbl_above_level1']=summary.PBLH.gt(summary.z)
    summary['stable_resolved']=summary.dtheta_v.gt(0)&summary.dz.gt(0)&~summary.near_saturation.fillna(True)
    summary['vent_layer']=np.hypot(weights.u_weight,weights.v_weight).where(np.isclose(weights.height_weight,summary.PBLH,atol=2))
    summary['vent_surface']=summary.PBLH*summary.speed
    summary=phase(summary.reset_index())
    write(quant(summary,['episode','phase','warmup'],['z','dz','gradient','dtemp','Ri_b','PBLH','HFX',
                'UST','tke','vent_surface','vent_layer']),out,'07_wrf_perfiles_resumen')
    flags=summary.groupby(['episode','phase']).agg(n=('time','size'),inversion=('dtemp',lambda x:x.gt(0).sum()),
                    sat=('near_saturation','sum'),ri=('Ri_b','count'),
                    pbl_above_z1=('resolved_pbl_above_level1','sum'),stable_resolved=('stable_resolved','sum')).reset_index()
    write(flags,out,'07_wrf_perfiles_soporte')
    # Lluvia simulada por celda. Cada acumulado queda acompañado de su soporte.
    rain=w.groupby(['episode','site']).agg(hours=('rain','count'), wet_hours=('rain',lambda x:(x>0).sum()),
               total_mm=('rain',lambda x:x.sum(min_count=1)),shallow_positive=('rainsh',lambda x:(x>0).sum())).reset_index()
    write(rain,out,'07_wrf_lluvia')
    dep=read_model(folder,'dep')
    chem=read_model(folder,'chem')
    cases={'E03':pd.Timestamp('2019-09-10 00:00Z'),'E05':pd.Timestamp('2019-10-02 08:00Z')}
    cuts=[]
    for e,t in cases.items():
        sub=w.loc[w.episode.eq(e)&w.site.eq('Asuncion')].set_index('time')
        met=d.set_index('time')
        for lag in [-6,-3,0,3,6]:
            now=t+pd.Timedelta(hours=lag)
            row=sub.loc[now]
            recent=sub.loc[(sub.index>=now-pd.Timedelta(hours=3))&(sub.index<now),'rain']
            observed=f.loc[f.time.eq(now),'pm25']
            ch=chem.loc[chem.episode.eq(e)&chem.time.eq(now-pd.Timedelta(minutes=30)),'pm25_first']
            cuts.append(dict(episode=e,time=now,lag=lag,wrf_temp=row.temp,wrf_psfc=row.PSFC/100,
                wrf_pblh=row.PBLH,wrf_u=row.u,wrf_v=row.v,wrf_rain_3h=recent.sum(min_count=3),
                dinac_temp=met.loc[now,'temp'],dinac_mslp=met.loc[now,'pres'],
                dinac_wspeed=met.loc[now,'speed'],dinac_wdir=met.loc[now,'wdir'],
                fiuna_n=observed.count(),fiuna_median_pm25=observed.median() if observed.count()>=6 else np.nan,
                chimere_pm25_first=ch.iloc[0] if len(ch)==1 else np.nan))
    write(pd.DataFrame(cuts),out,'07_casos_transicion')
    return w,p,dep,chem


def deposition_tables(dep,w,out):
    if dep.empty:
        raise ValueError('Falta diagnóstico de deposición')
    if dep.duplicated(['episode','time']).any():
        raise ValueError('Fechas CHIMERE repetidas')
    for key in ('start_bound','end_bound'):
        dep[key]=pd.to_datetime(dep[key],utc=True)
    day_windows=pd.read_csv(ROOT/'ventanas.csv').set_index('episode')
    window_start=pd.to_datetime(dep.episode.map(day_windows.window_start),utc=True)
    window_end=pd.to_datetime(dep.episode.map(day_windows.window_end_exclusive),utc=True)
    dep['clock_ok']=dep.support.eq('bounds_6h')&dep.time.eq(dep.end_bound)&dep.start_bound.ge(window_start)&dep.end_bound.le(window_end)
    offset=dep.time.dt.hour.isin([0,6,12,18])&dep.time.dt.minute.eq(0)&dep.time.dt.second.eq(0)
    nominal_start=dep.time-pd.Timedelta(hours=6)
    dep['nominal_6h']=offset&nominal_start.ge(window_start)&dep.time.le(window_end)
    dep['shared_day']=dep.episode.eq('E03')&dep.time.gt(pd.Timestamp('2019-09-12T00Z'))
    rec=w.loc[w.site.eq('Asuncion')].copy()
    rec['end_bound']=rec.time.dt.floor('6h')+pd.Timedelta(hours=6)
    wr=rec.groupby(['episode','end_bound']).rain.agg(wrf_rain_n='count',wrf_rain=lambda x:x.sum(min_count=6)).reset_index()
    dep=dep.merge(wr.rename(columns={'end_bound':'time'}),on=['episode','time'],how='left',validate='many_to_one')
    rain_name='topc' if 'topc' in dep else 'topc_dep'
    vars_=[x for x in dep.columns if x.endswith(('aerbinDRY','aerbinWET','gasDRY','gasWET'))]
    bins=[x for x in dep.columns if '_aerbin' in x and x[-2:].isdigit()]+[x for x in dep.columns if x.startswith('vaero_')]
    rows=[]
    for (ep, valid, nominal), g in dep.groupby(['episode','clock_ok','nominal_6h']):
        for field in [rain_name,'wrf_rain','aerr']+vars_+bins:
            if field not in g: continue
            vals=g[field]
            pos=vals.gt(0)
            wet=g[rain_name].gt(0)&g[rain_name].notna()
            zero=g[rain_name].eq(0)
            rows.append(dict(episode=ep,clock_verified=valid,nominal_6h=nominal,variable=field,n=vals.count(),
                positive=int(pos.sum()),negative=int(vals.lt(0).sum()),maximum=vals.max(),
                median=vals.median(),positive_with_topc=int((pos&wet).sum()),
                positive_with_zero_topc=int((pos&zero).sum())))
    write(pd.DataFrame(rows),out,'08_dep_especies_y_bins')
    write(dep[['episode','time','start_bound','end_bound','clock_ok','nominal_6h','shared_day','y','x','distance_km',
                rain_name,'wrf_rain_n','wrf_rain']+[v for v in vars_ if v.startswith(('BCAR','OCAR','PPM','DUST','O3'))]],
          out,'08_dep_intervalos_6h')
    joined=[]
    for (e,), group in dep.groupby(['episode']):
        for precipitation in (rain_name,'wrf_rain'):
            for species in ('DUST','BCAR','OCAR','PPM'):
                part=group.loc[group.nominal_6h&~group.shared_day,[precipitation,f'{species}_aerbinWET']].dropna()
                water=part[precipitation]
                deposition=part[f'{species}_aerbinWET']
                joined.append(dict(episode=e,precipitation=precipitation,species=species,n=len(part),
                    wet_intervals=water.gt(0).sum(),wet_positive=(deposition.gt(0)&water.gt(0)).sum(),
                    zero_positive=(deposition.gt(0)&water.eq(0)).sum(),spearman=part.corr(method='spearman').iloc[0,1]))
    write(pd.DataFrame(joined),out,'08_dep_coocurrencia')
    return dep


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('models',type=Path)
    ap.add_argument('out',type=Path)
    ap.add_argument('--investigacion',type=Path,default=Path.home()/'investigacion_tesis')
    ap.add_argument('--tesis-data',type=Path,default=Path.home()/'tesis/data')
    ap.add_argument('--curated',type=Path,default=Path.home()/'pm25_ml_experiment')
    args=ap.parse_args()
    out=args.out
    out.mkdir(exist_ok=True,parents=True)
    dinac_path=args.tesis_data/'meteostat_2019_2020/estaciones/86218_2019_2020.csv.gz'
    hourly=args.investigacion/'CARACTERIZACION_DATOS/FIUNA/CARACTERIZACION_OBSERVACIONAL_MULTIFRACCION_DESARROLLO_2A/productos/horario_desarrollo_2A.parquet'
    raw=args.curated/'02_data_intermediate/sensores_bajo_costo/fiuna_intermedio_propio_v1/D'
    longpath=args.curated/'03_data_curated/era5_blh_asu_hourly.parquet'
    d=dinac(dinac_path)
    f, f_provenance=fiuna(hourly,raw)
    targets=pd.read_csv(ROOT/'estaciones_fiuna.tsv',sep='\t').assign(site=lambda x:'Estacion'+x.id.astype(str))
    targets=pd.concat([targets,pd.DataFrame([dict(site='86218',latitud=-25.2667,longitud=-57.6333),
        dict(site='H1',latitud=-25.30,longitud=-57.63),
        dict(site='BLH_largo',latitud=-25.25,longitud=-57.5),dict(site='Asuncion',latitud=-25.2867,longitud=-57.6470)])])
    blh,long,cross,e_provenance=era5(args.tesis_data/'era5/raw/surface',longpath,targets)
    inventory=[dict(family=family,path=str(path),size=path.stat().st_size,sha256=sha(path))
               for family,path in [('DINAC',dinac_path),('FIUNA_horario_desarrollo',hourly),('ERA5_largo',longpath)]]
    write(pd.DataFrame(inventory+f_provenance+e_provenance),out,'00_observaciones_procedencia')
    fields=['speed','wdir','u','v','temp','rhum','dwpt','prcp']
    write(quant(d,['month'],fields),out,'01_DINAC_cobertura')
    write(quant(d,['semester','hour'],fields[:-1]),out,'01_DINAC_ciclo')
    distribution=d.assign(category=np.select([d.speed.isna(),d.speed.eq(0),d.speed.lt(.5),d.sector.isna()],
       ['sin rapidez','calma exacta','rapidez <0,5','sin dirección'],default=d.sector.fillna(-1).astype(int).astype(str)))
    prior=(distribution.time-distribution.time.shift()).eq(pd.Timedelta(hours=1))
    distribution['sector_pair']=prior&distribution.sector.notna()&distribution.sector.shift().notna()
    distribution['same_sector']=distribution.sector_pair&distribution.sector.eq(distribution.sector.shift())
    write(distribution.groupby(['semester','phase','category']).agg(n=('time','size'),
       consecutive_pairs=('sector_pair','sum'),same_sector=('same_sector','sum')).reset_index(),out,'01_DINAC_viento')
    write(quant(blh.loc[blh.site.eq('H1')],['semester','hour'],['blh']),out,'03_ERA5_ciclo')
    write(quant(long.assign(month_utc=long.time.dt.strftime('%Y-%m')),['month_utc'],['blh_m']),out,'03_ERA5_serie_larga')
    cells=[]
    for site, pair in cross.groupby('site'):
        cells.append(dict(site=site,n=len(pair),n_valid=int(pair['diff'].count()),
            max_abs=pair['diff'].abs().max(),median_abs=pair['diff'].abs().median(),
            same_cell=int((pair.lat.eq(pair.era5_latitude)&pair.lon.eq(pair.era5_longitude)).sum()),
            lat=float(pair.lat.iloc[0]),lon=float(pair.lon.iloc[0]),
            lat_long=float(pair.era5_latitude.iloc[0]),lon_long=float(pair.era5_longitude.iloc[0])))
    write(pd.DataFrame(cells),out,'03_ERA5_cotejo')
    humidity(f,out)
    ventilation(f,d,blh,out)
    transition(f,d,out)
    regional(args.investigacion/'CARACTERIZACION_DATOS/DINAC/CODEX/ESTACIONES_REGIONALES.tsv',
             dinac_path.parent,out)
    w,p,dep,chem=model_diagnostics(args.models,f,d,blh,out)
    dep=deposition_tables(dep,w,out)
    from figuras import plot_all
    plot_all(out,args.models,d,f,blh,w,p,dep,chem)


if __name__=='__main__':
    main()
