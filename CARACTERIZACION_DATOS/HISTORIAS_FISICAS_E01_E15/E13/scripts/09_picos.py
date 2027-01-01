"""Cronología de E13 sobre eje UTC continuo con hora oficial local (DST America/Asuncion)."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import re

import numpy as np
import pandas as pd
from scipy.signal import find_peaks

from ventana import T_UTC, T_LOCAL, T_LOCAL_ISO, INICIO_UTC, FIN_UTC, H1, TZ, fmt_local_iso, VERIFICACION_HORARIO

H = Path.home()
R = Path(__file__).resolve().parents[1]
O = R / 'salidas'
ARCHIVE = H / 'historia_fisica_E02_E15_20261231/datos'

WIND = re.compile(r' (\d{3}|VRB)(\d{2,3})(?:G(\d{2,3}))?KT(?= |$)')
VIS = re.compile(r'(?:^| )(CAVOK|\d{4})(?= |$)')
TEMPERATURE = re.compile(r' (M?\d{2})/(M?\d{2})(?= |$)')
QNH = re.compile(r' Q(\d{4})(?= |$)')
WEATHER = re.compile(
    r'(?:(?:[+-]|VC)?(?:MI|PR|BC|DR|BL|SH|TS|FZ)?(?:RA|DZ|SN|GR|GS|UP|BR|FG|FU|HZ|DU|SA|SQ|PO)|VCTS|TS|RE(?:RA|TS|DZ))+$'
)


def temperature(value):
    return float(value.replace('M', '-'))


def metar(stations):
    reports = []
    for station in stations:
        table = pd.read_csv(ARCHIVE / f'metar/{station}.csv', parse_dates=['valid'], on_bad_lines='skip')
        table = table[table.valid.between(INICIO_UTC, FIN_UTC + H1, inclusive='left')]
        for row in table.drop_duplicates(['valid', 'metar']).itertuples():
            raw = row.metar
            wind = WIND.search(raw)
            body = re.split(r' (?:TEMPO|BECMG|NOSIG|RMK)(?: |$)', raw)[0]
            vis = VIS.search(re.split(r'KT(?: |$)', body, maxsplit=1)[-1]) if wind else None
            temp = TEMPERATURE.search(body)
            qnh = QNH.search(body)
            visibility = np.nan if vis is None else 10.0 if vis[1] in ('CAVOK', '9999') else float(vis[1]) / 1000
            weather = [term for term in body.split() if WEATHER.fullmatch(term)]
            reports.append({
                'station': station,
                'utc': row.valid,
                'local': fmt_local_iso(row.valid),
                'metar': raw,
                'dir': float(wind[1]) if wind and wind[1] != 'VRB' and float(wind[2]) else np.nan,
                'v': float(wind[2]) * 0.514444 if wind else np.nan,
                'rafaga': float(wind[3]) * 0.514444 if wind and wind[3] else np.nan,
                'vis': visibility,
                'temperatura': temperature(temp[1]) if temp else np.nan,
                'punto_rocio': temperature(temp[2]) if temp else np.nan,
                'qnh': int(qnh[1]) if qnh and 850 <= int(qnh[1]) <= 1100 else np.nan,
                'fenomenos': ' '.join(weather),
                'fu': any('FU' in term for term in weather),
            })
    return pd.DataFrame(reports).sort_values(['station', 'utc', 'metar'])


def at_station_hour(reports):
    x = reports.loc[reports.station.eq('SGAS')].rename(columns={'utc': 'hora_parte_utc', 'local': 'hora_parte'})
    grid = pd.DataFrame({'utc': T_UTC})
    merged = pd.merge_asof(
        grid,
        x.sort_values('hora_parte_utc'),
        left_on='utc',
        right_on='hora_parte_utc',
        direction='nearest',
        tolerance=pd.Timedelta('30min'),
    )
    return merged.set_index('utc')


def find_extrema(series, prominence=8):
    if series.notna().all():
        index, props = find_peaks(series.to_numpy(), prominence=prominence, distance=12)
        return list(zip(series.index[index], props['prominences']))
    # Mantiene espaciado real de 1 h UTC solo para el cálculo de picos, sin alterar la serie guardada
    work = series.interpolate(method='time')
    index, props = find_peaks(work.to_numpy(), prominence=prominence, distance=12)
    peaks = list(zip(series.index[index], props['prominences']))
    for t, _ in peaks:
        assert pd.notna(series.at[t]), f'Pico detectado sobre NaN en {t}'
    for a, b in zip(peaks, peaks[1:]):
        assert (b[0] - a[0]) >= pd.Timedelta(hours=12), f'Separación <12 h entre {a[0]} y {b[0]}'
    # Cotejo adicional contra serie sin NaN
    valid = series.dropna()
    idx_v, _ = find_peaks(valid.to_numpy(), prominence=prominence, distance=12)
    assert list(valid.index[idx_v]) == [t for t, _ in peaks], 'Discrepancia de picos al excluir NaN'
    return peaks


print('Verificación horaria:', VERIFICACION_HORARIO)

hourly = pd.read_csv(O / 'pm25_horario_estacion_E13.csv', parse_dates=['utc'])
v = hourly.pivot(index='utc', columns='est', values='pm25').reindex(index=T_UTC, columns=range(1, 12))
core = v.loc[:, 2:10]
cent = core.median(axis=1).where(core.count(axis=1) >= 5)
pm = v.assign(nucleo=cent, cerrito=v[11])
pm['estaciones_nucleo'] = core.count(axis=1)

summary = []
for k in [*range(1, 12), 'nucleo', 'cerrito']:
    s = pm[k].dropna()
    tmin = s.idxmin() if len(s) else pd.NaT
    tmax = s.idxmax() if len(s) else pd.NaT
    summary.append([
        k, len(s), s.min(), fmt_local_iso(tmin), s.max(), fmt_local_iso(tmax), tmin, tmax,
    ])
pd.DataFrame(
    summary,
    columns=['serie', 'horas', 'minimo', 'hora_minimo', 'maximo', 'hora_maximo', 'hora_minimo_utc', 'hora_maximo_utc'],
).to_csv(O / 'pm25_extremos_estaciones.csv', index=False, float_format='%.4f')

local_day = pd.Series(T_LOCAL.strftime('%Y-%m-%d'), index=T_UTC)
daily = []
for day, rows in pm.groupby(local_day):
    for name in ['nucleo', 'cerrito']:
        s = rows[name].dropna()
        tmin = s.idxmin() if len(s) else pd.NaT
        tmax = s.idxmax() if len(s) else pd.NaT
        daily.append([day, name, len(s), s.min(), fmt_local_iso(tmin), s.max(), fmt_local_iso(tmax)])
pd.DataFrame(
    daily,
    columns=['fecha', 'serie', 'horas', 'minimo', 'hora_minimo', 'maximo', 'hora_maximo'],
).to_csv(O / 'pm25_extremos_diarios.csv', index=False, float_format='%.4f')

reports = metar(['SGAS', 'SARC', 'SARE', 'SGES'])
reports.to_csv(O / 'metar_leido.csv', index=False)
airport = at_station_hour(reports)

aod = pd.concat(
    [
        pd.read_csv(H / f'procedencia_aire_hysplit_2019_2020_20261231/salidas/aod_{year}.csv', parse_dates=['utc'])
        for year in range(INICIO_UTC.year, FIN_UTC.year + 1)
    ],
    ignore_index=True,
)
aod = aod.drop_duplicates().sort_values('utc')
assert not aod.duplicated(['sat', 'utc']).any()
aod = aod.loc[aod.utc.between(INICIO_UTC, FIN_UTC + H1, inclusive='left')].copy()
aod['local'] = fmt_local_iso(aod.utc)
aod['valida'] = aod.n.ge(10) & aod.aod.notna()
aod.to_csv(O / 'aod_50km.csv', index=False)

rain = pd.read_csv(O / 'lluvia_cmorph_asuncion.csv', parse_dates=['utc']).set_index('utc')
assert rain.index.equals(T_UTC), (rain.index.min(), rain.index.max(), len(rain))

archive = pd.read_csv(O / 'procedencia_humo_horaria.csv', parse_dates=['utc', 'llegada_utc']).set_index('utc')
assert archive.index.equals(T_UTC)

model = pd.read_csv(H / 'entrega_meteo_E01_E15/E13/serie_horaria_asuncion.csv')
model['utc'] = pd.to_datetime(model.hora_utc, utc=True).dt.tz_localize(None)
model = model.set_index('utc').reindex(index=T_UTC, columns=[
    'capa_limite_centro_wrf_m', 'capa_limite_era5_m',
    'direccion_centro_wrf_deg', 'rapidez_centro_wrf_ms', 'pm25_chimere_centro_ug_m3',
])

era5_path = O / 'capa_limite_era5_asuncion.csv'
if era5_path.is_file():
    era5 = pd.read_csv(era5_path, parse_dates=['utc']).set_index('utc').capa_limite_era5_m
    model['capa_limite_era5_m'] = model.capa_limite_era5_m.combine_first(era5)

meteo = pd.read_csv(H / 'tesis/data/meteostat_2019_2020/estaciones/86218_2019_2020.csv.gz', parse_dates=['time'])
meteo['utc'] = meteo.time.dt.tz_convert('UTC').dt.tz_localize(None) if meteo.time.dt.tz is not None else meteo.time
gauge = meteo.set_index('utc').prcp.rename('precipitacion_meteostat_mm')

x = pd.DataFrame({'local': T_LOCAL_ISO}, index=T_UTC)
x = x.join(pm)
x = x.join(airport.drop(columns=['station']))
x = x.join(rain.drop(columns='local'))
x = x.join(gauge)
x = x.join(model)
x = x.join(archive.drop(columns='local'))
aa = aod.loc[aod.valida].groupby(aod.utc.dt.floor('h')).aod.mean().rename('aod')
x = x.join(aa)
assert len(x) == 792 and x.index.equals(T_UTC)
x.to_csv(O / 'cronologia_horaria.csv', float_format='%.6f')

maxima = find_extrema(x.nucleo)
peaks = []
for i, (t, prominence) in enumerate(maxima):
    previous = maxima[i - 1][0] + H1 if i else T_UTC[0]
    until = maxima[i + 1][0] - H1 if i + 1 < len(maxima) else T_UTC[-1]
    before = x.loc[previous:t - H1, 'nucleo'].idxmin()
    after = x.loc[t + H1:until, 'nucleo'].idxmin()
    window = x.loc[t:after]
    peaks.append([
        t, fmt_local_iso(t), prominence, x.at[t, 'nucleo'], x.at[t, 'cerrito'], x.at[t, 'estaciones_nucleo'],
        before, fmt_local_iso(before), x.at[before, 'nucleo'],
        after, fmt_local_iso(after), x.at[after, 'nucleo'],
        window.celda.sum(min_count=1), window.max_3x3.max(),
    ])
out = pd.DataFrame(
    peaks,
    columns=[
        'utc', 'local', 'prominencia', 'nucleo', 'cerrito', 'estaciones',
        'previo_utc', 'previo', 'nucleo_previo', 'posterior_utc', 'posterior', 'nucleo_posterior',
        'lluvia_celda_mm', 'lluvia_max_3x3_mmh',
    ],
)
out.to_csv(O / 'picos_nucleo.csv', index=False, float_format='%.4f')

cerrito_maxima = find_extrema(x.cerrito)
cerrito_rows = []
for i, (t, prominence) in enumerate(cerrito_maxima):
    until = cerrito_maxima[i + 1][0] - H1 if i + 1 < len(cerrito_maxima) else T_UTC[-1]
    after = x.loc[t + H1:until, 'cerrito'].idxmin()
    prior = cerrito_rows[-1][7] if cerrito_rows else x.loc[T_UTC[0]:t - H1, 'cerrito'].idxmin()
    cerrito_rows.append([
        t, fmt_local_iso(t), prominence, x.at[t, 'cerrito'], x.at[t, 'nucleo'],
        prior, fmt_local_iso(prior), after, fmt_local_iso(after),
        x.at[prior, 'cerrito'], x.at[after, 'cerrito'],
        x.loc[t:after, 'celda'].sum(min_count=1),
    ])
cerrito_out = pd.DataFrame(
    cerrito_rows,
    columns=[
        'utc', 'local', 'prominencia', 'cerrito', 'nucleo',
        'previo_utc', 'previo', 'posterior_utc', 'posterior',
        'cerrito_previo', 'cerrito_posterior', 'lluvia_celda_mm',
    ],
)
cerrito_out.to_csv(O / 'picos_cerrito.csv', index=False, float_format='%.4f')

for section, table in [
    ('Estaciones', pd.DataFrame(summary)),
    ('Picos principales núcleo', out[['local', 'nucleo', 'previo', 'nucleo_previo', 'posterior', 'nucleo_posterior', 'lluvia_celda_mm']]),
    ('Picos Cerrito', cerrito_out[['local', 'cerrito', 'previo', 'cerrito_previo', 'posterior', 'cerrito_posterior', 'lluvia_celda_mm']]),
]:
    print(section)
    print(table.to_string(index=False))

print('Horas de lluvia 86218:', int(x.precipitacion_meteostat_mm.count()))
print('Partes SGAS con FU:', int(reports.loc[reports.station.eq('SGAS') & reports.fu].shape[0]))
rain_wx = reports.loc[reports.station.eq('SGAS') & reports.fenomenos.fillna('').str.contains(r'RA|DZ', regex=True)]
print('Partes SGAS con lluvia/llovizna:', len(rain_wx))
