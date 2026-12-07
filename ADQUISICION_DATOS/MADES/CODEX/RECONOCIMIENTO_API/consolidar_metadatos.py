"""Cruza catálogo autenticado con tablas de disponibilidad de las fichas públicas."""
import argparse
from collections import Counter, defaultdict
import csv
import json
from datetime import datetime
import math
from pathlib import Path
import statistics

from inventariar import dump

# Alias de etiquetas públicas, comprobados con los selectores del visor y el nombre del parámetro.
ALIASES = dict(zip(
    ['CO','CO (Prom. 8h)','CO₂','Dir. del Viento','Humedad Relativa','ICA (MP)','ICA (todos)',
     'NO','NO₂','NO₂ (Prom. 1h)','O₃','O₃ (Prom. 8h)','PM₁','PM₁₀','PM₁₀ (Prom. 24h)','PM₁₀₀',
     'PM₂.₅','PM₂.₅ (Prom. 24h)','PM₄','Presión Atmosférica','Punto de Rocío','SO₂','SO₂ (Prom. 24h)',
     'TPC','TSP','Temperatura','Vel. Viento Máx.','Vel. del Viento','Índice de Calor'],
    ['co','co_8h','co2','wind_direction','relative_humidity','aqi_pm','aqi','no','no2','no2_1h',
     'o3','o3_8h','pm1','pm10','pm10_24h','pm100','pm25','pm25_24h','pm4','pressure',
     'dew_point','so2','so2_24h','tpc','tsp','temperature','wind_speed_max','wind_speed','heat_index'],
    strict=True))


def build(en_linea,visor,out):
    def get(dir,name):
        return json.loads((dir/f'{name}.json').read_text())

    current = {(s['id'],g['parameter_name']):(s['data_from'],s['data_to'])
               for g in get(en_linea,'parametros') for s in g['stations']}
    frames = get(visor,'variables')
    info = {s['id']:s for s in get(visor,'fichas')}
    assert not (set(r['Variable'] for r in frames)-set(ALIASES))
    rows=[]
    pairs={}
    for public in frames:
        sid = public['id']
        name = ALIASES[public['Variable']]
        dates = [datetime.strptime(public[k],'%d/%m/%Y %H:%M') for k in ('Desde','Hasta')]
        count = int(public['Registros'].replace(',',''))
        key=(sid,name)
        assert key not in pairs
        pairs[key]=dict(filas=count,inicio=dates[0],fin=dates[1])
        exact=current.get(key)
        diffs=[(d-datetime.fromisoformat(b)).total_seconds() for d,b in zip(dates,exact)] if exact else []
        rows.append(dict(estacion=sid,parametro=name,rotulo=public['Variable'],familia=public['categoria'],
                         inicio_publico=dates[0],fin_publico=dates[1],filas_publico=count,estado=public['Estado'],
                         en_api=bool(exact),delta_inicio_s=diffs[0] if diffs else None,delta_fin_s=diffs[1] if diffs else None,
                         ficha=public['url'],instrumento_descrito=info[sid].get('Nombre'),
                         red=info[sid].get('Red'),fuente=info[sid].get('Fuente Datos')))
    dump(out/'disponibilidad_visor.tsv',rows)
    dump(out/'instrumentos_documentados.tsv',[
        dict(estacion=k,ficha=v['url'],descripcion=v.get('Nombre'),red=v.get('Red'),fuente=v.get('Fuente Datos'))
        for k,v in sorted(info.items())])
    matched=set(pairs)&set(current)
    density,all_counts=defaultdict(list),defaultdict(int)
    for k in matched:
        v=pairs[k]
        days=(v['fin']-v['inicio']).total_seconds()/86400
        if days>0: density[k[0]].append(v['filas']/days)
        all_counts[k[0]]+=v['filas']
    stats=[]
    for (sid,name),(a,b) in sorted(current.items()):
        a,b=map(datetime.fromisoformat,(a,b))
        years=1+b.year-a.year
        days=(b-a).total_seconds()/86400
        if (sid,name) in matched:
            v=pairs[(sid,name)]
            stats.append(dict(estacion=sid,parametro=name,escenario='conteo público',filas=v['filas'],
                              ventanas_anuales=years,paginas_min=max(years,math.ceil(v['filas']/100))))
        else:
            for label, rate in [('densidad pública mediana de la estación',statistics.median(density[sid])),
                               ('denso horario para pares sin conteo',24),('denso 5 min para pares sin conteo',288)]:
                n=int(days*rate)+1
                stats.append(dict(estacion=sid,parametro=name,escenario=label,filas=n,
                                  ventanas_anuales=years,paginas_min=max(years,math.ceil(n/100))))
    dump(out/'volumen_con_conteos_publicos.tsv',stats)
    print('Pares cotejados API–visor:',len(matched),'solo API:',len(set(current)-set(pairs)),'solo visor:',len(set(pairs)-set(current)))
    print('Número de filas en los conteos públicos cotejados:',sum(all_counts.values()))
    for label in dict.fromkeys(v['escenario'] for v in stats):
        items=[v for v in stats if v['escenario']==label]
        print(label, 'filas', sum(v['filas'] for v in items),'mínimo páginas',sum(v['paginas_min'] for v in items))
    big=[r for r in rows if (r['delta_inicio_s'] is not None and abs(r['delta_inicio_s'])>=60) or
         (r['delta_fin_s'] is not None and abs(r['delta_fin_s'])>=60)]
    print('Pares con alguna diferencia API–visor >= 1 min (sin conversión):',len(big))
    print('Sin correspondencia pública:',','.join(sorted({k[1] for k in set(current)-set(pairs)})))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('en_linea','visor','tablas'): p.add_argument(name,type=Path)
    args=p.parse_args()
    build(args.en_linea,args.visor,args.tablas)
