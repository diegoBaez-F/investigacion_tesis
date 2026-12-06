#!/usr/bin/env python3
"""Diagnósticos de lecturas FIUNA a cinco minutos, sin alterar el depósito."""
import argparse
from collections import Counter
from hashlib import file_digest
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd

PM = ('PM1', 'PM25', 'PM10')
RAW = ('id', 'fecha', 'hora', *PM, 'temperatura', 'hr', 'presion', 'bateria')
RATIOS = {'PM1_PM25': ('PM1', 'PM25'), 'PM25_PM10': ('PM25', 'PM10'), 'PM1_PM10': ('PM1', 'PM10')}
PERCENTILES = (1, 5, 25, 50, 75, 90, 95, 99, 99.9)
QUANTILE_NAMES = ('p01', 'p05', 'p25', 'p50', 'p75', 'p90', 'p95', 'p99', 'p999')
STEP = np.timedelta64(5, 'm')
METHOD = 'inverted_cdf'
DECIMAL = r'[+-]?(?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)'
PAIRS = tuple(combinations(PM, 2))


def fraction(n, total):
    return 100*n/total if total else np.nan


def parsed(text):
    normal = text.str.fullmatch(DECIMAL)
    values = pd.to_numeric(text.where(normal), errors='coerce')
    return values.where(np.isfinite(values))


def load_file(path, year, station, expected, provenance, nonnumeric):
    with path.open('rb') as stream:
        fingerprint = file_digest(stream, 'sha256').hexdigest()
    relative = f'Datos {year}/{path.name}'
    assert expected[relative] == fingerprint, f'El insumo difiere del inventario de cobertura: {relative}'
    data = pd.read_csv(path, sep=';', header=None, names=RAW, dtype=str, na_filter=False,
                       keep_default_na=False, encoding='utf-8-sig', skip_blank_lines=False)
    data['linea'] = np.arange(1, len(data)+1)
    form = '%d-%m-%Y %H:%M' if year == 2019 else '%d/%m/%Y %H:%M'
    stamp = pd.to_datetime(data['fecha']+' '+data['hora'], format=form, errors='coerce')
    dated = stamp.notna()
    assert (data.loc[~dated, RAW] == '').all().all() and (stamp[dated].dt.year == year).all()
    result = data.loc[dated, ['linea', 'id']].copy()
    result['marca'] = stamp[dated]
    result['mes'] = result['marca'].dt.strftime('%Y-%m')
    result['anio_archivo'] = year
    result['id'] = result['id'].astype('int64')
    for var in (*PM, 'hr'):
        series = parsed(data.loc[dated, var])
        if var in PM:
            faults = series.isna()
            for index in series.index[faults]:
                nonnumeric.append(dict(estacion=station, anio=year, linea=int(data.at[index, 'linea']),
                                      id=data.at[index, 'id'], marca=stamp[index], variable=var,
                                      valor_original=data.at[index, var]))
        result[var] = series
    for ratio, (top, bottom) in RATIOS.items():
        result[ratio] = result[top]/result[bottom].where(result[bottom]>0)
    provenance.append(dict(estacion=station, anio=year, archivo=relative, filas=len(data),
                           filas_sin_marca=int((~dated).sum()), filas_fechadas=len(result), sha256=fingerprint))
    return result


def summaries(data, variable, key, key_month, threshold, month_rows, sensitivity):
    elected = data.loc[data[variable].notna(), ['marca', variable]]
    values = elected[variable].to_numpy()
    n = len(values)
    info = dict(key, variable=variable, filas=len(data), numericos=n,
                no_numericos_o_no_elegibles=len(data)-n)
    if threshold is not None:
        info['umbral_p999_estacion_periodo'] = threshold
    if not n:
        month_rows.append(info)
        return

    q = np.percentile(values, PERCENTILES, method=METHOD)
    groups = elected.groupby('marca', sort=False)[variable]
    repetitions = groups.transform('size').to_numpy()
    weights = 1/repetitions
    n_stamps = groups.ngroups
    # Multiplicities are specific to the variable and to the eligible rows for this diagnostic.
    weighted = np.quantile(values, [0.25, 0.5, 0.75, 0.95], method=METHOD, weights=weights)
    s = dict(key_month, variable=variable, n_marcas=n_stamps, n_marcas_varias_filas=int(
             (groups.size()>1).sum()), mediana_por_fila=q[3], mediana_peso_por_marca=weighted[1],
             diferencia_mediana=weighted[1]-q[3], p25_peso_por_marca=weighted[0],
             p75_peso_por_marca=weighted[2], p95_por_fila=q[6], p95_peso_por_marca=weighted[3])
    assert np.isclose(weights.sum(), n_stamps)
    if variable in PM:
        zeros = int(np.count_nonzero(values==0))
        negative = int(np.count_nonzero(values<0))
        upper = int(np.count_nonzero(values>threshold))
        s.update(ceros_pct_peso_por_marca=100*weights[values==0].sum()/n_stamps,
                 cola_pct_peso_por_marca=100*weights[values>threshold].sum()/n_stamps)
        info.update(ceros=zeros, ceros_pct=fraction(zeros,n), negativos=negative,
                    negativos_pct=fraction(negative,n), sobre_p999_estacion=upper,
                    sobre_p999_estacion_pct=fraction(upper,n))
    else:
        outside = int(np.count_nonzero((values<0)|(values>1)))
        units = int(np.count_nonzero(values==1))
        info.update(unitarios=units, unitarios_pct=fraction(units,n),
                    fuera_0_1=outside, fuera_0_1_pct=fraction(outside,n))
        s['unitarios_pct_peso_por_marca'] = 100*weights[values==1].sum()/n_stamps
        s['fuera_0_1_pct_peso_por_marca'] = 100*weights[(values<0)|(values>1)].sum()/n_stamps
    sensitivity.append(s)
    month_rows.append(dict(info, marcas=n_stamps, minimo=values.min(), maximo=values.max(),
                           iqr=q[4]-q[2], mad=np.quantile(np.abs(values-q[3]),0.5,method=METHOD),
                           desv_est=values.std(ddof=1) if n>1 else np.nan,
                           **dict(zip(QUANTILE_NAMES,q))))


def order_checks(df, key):
    row = key.copy()
    triplet = df[list(PM)].notna().all(axis=1)
    any_bad = np.full(len(df), False)
    for a,b in PAIRS:
        eligible = df[a].notna() & df[b].notna()
        wrong = df[a] > df[b]
        tag = f'{a}_{b}'
        n = int(eligible.sum())
        count = int(wrong.sum())
        row.update({f'pares_{tag}': n, f'inversiones_{tag}': count,
                    f'inversiones_pct_{tag}': fraction(count,n)})
        any_bad |= wrong.to_numpy()
    bad = triplet & any_bad
    touched = df.loc[triplet, ['marca']].copy()
    touched['inversion'] = bad[triplet].to_numpy()
    mark_rate = touched.groupby('marca', sort=False)['inversion'].mean()
    return dict(row, tripletas=int(triplet.sum()), tripletas_invertidas=int(bad.sum()),
                tripletas_invertidas_pct=fraction(int(bad.sum()),int(triplet.sum())),
                marcas_con_tripleta=len(mark_rate), marcas_con_alguna_inversion=int((mark_rate>0).sum()),
                tripletas_invertidas_pct_peso_por_marca=100*mark_rate.mean())


def humidity(df, key):
    result = []
    for label, group in (('HR_hasta_80', df[df.hr<=80]), ('HR_mayor_80', df[df.hr>80]),
                         ('HR_no_disponible', df[df.hr.isna()])):
        for var in ('PM25','PM25_PM10'):
            values = group[var].dropna().to_numpy()
            q = np.quantile(values, [0.25,0.5,0.75,0.95], method=METHOD) if len(values) else [np.nan]*4
            result.append(dict(key, estrato=label, variable=var, filas=len(group), n=len(values),
                               p25=q[0], p50=q[1], p75=q[2], p95=q[3]))
    return result


def constant_runs(df, station, metric):
    grouped = df.groupby('marca', sort=True)[metric].agg(['size','count','min','max'])
    times = grouped.index.to_numpy()
    n = len(grouped)
    finite_unique = (grouped['size']==grouped['count']) & (grouped['min']==grouped['max'])
    values = grouped['min'].to_numpy()
    good = finite_unique.to_numpy()
    contiguous = (np.diff(times)==STEP)
    eligible = contiguous & good[:-1] & good[1:]
    ties = eligible & (values[:-1]==values[1:])
    consumed = times[1:].astype('datetime64[M]').astype(str)
    targets = pd.DataFrame(dict(mes=consumed, elegible=eligible, igual=ties)).groupby('mes').sum()
    marks = pd.DataFrame(dict(mes=times.astype('datetime64[M]').astype(str),
                              marcas=np.ones(n,dtype=int), inequívocas=good,
                              ambiguas=(grouped['max']>grouped['min']).to_numpy(),
                              con_campo_no_numerico=(grouped['size']!=grouped['count']).to_numpy())).groupby('mes').sum()
    frequent = []
    for month, row in marks.join(targets).fillna(0).iterrows():
        frequent.append(dict(estacion=station, variable=metric, mes=month,
                             marcas=int(row['marcas']), marcas_inequivocas=int(row['inequívocas']),
                             marcas_discordantes=int(row['ambiguas']),
                             marcas_con_campo_no_numerico=int(row['con_campo_no_numerico']),
                             pares_elegibles=int(row['elegible']), pares_iguales=int(row['igual']),
                             pares_iguales_pct=fraction(row['igual'],row['elegible'])))
    edges = np.flatnonzero(np.diff(np.r_[False,ties,False]))
    runs = edges.reshape(-1,2)
    hist = Counter()
    long_runs = []
    for left,right in runs:
        length = int(right-left+1)
        t0, t1 = pd.Timestamp(times[left]),pd.Timestamp(times[right])
        zero = bool(values[left]==0)
        hist[t0.year,length,zero] += 1
        if length>=12:
            long_runs.append(dict(estacion=station, variable=metric, inicio=t0, fin=t1, marcas=length,
                                  entre_extremos_min=5*(length-1), valor=values[left],
                                  marcas_repetidas_en_tramo=int((grouped['size'].iloc[left:right+1]>1).sum())))
    assert sum((size-1)*count for (_,size,_),count in hist.items()) == int(ties.sum())
    summary = [dict(estacion=station, variable=metric, anio_inicio=year, marcas_contiguas=size,
                    entre_extremos_min=5*(size-1), valor_cero=zero, episodios=count)
               for (year,size,zero),count in sorted(hist.items())]
    return frequent, summary, long_runs


def comparisons(monthly):
    frame = pd.DataFrame(monthly)
    changes = []
    season = []
    for _, sub in frame.groupby(['estacion','variable'],sort=False):
        series = sub.set_index('mes').to_dict('index')
        for month in sorted(series):
            date = pd.Period(month)
            before = str(date-1)
            now = series[month]
            for old, output in [(before,changes),*((f'{year}-{month[5:]}',season)
                                                   for year in range(2019,date.year))]:
                new_med = now.get('p50',np.nan)
                then = series.get(old,{})
                old_med = then.get('p50',np.nan)
                if not (np.isfinite(new_med) and np.isfinite(old_med)):
                    continue
                signed = new_med-old_med
                output.append(dict(estacion=now['estacion'], variable=now['variable'], mes_antes=old,
                                   mes_despues=month, mediana_antes=old_med, mediana_despues=new_med,
                                   diferencia_mediana=signed, cambio_relativo_pct=fraction(signed,old_med)
                                   if old_med>0 else np.nan, n_antes=then['numericos'], n_despues=now['numericos'],
                                   cobertura_antes=then['cobertura_temporal_pct'],
                                   cobertura_despues=now['cobertura_temporal_pct'],
                                   mes_completo_ambos=then['mes_completo'] and now['mes_completo']))
    return changes, season


def save(output, name, rows, columns=None):
    pd.DataFrame(rows, columns=columns).to_csv(output/f'{name}.tsv',sep='\t',index=False,
                                                na_rep='',float_format='%.12g',lineterminator='\n')


def execute(raw, coverage, output):
    reference = pd.read_csv(coverage/'tablas'/'fuentes_raw.tsv',sep='\t')
    expected = dict(zip(reference.archivo,reference.sha256))
    by_month = pd.read_csv(coverage/'tablas'/'cobertura_mensual.tsv',sep='\t')
    support = {(r.estacion,f'{r.anio}-{r.mes:02}'): r for r in by_month.itertuples()}
    anomalous, hashes, extremes, monthly, ratios, sensitivity = [], [], [], [], [], []
    order, humid, constant_frequency, constant_hist, constant_examples, tail = [], [], [], [], [], []
    ratio_support, data_controls = [], []
    stamps_checked = 0
    for index in range(1,12):
        station = f'Estacion{index}'
        blocks = [load_file(path,year,station,expected,hashes,anomalous)
                  for year in (2019,2020,2021)
                  if (path:=raw/f'Datos {year}'/f'{station}.csv').is_file()]
        df = pd.concat(blocks, ignore_index=True)
        stamps_checked += df.marca.nunique()
        thresholds = {}
        for var in PM:
            values = df[var].dropna()
            edge = float(np.quantile(values,.999,method=METHOD))
            thresholds[var] = edge
            tail.append(dict(estacion=station, variable=var, n=int(values.size), p999=edge,
                             estrictamente_mayores=int((values>edge).sum())))
            tops = df.nlargest(10, var, keep='first')
            for i,r in enumerate(tops.itertuples(),1):
                extremes.append(dict(estacion=station, variable=var, rango=i, fecha=r.marca, id=r.id,
                                     anio_archivo=r.anio_archivo, linea=r.linea, valor=getattr(r,var),
                                     PM1=r.PM1, PM25=r.PM25, PM10=r.PM10, HR=r.hr))
            frequencies, hist, examples = constant_runs(df,station,var)
            constant_frequency.extend(frequencies)
            constant_hist.extend(hist)
            constant_examples.extend(examples)
        for month,group in df.groupby('mes',sort=True):
            q = support[station,month]
            assert group.marca.nunique() == q.unicas_en_reticula
            assert (q.presentes_sin_pm25_numerico_finito ==
                    group.marca.nunique()-group.loc[group.PM25.notna(),'marca'].nunique())
            key = dict(estacion=station, mes=month, cobertura_temporal_pct=q.cobertura_temporal_pct,
                       esperadas=q.esperadas_reticula, mes_completo=q.esperadas_reticula==q.posiciones_calendario)
            for var in PM:
                summaries(group,var,key,key,thresholds[var],monthly,sensitivity)
            for metric,(top,bottom) in RATIOS.items():
                summaries(group,metric,key,key,None,ratios,sensitivity)
                joint = group[top].notna() & group[bottom].notna()
                eligible = joint & (group[bottom]>0)
                ratio_support.append(dict(key, variable=metric, filas=len(group), ambos_numericos=int(joint.sum()),
                                          denominador_no_positivo=int((joint & ~eligible).sum()),
                                          pares_elegibles=int(eligible.sum())))
            order.append(order_checks(group,key))
            humid.extend(humidity(group,key))
        # Yearly summaries use the same records and quantiles, separately from the paired-month comparison.
        for year, group in df.groupby('anio_archivo',sort=True):
            for var in PM:
                values=group[var].dropna().to_numpy()
                qq=np.percentile(values,[5,25,50,75,95,99],method=METHOD)
                data_controls.append(dict(estacion=station, anio=year, variable=var, filas=len(group),
                                          numericos=len(values), p05=qq[0], p25=qq[1], p50=qq[2],
                                          p75=qq[3], p95=qq[4], p99=qq[5], ceros=int((values==0).sum())))
        print(station,len(df),df.marca.nunique(),flush=True)
    assert len(hashes)==len(expected)==32 and stamps_checked==2896675
    assert sum(r['filas_fechadas'] for r in hashes)==2900931 and len(anomalous)==97
    steps, season = comparisons(monthly+ratios)
    tables = dict(fuentes_raw=hashes, campos_pm_no_numericos=anomalous, extremos_por_estacion=extremes,
                  concentraciones_mensuales=monthly, cocientes_mensuales=ratios, soporte_cocientes=ratio_support,
                  sensibilidad_repetidas=sensitivity, orden_mensual=order, estratos_hr=humid,
                  frecuencia_constancia=constant_frequency, distribucion_corridas_constantes=constant_hist,
                  corridas_constantes_12_o_mas=constant_examples, umbrales_extremos=tail,
                  cambios_meses_consecutivos=steps, comparaciones_mismo_mes=season,
                  concentraciones_anuales=data_controls)
    for name, rows in tables.items():
        save(output,name,rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('raw',type=Path,help='Directorio data/raw del depósito')
    parser.add_argument('cobertura',type=Path,help='Expediente COBERTURA_RAW de la inspección anterior')
    parser.add_argument('salida',type=Path)
    args = parser.parse_args()
    raw, output = args.raw.resolve(), args.salida.resolve()
    if output == raw or raw in output.parents:
        parser.error('Los resultados deben guardarse fuera de los datos crudos.')
    output = output/'tablas'
    output.mkdir(parents=True,exist_ok=True)
    execute(raw,args.cobertura,output)


if __name__=='__main__':
    main()
