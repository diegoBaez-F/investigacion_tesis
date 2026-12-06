"""Cotejo de la etapa DataIntegrity. Solo escribe resúmenes en la salida indicada."""
import argparse
import csv
import hashlib
import json
import platform
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd
import pytz

RAW = ['ID', 'DATE', 'HOUR', 'MP1', 'MP2.5', 'MP10', 'TEMPERATURE',
       'RELATIVE_HUMIDITY', 'ATMOSPHERIC_PRESSURE', 'BATTERY_LEVEL']
NUM = RAW[3:]
PM = NUM[:3]
T = 'DATETIME_UTC'
S = 'STATION_CODE'
ZONE = pytz.timezone('America/Asuncion')
STEP = pd.Timedelta(minutes=5)
FORMATS = ('%d-%m-%Y', '%d/%m/%Y', '%m/%d/%Y', '%d-%m-%y', '%d/%m/%y')


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def parse(date, hour):
    if pd.isna(date) or pd.isna(hour):
        return pd.NaT, 'fecha_u_hora_ausente'
    date, hour = (str(x).strip().replace('"', '') for x in (date, hour))
    rule = ''
    if ':' not in hour:
        try:
            hour = f'{int(float(hour)):02d}:00'
            rule = 'hora_entera'
        except (ValueError, OverflowError):
            hour = '00:00'
            rule = 'hora_00'
    for fmt in FORMATS:
        try:
            return pd.to_datetime(f'{date} {hour}', format=f'{fmt} %H:%M'), rule or fmt
        except ValueError:
            continue
    value = pd.to_datetime(f'{date} {hour}', errors='coerce')
    return value, 'fallback_invalido' if pd.isna(value) else 'fallback_valido'


def read_raw(path):
    with path.open(encoding='utf8') as stream:
        first = stream.readline().strip()
    separator = ';' if ';' in first and ',' not in first.replace('.', '') else ','
    opts = dict(header=None, sep=separator, encoding='utf8', names=RAW)
    if '"' in first:
        opts.update(quoting=csv.QUOTE_ALL, quotechar='"')
    try:
        frame = pd.read_csv(path, **opts)
    except UnicodeDecodeError:
        frame = pd.read_csv(path, **(opts | {'encoding': 'latin-1'}))
    frame = frame.astype(str).replace(r'^"+|"+$', '', regex=True)
    frame = frame.mask(frame.isin(['nan', 'None', 'NULL', '', ';;']))
    dates = frame.DATE.str.strip().str.replace('"', '', regex=False)
    hours = frame.HOUR.str.strip().str.replace('"', '', regex=False)
    has_pair = dates.notna() & hours.notna()
    hours_with_colon = hours.str.contains(':', na=False)
    standard = has_pair & hours_with_colon
    local = pd.Series(pd.NaT, index=frame.index, dtype='datetime64[ns]')
    rules = Counter({'fecha_u_hora_ausente': int((~has_pair).sum())})
    for fmt in FORMATS:
        todo = standard & local.isna()
        candidate = pd.to_datetime(dates[todo]+' '+hours[todo], format=fmt+' %H:%M', errors='coerce')
        local.loc[todo] = candidate
        rules[fmt] += int(candidate.notna().sum())
    for i in frame.index[has_pair & local.isna()]:
        value, rule = parse(frame.at[i, 'DATE'], frame.at[i, 'HOUR'])
        local.at[i] = value
        rules[rule] += 1
    assert sum(rules.values()) == len(frame)
    utc = local.dt.tz_localize(ZONE, ambiguous='NaT', nonexistent='NaT').dt.tz_convert('UTC')
    numbers = frame[['ID', *NUM]].apply(pd.to_numeric, errors='coerce')
    numbers = numbers.assign(DATE=frame.DATE, HOUR=frame.HOUR, local=local, **{T: utc})
    invalid_num = frame[['ID', *NUM]].notna() & numbers[['ID', *NUM]].isna()
    tokens = [
        dict(fila=int(i)+1, campo=col, token=frame.at[i, col], fecha=local.at[i],
             fecha_utc=utc.at[i])
        for col in invalid_num for i in frame.index[invalid_num[col]]
    ]
    return numbers, Counter(rules), tokens, separator, '"' in first


def observed_groups(path):
    parts = []
    last = None
    for chunk in pd.read_csv(path, chunksize=160_000, encoding='utf-8-sig', float_precision='round_trip'):
        chunk[T] = pd.to_datetime(chunk[T], utc=True)
        chunk['anio_local'] = chunk[T].dt.tz_convert(ZONE).dt.year
        keys = list(zip(chunk[S], chunk.anio_local))
        start = 0
        for end in range(1, len(keys)+1):
            if end < len(keys) and keys[end] == keys[start]:
                continue
            key = keys[start]
            if last is not None and last != key:
                yield last, pd.concat(parts, ignore_index=True)
                parts = []
            parts.append(chunk.iloc[start:end].copy())
            last = key
            start = end
    if parts:
        yield last, pd.concat(parts, ignore_index=True)


def zero_stats(frame):
    positive12 = (frame.MP1 == frame['MP2.5']) & (frame.MP1 > 0)
    positive25 = (frame['MP2.5'] == frame.MP10) & (frame['MP2.5'] > 0)
    result = {f'ceros_{c}': int(frame[c].eq(0).sum()) for c in PM}
    zero = frame[PM].eq(0).all(axis=1)
    result.update(tripletas_validas=int(frame[PM].notna().all(axis=1).sum()),
                  ceros_triples=int(zero.sum()), igualdad12_positiva=int(positive12.sum()),
                  igualdad25_positiva=int(positive25.sum()))
    if T in frame:
        marks = frame.loc[zero, T].dropna().drop_duplicates().sort_values()
        result['racha_max_cero_triple'] = int(marks.groupby(marks.diff().ne(STEP).cumsum()).size().max()) if len(marks) else 0
    return result


def windows_stats(frame):
    result = zero_stats(frame)
    result['media_PM25'] = frame['MP2.5'].mean()
    for name, lo, hi in [('D12', 'MP1', 'MP2.5'), ('D25', 'MP2.5', 'MP10')]:
        diff = frame[hi]-frame[lo]
        result[f'n_{name}'] = diff.count()
        result[f'mediana_{name}'] = diff.median()
        result[f'p90_{name}'] = diff.quantile(.9)
    return result


def equal_numbers(left, right):
    a, b = left.to_numpy(float), right.to_numpy(float)
    return np.isclose(a, b, atol=1e-12, rtol=1e-14, equal_nan=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('deposito', type=Path, help='raíz que contiene data/ y notebooks/')
    parser.add_argument('ventanas', type=Path)
    parser.add_argument('articulo', type=Path)
    parser.add_argument('salida', type=Path)
    args = parser.parse_args()
    root, out = args.deposito.resolve(), args.salida.resolve()
    if out == root or root in out.parents:
        parser.error('La salida debe estar fuera del depósito.')
    out.mkdir(parents=True, exist_ok=True)
    tables = {}
    def add(table, info):
        tables.setdefault(table, []).append(info)

    inter = root/'data/intermediate'
    raw_paths = sorted((root/'data/raw').glob('Datos */Estacion*.csv'))
    paths = {(p.stem, int(p.parent.name[-4:])): p for p in raw_paths}
    assert len(paths) == 32
    windows = pd.read_csv(args.ventanas, sep='\t')
    missing = dict(observed_groups(inter/'missing_packets_report.csv'))
    published_dups = pd.read_csv(inter/'duplicated.csv', float_precision='round_trip')
    with (inter/'date_parse_errors.csv').open(newline='') as stream:
        log = list(csv.reader(stream))
    for width, count in sorted(Counter(map(len, log[1:])).items()):
        add('parse_errors_publicado', dict(campos=width, filas=count, encabezado='|'.join(log[0])))
    for row in log[1:]:
        add('parse_errors_detalle', dict(ancho=len(row), estacion=row[10] if len(row)==13 else '',
                                       anio=row[11] if len(row)==13 else '', motivo=row[-1]))
    files = raw_paths + sorted(inter.glob('*.csv')) + [
        root/'notebooks/DataIntegrity.ipynb', root/'notebooks/README.md',
        root/'notebooks/pipeline.dot', args.articulo, args.ventanas]
    for file in files:
        name = str(file.relative_to(root)) if file.is_relative_to(root) else str(file)
        add('insumos', dict(archivo=name, bytes=file.stat().st_size, sha256=sha(file)))

    for order, (key, pub) in enumerate(observed_groups(inter/'processed_data.csv'), 1):
        station, year = key
        base = dict(estacion=station, anio=year)
        raw, rules, tokens, delim, quotes = read_raw(paths.pop(key))
        print(station, year, flush=True)
        valid = raw.dropna(subset=[T])
        dup_mask = valid[T].duplicated(keep=False)
        dup = valid.loc[dup_mask]
        keep = valid.drop_duplicates(T, keep='first')
        duplicate_last = valid.drop_duplicates(T, keep='last').set_index(T)
        changed_last = ~equal_numbers(keep.set_index(T).loc[duplicate_last.index, NUM], duplicate_last[NUM]).all(axis=1)
        dup_conflict = sum(len(group[NUM].drop_duplicates()) > 1 for _, group in dup.groupby(T, sort=False))
        for t, group in dup.groupby(T, sort=False):
            add('duplicados', base | {T:t, 'n':len(group), 'fila_conservada':group.index[0]+1,
                                     'id_conservado':group.ID.iloc[0], 'id_ultimo':group.ID.iloc[-1],
                                     'n_payloads':len(group[NUM].drop_duplicates())})
        prev = valid.shift()
        for i in valid.index[valid[T].lt(prev[T])]:
            add('retrocesos', base | dict(fila=i+1, local_previa=prev.at[i,'local'],
                local_actual=valid.at[i,'local'], utc_previa=prev.at[i,T], utc_actual=valid.at[i,T],
                id_previo=prev.at[i,'ID'], id_actual=valid.at[i,'ID'],
                actual_conservada=i in keep.index))
        ordered = keep.sort_values(T).set_index(T)
        expected = ordered[NUM].resample('5min', closed='left', label='left').mean()
        bucket = ordered.resample('5min', closed='left', label='left').size()
        expected_missing = ~expected.index.isin(ordered.index)
        pubidx = pub.set_index(T)
        assert pubidx.index.equals(expected.index), key
        cells_equal = equal_numbers(expected[NUM], pubidx[NUM])
        exact = (expected[NUM].eq(pubidx[NUM]) | (expected[NUM].isna() & pubidx[NUM].isna()))
        assert cells_equal.all(), key
        assert np.array_equal(expected_missing, pub.WAS_MISSING), key
        assert pub.DATA_SOURCE.eq('original' if len(ordered) == len(pub) else 'resampled').all()
        report = missing.pop(key, pd.DataFrame(columns=[T]))
        assert not len(report) or (report.IS_MISSING_PACKET.all() and report.MISSING_REASON.eq('Gap in 5-minute sequence').all())
        grid_report = pd.date_range(ordered.index.min().floor('5min'), ordered.index.max().ceil('5min'), freq=STEP)
        grid_report = grid_report[~grid_report.isin(ordered.index)]
        assert list(report[T]) == list(grid_report), key
        off = ordered.index != ordered.index.floor('5min')
        for t, row in ordered.loc[off].iterrows():
            b = t.floor('5min')
            add('fuera_reticula', base | {T:t, 'etiqueta_salida':b, 'fila_bandera':bool(pubidx.at[b,'WAS_MISSING']),
                                        'n_en_ventana':int(bucket.at[b]), 'id':row.ID})
        for b in bucket.index[bucket.gt(1)]:
            part = ordered.loc[(ordered.index >= b) & (ordered.index < b+STEP)]
            exact_at_label = part.loc[part.index == b, NUM]
            n_changed = None
            if len(exact_at_label):
                n_changed = int((~equal_numbers(exact_at_label, expected.loc[[b],NUM])).sum())
            add('ventanas_promediadas', base | {T:b, 'marcas': '|'.join(map(str,part.index)),
                                               'n':len(part), 'celdas_cambiadas_vs_etiqueta':n_changed})
        part = pubidx[NUM].notna()
        add('flujo', base | dict(orden_bloque=order, separador=delim, comillas=quotes, crudos=len(raw),
            local_invalida=int(raw.local.isna().sum()), utc_invalida_con_local=int((raw.local.notna() & raw[T].isna()).sum()),
            validos_utc=len(valid), retrocesos=int(valid[T].lt(prev[T]).sum()),
            retrocesos_locales=int(valid.local.lt(prev.local).sum()),
            posiciones_reordenadas=int((keep.index.to_numpy()!=ordered.reset_index().merge(
                keep.reset_index()[['index',T]], on=T, validate='one_to_one')['index'].to_numpy()).sum()),
            filas_en_duplicados=len(dup), grupos_duplicados=dup[T].nunique(), grupos_payload_distinto=dup_conflict,
            grupos_primero_vs_ultimo_distinto=int(changed_last.sum()), duplicados_descartados=len(valid)-len(keep),
            marcas_retenidas=len(ordered), marcas_fuera_reticula=int(off.sum()), bins_multimarcas=int(bucket.gt(1).sum()),
            filas_publicadas=len(pub), bins_vacios=int(bucket.eq(0).sum()),
            bandera_ausente=int(pub.WAS_MISSING.sum()), bandera_con_numero=int((pub.WAS_MISSING.to_numpy() & part.any(axis=1)).sum()),
            reporte_ausencias=len(report), solo_reporte=len(grid_report.difference(pubidx.index)),
            filas_distintas_exactas=int((~exact.all(axis=1)).sum()),
            celdas_distintas_exactas=int((~exact).to_numpy().sum()),
            filas_distintas_tolerancia=int((~cells_equal.all(axis=1)).sum()),
            min_utc=pub[T].min(), max_utc=pub[T].max()))
        for rule, n in rules.items():
            add('parseo', base | dict(regla=rule, filas=n))
        for token in tokens:
            i = token['fila']-1
            token['retenida'] = i in keep.index
            add('tokens_no_numericos', base | token)
        for i, row in raw.loc[raw[T].isna()].iterrows():
            add('fechas_descartadas', base | dict(fila=i+1, id=row.ID, fecha=row.DATE,
                        hora=row.HOUR, marca_local=row.local))
        for label, f in [('crudo_fechado_local',raw.dropna(subset=['local'])),
                         ('crudo_valido_utc',valid),('retenido',keep),('publicado',pub)]:
            add('ceros_y_igualdades', base | dict(etapa=label,filas=len(f)) | zero_stats(f))
        for w in windows.itertuples():
            anchor = pd.Timestamp(w.ancla)
            if int(station.removeprefix('Estacion')) != w.estacion or anchor.year != year:
                continue
            for span in (7,14):
                for stage, f, loc in [('crudo',valid,valid.local), ('retenido',keep,keep.local),
                    ('publicado',pub,pub[T].dt.tz_convert(ZONE).dt.tz_localize(None))]:
                    for side, mask in [('antes',loc.ge(anchor-pd.Timedelta(days=span)) & loc.lt(anchor)),
                                       ('despues',loc.ge(anchor) & loc.lt(anchor+pd.Timedelta(days=span)))]:
                        data = f[mask]
                        add('transiciones',base | dict(episodio=w.episodio,ancla=anchor,dias=span,
                            etapa=stage,tramo=side,filas=len(data)) | windows_stats(data))
        if year == 2020:
            local_raw = pd.DatetimeIndex(raw.local.dropna().drop_duplicates()).sort_values()
            idx = np.flatnonzero(np.diff(local_raw.asi8)==pd.Timedelta(minutes=25).value)
            starts = local_raw[idx]+STEP
            for month in sorted(set(starts.month)):
                local_starts = starts[starts.month == month]
                marks = pd.DatetimeIndex(
                    (local_starts.to_numpy()[:, None] + np.arange(4)*np.timedelta64(5,'m')).ravel())
                four = marks.tz_localize(ZONE, ambiguous='NaT', nonexistent='NaT').tz_convert('UTC')
                z = pubidx.reindex(four)
                present = four.isin(pubidx.index)
                add('periodicidad_2020', base | dict(mes=month,
                    huecos_25_crudo=len(local_starts), marcas_esperadas=len(four),
                    marcas_sin_utc=int(four.isna().sum()), marcas_en_intermedio=int(present.sum()),
                    marcas_bandera_ausente=int(z.WAS_MISSING.eq(True).sum()),
                    marcas_pm_completamente_vacio=int((present & z[PM].isna().all(axis=1)).sum()),
                    marcas_informe_ausencias=int(four.isin(grid_report).sum()),
                    pares_inicios_a_50min=int(((local_starts[1:]-local_starts[:-1])==10*STEP).sum())))
        if key == ('Estacion9',2021):
            for col in ('ID', 'DATE', 'HOUR', *NUM):
                a = dup.sort_values(T,kind='stable')[col].reset_index(drop=True)
                b = published_dups[col]
                assert (equal_numbers(a,b).all() if col not in ('DATE','HOUR') else a.eq(b).all()), col
            assert dup[T].sort_values().reset_index(drop=True).equals(pd.to_datetime(published_dups[T],utc=True))
    assert not paths and not missing
    for name, values in tables.items():
        pd.DataFrame(values).to_csv(out/f'{name}.tsv', sep='\t', index=False)
    print(json.dumps(dict(python=platform.python_version(),pandas=pd.__version__,numpy=np.__version__,
                          pytz=pytz.__version__, tables={k:len(v) for k,v in tables.items()}),indent=2))


if __name__ == '__main__':
    main()
