"""Cronología de E10, adaptada del cruce de series de E04."""
from pathlib import Path
import re

import numpy as np
import pandas as pd
from scipy.signal import find_peaks

H = Path.home()
R = Path(__file__).resolve().parents[1]
O = R / 'salidas'
ARCHIVE = H / 'historia_fisica_E02_E15_20261231/datos'
from ventana import T, OFFSET, INICIO_UTC, FIN_UTC
WIND = re.compile(r' (\d{3}|VRB)(\d{2,3})(?:G(\d{2,3}))?KT(?= |$)')
VIS = re.compile(r'(?:^| )(CAVOK|\d{4})(?= |$)')
TEMPERATURE = re.compile(r' (M?\d{2})/(M?\d{2})(?= |$)')
QNH = re.compile(r' Q(\d{4})(?= |$)')
WEATHER = re.compile(r'(?:(?:[+-]|VC)?(?:MI|PR|BC|DR|BL|SH|TS|FZ)?(?:RA|DZ|SN|GR|GS|UP|BR|FG|FU|HZ|DU|SA|SQ|PO)|VCTS|TS|RE(?:RA|TS|DZ))+$')

def temperature(value):
    return float(value.replace('M','-'))

def metar(stations):
    reports = []
    for station in stations:
        table = pd.read_csv(ARCHIVE / f'metar/{station}.csv',parse_dates=['valid'],on_bad_lines='skip')
        table = table[table.valid.between(T[0]+OFFSET,T[-1]+OFFSET+pd.Timedelta(hours=1),inclusive='left')]
        for row in table.drop_duplicates(['valid','metar']).itertuples():
            raw = row.metar
            wind = WIND.search(raw)
            body = re.split(r' (?:TEMPO|BECMG|NOSIG|RMK)(?: |$)', raw)[0]
            vis = VIS.search(re.split(r'KT(?: |$)',body,maxsplit=1)[-1]) if wind else None
            temp = TEMPERATURE.search(body)
            qnh = QNH.search(body)
            visibility = np.nan if vis is None else 10.0 if vis[1] in ('CAVOK','9999') else float(vis[1])/1000
            weather = [term for term in body.split() if WEATHER.fullmatch(term)]
            reports.append({
                'station': station, 'utc': row.valid, 'local': row.valid-OFFSET,
                'metar': raw, 'dir': float(wind[1]) if wind and wind[1] != 'VRB' and float(wind[2]) else np.nan,
                'v': float(wind[2])*0.514444 if wind else np.nan,
                'rafaga': float(wind[3])*0.514444 if wind and wind[3] else np.nan,
                'vis': visibility, 'temperatura': temperature(temp[1]) if temp else np.nan,
                'punto_rocio': temperature(temp[2]) if temp else np.nan,
                'qnh': int(qnh[1]) if qnh and 850 <= int(qnh[1]) <= 1100 else np.nan,
                'fenomenos': ' '.join(weather), 'fu': any('FU' in term for term in weather),
            })
    return pd.DataFrame(reports).sort_values(['station','local','metar'])

def at_station_hour(reports):
    x = reports.loc[reports.station.eq('SGAS')].rename(columns={'local':'hora_parte'})
    return pd.merge_asof(pd.DataFrame(index=T).reset_index(), x.sort_values('hora_parte'),
                         left_on='local',right_on='hora_parte',direction='nearest',
                         tolerance=pd.Timedelta('30min')).set_index('local')

def find_extrema(series, prominence=8):
    assert series.notna().all(), series.name
    index, props = find_peaks(series.to_numpy(),prominence=prominence,distance=12)
    return list(zip(series.index[index],props['prominences']))

hourly = pd.read_csv(O/'pm25_horario_estacion_E10.csv',parse_dates=['local'])
v = hourly.pivot(index='local',columns='est',values='pm25').reindex(index=T,columns=range(1,12))
core = v.loc[:,2:10]
cent = core.median(axis=1).where(core.count(axis=1)>=5)
pm = v.assign(nucleo=cent,cerrito=v[11])
pm['estaciones_nucleo'] = core.count(axis=1)
summary = []
for k in [*range(1,12),'nucleo','cerrito']:
    series = pm[k].dropna()
    summary.append([k,len(series),series.min(),series.idxmin() if len(series) else pd.NaT,
                    series.max(),series.idxmax() if len(series) else pd.NaT])
pd.DataFrame(summary,columns=['serie','horas','minimo','hora_minimo','maximo','hora_maximo']).to_csv(
    O/'pm25_extremos_estaciones.csv',index=False,float_format='%.4f')
daily = []
for day, rows in pm.groupby(pm.index.normalize()):
    for name in ['nucleo','cerrito']:
        s = rows[name].dropna()
        daily.append([day,name,len(s),s.min(),s.idxmin(),s.max(),s.idxmax()])
pd.DataFrame(daily,columns=['fecha','serie','horas','minimo','hora_minimo','maximo','hora_maximo']).to_csv(
    O/'pm25_extremos_diarios.csv',index=False,float_format='%.4f')

reports = metar(['SGAS','SARC','SARE','SGES'])
reports.to_csv(O/'metar_leido.csv',index=False)
airport = at_station_hour(reports)
aod = pd.concat([pd.read_csv(H/f'procedencia_aire_hysplit_2019_2020_20261231/salidas/aod_{year}.csv',parse_dates=['utc']) for year in range(INICIO_UTC.year,FIN_UTC.year+1)],ignore_index=True)
aod = aod.drop_duplicates().sort_values('utc')
assert not aod.duplicated(['sat','utc']).any()
aod['local'] = aod.utc - OFFSET
aod = aod.loc[aod.local.between(T[0],T[-1]+pd.Timedelta(hours=1),inclusive='left')].copy()
aod['valida'] = aod.n.ge(10) & aod.aod.notna()
aod.to_csv(O/'aod_50km.csv',index=False)
rain = pd.read_csv(O/'lluvia_cmorph_asuncion.csv',parse_dates=['local']).set_index('local')
assert rain.index.equals(T), (rain.index.min(),rain.index.max(),len(rain))
archive = pd.read_csv(O/'procedencia_humo_horaria.csv',parse_dates=['local']).set_index('local')
assert archive.index.equals(T)
model = pd.read_csv(H/'entrega_meteo_E01_E15/E10/serie_horaria_asuncion.csv')
model['local'] = pd.to_datetime(model.hora_utc,utc=True).dt.tz_localize(None) - OFFSET
model = model.set_index('local').reindex(columns=[
    'capa_limite_centro_wrf_m','capa_limite_era5_m','direccion_centro_wrf_deg',
    'rapidez_centro_wrf_ms','pm25_chimere_centro_ug_m3'])
era5_path = O/'capa_limite_era5_asuncion.csv'
if era5_path.is_file():
    era5 = pd.read_csv(era5_path,parse_dates=['local']).set_index('local').capa_limite_era5_m
    model['capa_limite_era5_m'] = model.capa_limite_era5_m.combine_first(era5)
meteo = pd.read_csv(H/'tesis/data/meteostat_2019_2020/estaciones/86218_2019_2020.csv.gz',parse_dates=['time'])
meteo['local'] = meteo.time.dt.tz_convert(None) - OFFSET
gauge = meteo.set_index('local').prcp.rename('precipitacion_meteostat_mm')
x = pm.join(airport.drop(columns=['utc','station'])).join(rain.drop(columns='utc')).join(gauge)
x = x.join(model).join(archive)
aa = aod.loc[aod.valida].groupby(aod.local.dt.floor('h')).aod.mean().rename('aod')
x = x.join(aa)
x.to_csv(O/'cronologia_horaria.csv',float_format='%.6f')

maxima = find_extrema(x.nucleo)
peaks = []
for i,(t,prominence) in enumerate(maxima):
    previous = maxima[i-1][0] + pd.Timedelta(hours=1) if i else T[0]
    until = maxima[i+1][0] - pd.Timedelta(hours=1) if i+1<len(maxima) else T[-1]
    before = x.loc[previous:t-pd.Timedelta(hours=1),'nucleo'].idxmin()
    after = x.loc[t+pd.Timedelta(hours=1):until,'nucleo'].idxmin()
    window = x.loc[t:after]
    peaks.append([t,prominence,x.at[t,'nucleo'],x.at[t,'cerrito'],x.at[t,'estaciones_nucleo'],
                  before,x.at[before,'nucleo'],after,x.at[after,'nucleo'],
                  window.celda.sum(min_count=1),window.max_3x3.max()])
out = pd.DataFrame(peaks,columns=['local','prominencia','nucleo','cerrito','estaciones','previo',
                                   'nucleo_previo','posterior','nucleo_posterior','lluvia_celda_mm','lluvia_max_3x3_mmh'])
out.to_csv(O/'picos_nucleo.csv',index=False,float_format='%.4f')

for section, table in [('Estaciones',pd.DataFrame(summary)),('Picos principales',out),('AOD',aod)]:
    print(section)
    print(table.to_string(index=False))
cerrito_maxima = find_extrema(x.cerrito)
cerrito_rows = []
for i, (t, prominence) in enumerate(cerrito_maxima):
    until = cerrito_maxima[i+1][0]-pd.Timedelta(hours=1) if i+1<len(cerrito_maxima) else T[-1]
    after = x.loc[t+pd.Timedelta(hours=1):until,'cerrito'].idxmin()
    prior = cerrito_rows[-1][6] if cerrito_rows else x.loc[T[0]:t-pd.Timedelta(hours=1),'cerrito'].idxmin()
    cerrito_rows.append([t,prominence,x.at[t,'cerrito'],x.at[t,'nucleo'],prior,x.at[prior,'cerrito'],after,x.at[after,'cerrito'],
                         x.loc[t:after,'celda'].sum(min_count=1)])
pd.DataFrame(cerrito_rows,columns=['local','prominencia','cerrito','nucleo','previo','cerrito_previo','posterior','cerrito_posterior',
                                  'lluvia_celda_mm']).to_csv(O/'picos_cerrito.csv',index=False,float_format='%.4f')
print('Máximos de Cerrito con el mismo criterio',cerrito_maxima)
print('Horas de lluvia 86218',x.precipitacion_meteostat_mm.count())
print('Partes con FU',reports.loc[reports.fu,['station','local','metar']].to_string(index=False))
