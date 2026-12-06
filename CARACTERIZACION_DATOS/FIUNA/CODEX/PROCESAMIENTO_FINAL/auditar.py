"""Reconstruye CorrectionCalculation sin Internet, dejando tablas y extractos aislados."""
import argparse
import hashlib
import json
from pathlib import Path
import platform

import numpy as np
import pandas as pd
import pytz

T, S = 'DATETIME_UTC', 'STATION_CODE'
PM = ['MP2.5','MP10']
METEO = ['TEMPERATURE','RELATIVE_HUMIDITY']
VARS = PM + METEO + ['ATMOSPHERIC_PRESSURE']
BASE = ['MP1', *VARS, 'BATTERY_LEVEL']
ZONE = pytz.timezone('America/Asuncion')
STEP = pd.Timedelta(minutes=5)
LIMIT = 36
BREAKS = {
    'MP2.5': [(0,12.0),(12.1,35.4),(35.5,55.4),(55.5,150.4),(150.5,250.4),(250.5,500.4)],
    'MP10': [(0,54),(55,154),(155,254),(255,354),(355,424),(425,604)],
}
INDEX = [(0,50),(51,100),(101,150),(151,200),(201,300),(301,500)]
LABELS = ['Good','Moderate','Unhealthy for Sensitive Groups','Unhealthy','Very Unhealthy','Hazardous']


def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def load(path):
    f = pd.read_csv(path, float_precision='round_trip', dtype={S:'category'})
    f[T] = pd.to_datetime(f[T], utc=True)
    return f


def aqi(avg, variable):
    avg = avg.to_numpy()
    out = np.full(len(avg), np.nan)
    remaining = np.isfinite(avg) & (avg >= 0)
    for j, ((lo,hi),(il,ih)) in enumerate(zip(BREAKS[variable],INDEX)):
        mask = remaining & ((avg <= hi) | (j == 5))
        out[mask] = ((ih-il)/(hi-lo))*(avg[mask]-lo)+il
        remaining &= ~mask
    rounded = np.round(out)
    cats = np.full(len(avg),'No data',dtype=object)
    ok = ~np.isnan(rounded)
    cats[ok] = np.array(LABELS,dtype=object)[np.searchsorted([50,100,150,200,300], rounded[ok])]
    return rounded,cats


def gap_details(series):
    """Longitud original, distancias a los bordes y tipo de cada corrida nula."""
    missing = series.isna().to_numpy()
    edge = np.flatnonzero(np.diff(missing.astype(int),prepend=0,append=0))
    starts, ends = edge[::2],edge[1::2]
    lens = ends-starts
    p = np.flatnonzero(missing)
    start, end = np.repeat(starts,lens), np.repeat(ends,lens)
    kind = np.select(
        [(start==0)&(end==len(series)),start==0,end==len(series)],
        ['todo_nulo','inicial','terminal'],default='interior')
    return p, start, end, kind


def verify_gaps(series, interp, years, station, var):
    p, start, end, kind = gap_details(series)
    old = series.to_numpy()
    new = interp.to_numpy()[p]
    eligible = ((start>0)&(p-start<LIMIT)) | ((end<len(old))&(end-p<=LIMIT))
    assert np.array_equal(eligible, pd.notna(new))
    left = old[np.maximum(start-1,0)]
    right = old[np.minimum(end,len(old)-1)]
    linear = left+(right-left)*(p-start+1)/(end-start+1)
    check = np.select([kind=='inicial',kind=='terminal'],[right,left],default=linear)
    assert np.allclose(check[eligible],new[eligible],atol=1e-12,rtol=1e-14)
    intro = p == start
    ts = series.index
    duration = end-start
    gap = pd.DataFrame(dict(
        estacion=station,variable=var,anio=years[p],tipo=kind,filas_hueco=duration,
        minutos_hueco=5*duration,marcas=1,
        inicios_hueco=intro.astype(int),reconstruidos=eligible.astype(int),
        con_ancla_posterior=(eligible&(end<len(old))).astype(int),
        nulos_restantes=(~eligible).astype(int)))
    keys = list(gap)[:6]
    by = gap.groupby(keys,sort=True,as_index=False).sum()
    ids = np.flatnonzero(intro & (duration > LIMIT))
    long = pd.DataFrame(dict(estacion=station,variable=var,inicio=ts[p[ids]],
        fin=ts[end[ids]-1],filas=duration[ids],tipo=kind[ids]))
    if len(long):
        long['reconstruidos'] = [
            int(eligible[i:i+d].sum()) for i,d in zip(ids,duration[ids])]
    return by,long


def same_numeric(x,y,station,col):
    x, y = np.asarray(x,float),np.asarray(y,float)
    both = np.isfinite(x)&np.isfinite(y)
    exact = (x==y)|(np.isnan(x)&np.isnan(y))
    tolerance = np.isclose(x,y,rtol=2e-14,atol=1e-11,equal_nan=True)
    return dict(estacion=station,columna=col,n=len(x),comparables=int(both.sum()),
        diferencias_exactas=int((~exact).sum()),diferencias_tolerancia=int((~tolerance).sum()),
        diferencias_nulos=int((np.isnan(x)^np.isnan(y)).sum()),
        diferencia_maxima=float(np.max(np.abs(x[both]-y[both]))) if both.any() else 0.)


def granular(frame):
    both = frame[['a','b']].notna().all(axis=1)
    diff = frame.b-frame.a
    return dict(filas=len(frame),pares=int(both.sum()),ceros_par=int((frame.a.eq(0)&frame.b.eq(0)).sum()),
        iguales_positivos=int((frame.a.eq(frame.b)&frame.a.gt(0)).sum()),
        inversiones=int(diff.lt(0).sum()),mediana_diferencia=diff.median(),
        p90_diferencia=diff.quantile(.9), media_pm25=frame.a.mean())


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('deposito',type=Path)
    p.add_argument('ventanas',type=Path)
    p.add_argument('articulo',type=Path)
    p.add_argument('salida',type=Path)
    p.add_argument('--meteo-local',type=Path)
    args = p.parse_args()
    root, out = args.deposito.resolve(), args.salida.resolve()
    if out.is_relative_to(root): p.error('La salida debe estar fuera del depósito.')
    out.mkdir(parents=True,exist_ok=True)
    inter = root/'data/intermediate/processed_data.csv'
    final = root/'data/final/processed_final_20251216_173316.csv'
    source, pub = load(inter),load(final)
    assert not source.duplicated([T,S]).any() and not pub.duplicated([T,S]).any()
    permutation = pd.concat([source[source[S]!='Estacion11'],source[source[S]=='Estacion11']])
    assert permutation[[T,S]].reset_index(drop=True).equals(pub[[T,S]])
    moved = int(np.count_nonzero(permutation.index.to_numpy()!=np.arange(len(source))))
    windows = pd.read_csv(args.ventanas,sep='\t')
    tables = {}
    def add(name, rows):
        tables.setdefault(name,[]).append(rows if isinstance(rows,pd.DataFrame) else pd.DataFrame([rows]))
    hashes = [inter,final,root/'notebooks/CorrectionCalculation.ipynb',root/'notebooks/Map.ipynb',
              args.articulo,args.ventanas]
    if args.meteo_local: hashes.append(args.meteo_local)
    for path in hashes:
        add('insumos',dict(archivo=str(path),bytes=path.stat().st_size,sha256=sha(path)))
    for station in source[S].unique():
        print(station,flush=True)
        x = source.loc[source[S]==station].set_index(T).sort_index()
        y = pub.loc[pub[S]==station].set_index(T).sort_index()
        assert x.index.equals(y.index)
        assert (x.index.to_series().diff().iloc[1:] == STEP).all()
        local = x.index.tz_convert(ZONE).tz_localize(None)
        years = local.year.to_numpy()
        pred = x[BASE].copy()
        if station=='Estacion11':
            for col in METEO:
                pred[col] = pred[col].fillna(y[col])  # Recuperación condicionada del insumo publicado, no obtención independiente.
                met = pred[col]
                direct = x[col].isna() & y[col].notna()
                hour = met[met.index.minute==0]
                # Comprueba si se reproduce la malla publicada usando sus anclas horarias.
                derived = hour.resample('5min').interpolate(method='linear').reindex(met.index)
                cmp = same_numeric(derived[direct],met[direct],station,col)
                add('meteo_desde_anclas_publicadas',cmp | dict(primer_horario=hour.first_valid_index(),
                    ultimo_horario=hour.last_valid_index(),n_horas=int(hour.count())))
                if args.meteo_local:
                    h = pd.read_csv(args.meteo_local,index_col=0,parse_dates=True,float_precision='round_trip')
                    h.index = pd.to_datetime(h.index,utc=True)
                    cache5 = h.resample('5min').interpolate(method='linear').reindex(met.index)
                    ec = 'temp' if col=='TEMPERATURE' else 'rhum'
                    wsp = direct & cache5[ec].notna()
                    for year in sorted(set(years[wsp])):
                        mask = wsp & (years==year)
                        add('meteo_cache_vs_publicado',same_numeric(cache5.loc[mask,ec],met[mask],station,col) | dict(anio=int(year)))
        for col in BASE:
            if station=='Estacion11' and col in METEO:
                # Excluye del cotejo independiente la parte recuperada del CSV final.
                known = x[col].notna() | y[col].isna()
                add('cotejo_columnas',same_numeric(x.loc[known,col],y.loc[known,col],station,col) | dict(modo='base observable'))
            else:
                add('cotejo_columnas',same_numeric(pred[col],y[col],station,col) | dict(modo='independiente'))
        augmented = pred.copy()
        for col in VARS:
            ic = col+'_INTERPOLATED'
            pred[ic] = augmented[col].interpolate(method='linear',limit=LIMIT,limit_direction='both')
            grouped, long = verify_gaps(augmented[col],pred[ic],years,station,col)
            add('huecos_por_duracion',grouped)
            if len(long): add('huecos_mayores_3h',long)
            mode = 'condicionado meteorologia publicada' if station=='Estacion11' and col in METEO else 'independiente'
            add('cotejo_columnas',same_numeric(pred[ic],y[ic],station,ic) | dict(modo=mode))
        for col in VARS:
            for year in sorted(set(years)):
                sel = years==year
                after = pred[col+'_INTERPOLATED']
                add('reconstrucciones_anuales',dict(estacion=station,anio=int(year),variable=col,filas=int(sel.sum()),
                    nulos_intermedio=int((sel & x[col].isna()).sum()),
                    suplementados=int((sel & x[col].isna() & augmented[col].notna()).sum()),
                    interpolados=int((sel & augmented[col].isna() & after.notna()).sum()),
                    nulos_final=int((sel & after.isna()).sum())))
        rh = pred['RELATIVE_HUMIDITY_INTERPOLATED']
        for col in PM:
            ic, cc = col+'_INTERPOLATED',col+'_CORRECTED'
            active = (rh>80) & pred[ic].notna()
            pred[cc] = pred[ic].where(~active,pred[ic]/np.exp(.25*(rh-40)))
            avg = pred[ic].rolling(288,center=True,min_periods=144).mean()
            ac, cat = 'AQI_'+col.replace('MP','PM'), 'CATEGORIA_AQI_'+col.replace('MP','PM')
            pred[ac],pred[cat] = aqi(avg,col)
            for compare in (cc,ac):
                mode = 'condicionado meteorologia publicada' if station=='Estacion11' and compare==cc else 'independiente'
                add('cotejo_columnas',same_numeric(pred[compare],y[compare],station,compare) | dict(modo=mode))
            eq = pred[cat].eq(y[cat])
            add('cotejo_columnas',dict(estacion=station,columna=cat,n=len(eq),comparables=len(eq),
                diferencias_exactas=int((~eq).sum()),diferencias_tolerancia=int((~eq).sum()),
                diferencias_nulos=0,diferencia_maxima=0.,modo='independiente'))
            for year in sorted(set(years)):
                sel = years==year
                ratios = (pred[cc]/pred[ic])[active & sel & pred[ic].gt(0)]
                correct_avg = pred[cc].rolling(288,center=True,min_periods=144).mean()
                other_aqi,_ = aqi(correct_avg,col)
                other_aqi = pd.Series(other_aqi,index=y.index)
                both = pred[ac].notna() & other_aqi.notna() & sel
                add('correccion_y_aqi',dict(estacion=station,anio=int(year),variable=col,
                    activas=int((active&sel).sum()),activas_positivas=len(ratios),
                    activas_cero=int((active&sel&pred[ic].eq(0)).sum()),
                    hr_ausente_pm_disponible=int((sel & rh.isna()&pred[ic].notna()).sum()),
                    factor_min=ratios.min(),factor_mediano=ratios.median(),factor_max=ratios.max(),
                    aqi_disponible=int((sel&pred[ac].notna()).sum()),
                    aqi_comparable_base_corregida=int(both.sum()),
                    aqi_distinto_base_corregida=int((both&other_aqi.ne(pred[ac])).sum())))
            pred[ic+'_24H_AVG'] = avg
        if station=='Estacion10':
            # Perfil del mayor corte continuo previo; conserva toda la resolución.
            g = (local>=pd.Timestamp('2020-10-22 06:00')) & (local<pd.Timestamp('2020-11-23 00:00'))
            add('ejemplos_series', trace(x,y,pred,local,g,station,'hueco_largo'))
        if station=='Estacion3':
            for name,a,b in [('periodico','2020-07-14','2020-07-14 08:00'),
                             ('ceros','2021-11-29 03:00','2021-11-29 14:00')]:
                g = (local>=pd.Timestamp(a)) & (local<pd.Timestamp(b))
                add('ejemplos_series', trace(x,y,pred,local,g,station,name))
        for w in windows.itertuples():
            if int(station.removeprefix('Estacion')) != w.estacion: continue
            anchor = pd.Timestamp(w.ancla)
            g = (local>=anchor-pd.Timedelta(hours=12)) & (local<anchor+pd.Timedelta(hours=12))
            add('ejemplos_series',trace(x,y,pred,local,g,station,w.episodio))
            for days in (7,14):
                for side, g in [('antes',(local>=anchor-pd.Timedelta(days=days))&(local<anchor)),
                                ('despues',(local>=anchor)&(local<anchor+pd.Timedelta(days=days)))]:
                    for name,frame,suffix in [('intermedio',x,''),('interpolado',y,'_INTERPOLATED'),
                                              ('corregido',y,'_CORRECTED')]:
                        vals = frame.loc[g,[c+suffix for c in PM]].set_axis(['a','b'],axis=1)
                        add('transiciones',dict(estacion=station,ancla=anchor,episodio=w.episodio,
                              dias=days,tramo=side,etapa=name) | granular(vals))
        for yr in sorted(set(years)):
            g = years==yr
            for name,frame,suffix in [('intermedio',x,''),('interpolado',y,'_INTERPOLATED'),
                                      ('corregido',y,'_CORRECTED')]:
                vals = frame.loc[g,[c+suffix for c in PM]].set_axis(['a','b'],axis=1)
                pp = frame.loc[g,'MP1']
                add('granulometria_anual',dict(estacion=station,anio=int(yr),etapa=name,
                    ceros_triples=int((vals.a.eq(0)&vals.b.eq(0)&pp.eq(0)).sum()),
                    inversiones_pm1_pm25=int((pp>vals.a).sum()),
                    pm25_ceros=int(vals.a.eq(0).sum()),pm10_ceros=int(vals.b.eq(0).sum())) | granular(vals))
        # Identificar huecos crudos de cuatro marcas a partir del inventario intermedio cotejado.
        if 2020 in years:
            gaps = x.WAS_MISSING
            pos, start, end, kind = gap_details(pd.Series(np.where(gaps,np.nan,0.),index=x.index))
            selected = (end-start==4)&(years[pos]==2020)&gaps.to_numpy()[pos]
            pos = pos[selected]
            g = y.iloc[pos]
            mons = local[start[selected]].month
            for month in sorted(set(mons)):
                gg = g.iloc[np.flatnonzero(mons==month)]
                for col in PM:
                    add('periodicidad_2020',dict(estacion=station,mes=int(month),variable=col,
                        posiciones=len(gg),interpoladas=int(gg[col+'_INTERPOLATED'].notna().sum()),
                        correccion_activa=int((gg[col+'_INTERPOLATED'].notna() &
                            gg.RELATIVE_HUMIDITY_INTERPOLATED.gt(80)).sum()),
                        corregidas_disponibles=int(gg[col+'_CORRECTED'].notna().sum())))
    for name, frames in tables.items():
        pd.concat(frames,ignore_index=True).to_csv(out/f'{name}.tsv',sep='\t',index=False)
    print(json.dumps(dict(filas=len(source),filas_cambiadas_de_posicion=moved,
        python=platform.python_version(),pandas=pd.__version__,numpy=np.__version__,pytz=pytz.__version__,
        campos_publicados=list(pub.columns),tablas=sorted(tables)),indent=2))


def trace(x,y,pred,local,mask,station,case):
    t = y.loc[mask, BASE + [c+'_INTERPOLATED' for c in VARS] + [c+'_CORRECTED' for c in PM] + ['AQI_'+c.replace('MP','PM') for c in PM]].copy()
    t = t.assign(local=local[mask], estacion=station, caso=case, ausente=x.loc[mask,'WAS_MISSING'])
    for col in PM:
        t[col+'_AVG'] = pred.loc[mask,col+'_INTERPOLATED_24H_AVG']
    return t.reset_index()


if __name__=='__main__':
    main()
