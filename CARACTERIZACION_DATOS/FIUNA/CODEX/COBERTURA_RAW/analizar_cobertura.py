#!/usr/bin/env python3
"""Inventario temporal de los CSV crudos de FIUNA. Solo abre los insumos para leer."""
import argparse
import csv
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from functools import lru_cache
from hashlib import file_digest
from itertools import combinations
from math import isfinite
from pathlib import Path

import numpy as np

STEP = 5
DAY = 1440
SLOTS_DAY = DAY // STEP
YEARS = (2019, 2020, 2021)
STATIONS = tuple(range(1, 12))
START = date(2019, 1, 1).toordinal() * DAY
END = date(2022, 1, 1).toordinal() * DAY
N = (END - START) // STEP
OUTSIDE, ABSENT, NO_PM, HAS_PM = -1, 0, 1, 2


@lru_cache(maxsize=None)
def day_minute(value):
    day, month, year = map(int, value.replace('-', '/').split('/'))
    return date(year, month, day).toordinal() * DAY


@lru_cache(maxsize=None)
def clock_minute(value):
    hour, minute = map(int, value.split(':'))
    if not (0 <= hour < 24 and 0 <= minute < 60):
        raise ValueError(value)
    return hour * 60 + minute


def dt(minute):
    day, mod = divmod(int(minute), DAY)
    return datetime.fromordinal(day) + timedelta(minutes=mod)


def stamp(minute):
    return dt(minute).isoformat(sep=' ', timespec='minutes')


def grid_index(minute):
    return (minute - START) // STEP


def month_start(year, month):
    return date(year, month, 1).toordinal() * DAY


def period(year, month=None):
    if month is None:
        return slice(grid_index(month_start(year, 1)), grid_index(month_start(year + 1, 1)))
    end = month_start(year + (month == 12), month % 12 + 1)
    return slice(grid_index(month_start(year, month)), grid_index(end))


def pct(numerator, denominator):
    return round(100 * numerator / denominator, 7) if denominator else ''


def true_runs(mask):
    edges = np.flatnonzero(np.diff(np.r_[False, mask, False]))
    return edges.reshape(-1, 2)


def finite_number(text):
    try:
        return isfinite(float(text))
    except ValueError:
        return False


def write_table(path, rows):
    if not rows:
        raise ValueError(f'Tabla sin estructura: {path}')
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, rows[0].keys(), delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def duplicate_stats(groups):
    counts = Counter()
    for rows in groups:
        n = len(rows)
        distinct_rows = len(set(rows))
        distinct_values = len({row[3:] for row in rows})
        counts['marcas_repetidas'] += 1
        counts['registros_en_marcas_repetidas'] += n
        counts['marcas_con_valores_iguales'] += distinct_values == 1
        counts['marcas_con_valores_distintos'] += distinct_values > 1
        counts['filas_completas_identicas_exceso'] += n - distinct_rows
        counts['valores_identicos_exceso'] += n - distinct_values
        counts['valores_distintos_exceso'] += distinct_values - 1
    return counts


def read_raw(path, year_slice):
    marks = {}
    repeats = {}
    counts = Counter()
    adjacency = Counter()
    lead25 = Counter()
    backward = []
    previous = None
    with path.open(encoding='utf-8-sig', newline='') as stream:
        for line, record in enumerate(csv.reader(stream, delimiter=';'), 1):
            counts['filas'] += 1
            if len(record) != 10:
                counts['ancho_distinto_de_10'] += 1
            if not any(record):
                counts['filas_totalmente_vacias'] += 1
            try:
                current = day_minute(record[1]) + clock_minute(record[2])
            except (IndexError, ValueError):
                counts['filas_sin_marca_valida'] += 1
                previous = None
                continue
            if not year_slice.start <= grid_index(current) < year_slice.stop:
                raise ValueError(f'Marca fuera del año de su carpeta: {path}:{line}')
            row = tuple(record)
            identifier = int(row[0])
            counts['filas_con_marca_valida'] += 1
            counts['filas_pm25_no_numerico_finito'] += not finite_number(row[4])
            if current in marks:
                repeats.setdefault(current, [marks[current]]).append(row)
            else:
                marks[current] = row
            if previous is not None:
                prev_minute, prev_id, prev_line = previous
                elapsed = current - prev_minute
                id_step = identifier - prev_id
                adjacency[elapsed, id_step] += 1
                if elapsed == 25:
                    lead25[prev_minute, id_step] += 1
                if elapsed < 0:
                    backward.append(dict(linea_anterior=prev_line, linea_siguiente=line,
                                         marca_anterior=stamp(prev_minute), marca_siguiente=stamp(current),
                                         minutos=elapsed, id_anterior=prev_id, id_siguiente=identifier, delta_id=id_step))
            previous = current, identifier, line
    return marks, repeats, counts, adjacency, lead25, backward


def coverage(state, common_slots):
    expected = int(np.count_nonzero(state != OUTSIDE))
    present = int(np.count_nonzero(state > ABSENT))
    finite_pm = int(np.count_nonzero(state == HAS_PM))
    return dict(esperadas_reticula=expected, unicas_en_reticula=present,
                ausentes_reticula=expected-present, cobertura_temporal_pct=pct(present, expected),
                presentes_sin_pm25_numerico_finito=present-finite_pm,
                con_pm25_numerico_finito=finite_pm, cobertura_pm25_numerico_pct=pct(finite_pm, expected),
                posiciones_calendario=common_slots)


def inspect(input_root):
    states = np.full((len(STATIONS), N), OUTSIDE, dtype=np.int8)
    annual, gaps, distributions, raw_inventory = [], [], [], []
    dup_details, record_steps, retro, focus25, focus_groups = [], [], [], [], []
    joint25 = defaultdict(set)

    for year in YEARS:
        window = period(year)
        for st in STATIONS:
            station = f'Estacion{st}'
            key = dict(estacion=station, anio=year)
            path = input_root / f'Datos {year}' / f'{station}.csv'
            if not path.is_file():
                annual.append(dict(key, archivo=0))
                continue
            with path.open('rb') as raw:
                fingerprint = file_digest(raw, 'sha256').hexdigest()
            raw_inventory.append(dict(key, archivo=str(path.relative_to(input_root)), bytes=path.stat().st_size,
                                      sha256=fingerprint))
            marks, repeats, counts, adjacency, lead25, backward = read_raw(path, window)
            first, last = min(marks), max(marks)
            lo = grid_index(first + (-first % STEP))
            hi = grid_index(last) + 1
            state = states[st-1]
            state[lo:hi] = ABSENT
            for minute, row in marks.items():
                if minute % STEP == 0:
                    group = repeats.get(minute, (row,))
                    state[grid_index(minute)] = HAS_PM if any(finite_number(r[4]) for r in group) else NO_PM
            n_offgrid = sum(minute % STEP != 0 for minute in marks)
            n_offgrid_rows = n_offgrid + sum(len(group)-1 for minute, group in repeats.items() if minute % STEP)
            duplicates = duplicate_stats(repeats.values())
            duplicate_names = ('marcas_repetidas','registros_en_marcas_repetidas','marcas_con_valores_iguales',
                               'marcas_con_valores_distintos','filas_completas_identicas_exceso',
                               'valores_identicos_exceso','valores_distintos_exceso')
            for minute, group in sorted(repeats.items()):
                n_values = len({r[3:] for r in group})
                ids = [int(r[0]) for r in group]
                dup_details.append(dict(key, marca=stamp(minute), registros=len(group),
                                        vectores_valores_distintos=n_values,
                                        excesos_valores_identicos=len(group)-n_values,
                                        excesos_valores_distintos=n_values-1,
                                        filas_completas_distintas=len(set(group)),
                                        ids=','.join(map(str,ids)), amplitud_id=max(ids)-min(ids)))
            histogram = Counter()
            for a, b in true_runs(state[window] == ABSENT):
                start = START + (window.start + a) * STEP
                stop = START + (window.start + b) * STEP
                n = int(b-a)
                histogram[n] += 1
                left, right = start-STEP, stop
                left_rows = repeats.get(left, (marks[left],)) if left in marks else ()
                right_rows = repeats.get(right, (marks[right],)) if right in marks else ()
                if n == 4 and left_rows and right_rows:
                    joint25[year,int(left)].add(st)
                gaps.append(dict(key, primera_ausente=stamp(start), ultima_ausente=stamp(stop-STEP),
                                 marcas_ausentes=n, duracion_nominal_min=n*STEP,
                                 marca_presente_anterior=stamp(left) if left_rows else '',
                                 marca_presente_siguiente=stamp(right) if right_rows else '',
                                 ids_anterior=','.join(row[0] for row in left_rows),
                                 ids_siguiente=','.join(row[0] for row in right_rows)))
            for n, amount in sorted(histogram.items()):
                distributions.append(dict(key, marcas_ausentes=n, duracion_nominal_min=n*STEP,
                                          episodios=amount, marcas_ausentes_totales=n*amount))
            for (elapsed, step), count in sorted(adjacency.items()):
                record_steps.append(dict(key, delta_minutos=elapsed, delta_id=step, pares=count))
            for (left, step), amount in lead25.items():
                focus_groups.append(dict(key, marca_anterior=stamp(left), delta_id=step, pares=amount))
            retro.extend(dict(key, **row) for row in backward)
            metrics = coverage(state[window], window.stop-window.start)
            annual.append(dict(key, archivo=1, primera_marca=stamp(first), ultima_marca=stamp(last),
                               filas=counts['filas'], filas_totalmente_vacias=counts['filas_totalmente_vacias'],
                               filas_con_marca_valida=counts['filas_con_marca_valida'],
                               filas_sin_marca_valida=counts['filas_sin_marca_valida'],
                               marcas_validas_unicas=len(marks), filas_fuera_reticula=n_offgrid_rows,
                               marcas_unicas_fuera_reticula=n_offgrid,
                               registros_excedentes_repetidos=counts['filas_con_marca_valida']-len(marks),
                               **{name: duplicates[name] for name in duplicate_names},
                               **metrics, huecos=sum(histogram.values()), hueco_max_min=max(histogram, default=0)*STEP,
                               filas_pm25_no_numerico_finito=counts['filas_pm25_no_numerico_finito']))
            assert sum(n*amount for n, amount in histogram.items()) == metrics['ausentes_reticula']
            assert len(marks) == metrics['unicas_en_reticula']+n_offgrid
            assert counts['filas_con_marca_valida']-len(marks) == (
                duplicates['valores_identicos_exceso']+duplicates['valores_distintos_exceso'])
            assert sum(adjacency.values()) <= counts['filas_con_marca_valida']-1
    annual_columns = dict.fromkeys(next(row for row in annual if row['archivo']), '')
    annual = [annual_columns | row for row in annual]
    monthly = []
    for year in YEARS:
        for month in range(1, 13):
            window = period(year, month)
            for st in STATIONS:
                metrics = coverage(states[st-1,window], window.stop-window.start)
                monthly.append(dict(estacion=f'Estacion{st}', anio=year, mes=month, **metrics))
    for row in annual:
        if row['archivo']:
            records = [m for m in monthly if m['anio']==row['anio'] and m['estacion']==row['estacion']]
            for column in ('esperadas_reticula','unicas_en_reticula','ausentes_reticula',
                           'presentes_sin_pm25_numerico_finito'):
                assert sum(m[column] for m in records) == row[column]
    for (year, left), present in sorted(joint25.items()):
        focus25.append(dict(anio=year, marca_presente_anterior=stamp(left), primera_ausente=stamp(left+5),
                            ultima_ausente=stamp(left+20), marca_presente_siguiente=stamp(left+25),
                            cantidad_estaciones=len(present),
                            estaciones=','.join(f'Estacion{s}' for s in sorted(present))))
    assert len(raw_inventory) == 32
    return states, dict(estacion_anio=annual, cobertura_mensual=monthly, huecos=gaps,
                        distribucion_huecos=distributions, fuentes_raw=raw_inventory,
                        duplicados_por_marca=dup_details, transiciones_id=record_steps,
                        retrocesos=retro, saltos25_cronologicos=focus25, saltos25_orden_archivo=focus_groups)


def simultaneity(states):
    pairwise, by_month, events = [], [], []
    for year in YEARS:
        window = period(year)
        for a, b in combinations(STATIONS, 2):
            sa, sb = states[a-1,window], states[b-1,window]
            common = (sa != OUTSIDE) & (sb != OUTSIDE)
            only_a = int(np.count_nonzero(common & (sa == ABSENT) & (sb > ABSENT)))
            only_b = int(np.count_nonzero(common & (sb == ABSENT) & (sa > ABSENT)))
            both = int(np.count_nonzero(common & (sa == ABSENT) & (sb == ABSENT)))
            together = int(np.count_nonzero(common & (sa > ABSENT) & (sb > ABSENT)))
            total = int(np.count_nonzero(common))
            assert only_a+only_b+both+together == total
            pairwise.append(dict(anio=year, estacion_a=f'Estacion{a}', estacion_b=f'Estacion{b}',
                                 tramo_comun=total, ambas_presentes=together, solo_a_ausente=only_a,
                                 solo_b_ausente=only_b, ambas_ausentes=both,
                                 jaccard_ausencia_pct=pct(both,both+only_a+only_b),
                                 b_ausente_dada_a_pct=pct(both,both+only_a),
                                 a_ausente_dada_b_pct=pct(both,both+only_b)))
        scope = states[:,window]
        exposed = np.count_nonzero(scope != OUTSIDE, axis=0)
        missing = np.count_nonzero(scope == ABSENT, axis=0)
        for a, b in true_runs(missing >= 2):
            affected = np.flatnonzero((scope[:,a:b] == ABSENT).any(axis=1))
            events.append(dict(anio=year, inicio=stamp(START+(window.start+a)*STEP),
                               ultima_marca=stamp(START+(window.start+b-1)*STEP),
                               duracion_nominal_min=(b-a)*STEP,
                               max_ausentes_simultaneas=int(missing[a:b].max()),
                               min_en_intervalo=int(exposed[a:b].min()), max_en_intervalo=int(exposed[a:b].max()),
                               estaciones_ausentes_en_alguna_marca=','.join(f'Estacion{i+1}' for i in affected)))
        for month in range(1,13):
            month_slice = period(year,month)
            a,b = month_slice.start-window.start, month_slice.stop-window.start
            e,m = exposed[a:b],missing[a:b]
            for (k,j),n in sorted(Counter(zip(e.tolist(),m.tolist())).items()):
                by_month.append(dict(anio=year, mes=month, estaciones_en_intervalo=k,
                                     estaciones_ausentes=j, marcas=n))
    return dict(coincidencia_pares=pairwise, simultaneidad_mensual=by_month, periodos_simultaneos=events)



def summarize_gaps25(results):
    starts = defaultdict(list)
    num_physical = Counter()
    for row in results['huecos']:
        if row['marcas_ausentes'] == 4 and row['marca_presente_anterior'] and row['marca_presente_siguiente']:
            left = row['marca_presente_anterior']
            starts[row['estacion'], left[:7]].append(datetime.fromisoformat(left))
    for row in results['saltos25_orden_archivo']:
        key = row['estacion'], row['marca_anterior'][:7]
        num_physical[key, 'todos'] += row['pares']
        num_physical[key, 'id_1'] += row['pares'] if row['delta_id'] == 1 else 0
    rows = []
    cycles = []
    for st in STATIONS:
        station = f'Estacion{st}'
        for year in YEARS:
            for month in range(1,13):
                key = station, f'{year}-{month:02}'
                marks = sorted(starts[key])
                deltas = Counter(int((b-a).total_seconds()//60) for a,b in zip(marks,marks[1:]))
                base = dict(estacion=station, anio=year, mes=month)
                for d,n in sorted(deltas.items()):
                    cycles.append(dict(base, minutos_entre_inicios=d, pares=n))
                rows.append(dict(base, huecos_cronologicos_de_4_marcas=len(marks),
                                 pares_de_inicios_en_el_mes=sum(deltas.values()),
                                 pares_de_inicios_a_50_min=deltas[50],
                                 saltos_de_25_en_orden_del_archivo=num_physical[key,'todos'],
                                 saltos_de_25_con_delta_id_1=num_physical[key,'id_1']))
    return dict(resumen_saltos25_mensual=rows, intervalos_entre_saltos25=cycles)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('entrada', type=Path, help='Directorio data/raw que contiene Datos 2019–2021')
    parser.add_argument('salida', type=Path, help='Directorio separado para los resultados derivados')
    args = parser.parse_args()
    input_root, output = args.entrada.resolve(), args.salida.resolve()
    if output == input_root or input_root in output.parents:
        parser.error('La salida debe estar fuera del árbol de datos crudos.')
    tables = output / 'tablas'
    tables.mkdir(parents=True, exist_ok=True)
    states, results = inspect(input_root)
    results.update(simultaneity(states))
    results.update(summarize_gaps25(results))
    for name, rows in results.items():
        write_table(tables / f'{name}.tsv', rows)
    np.savez_compressed(output/'reticula.npz', estados=states, inicio_minuto=START, paso_minutos=STEP)
    print('Fuentes:',len(results['fuentes_raw']), 'filas:',sum(r['filas'] for r in results['estacion_anio'] if r['archivo']))
    print('Huecos:',len(results['huecos']), 'episodios simultáneos:',len(results['periodos_simultaneos']))


if __name__ == '__main__':
    main()
