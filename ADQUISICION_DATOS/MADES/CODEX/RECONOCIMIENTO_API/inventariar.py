"""Inventario retrospectivo y comparación con el reconocimiento limitado de la API."""
import argparse
from collections import defaultdict
import csv
from datetime import date, datetime
import hashlib
import json
import math
from pathlib import Path
import re
from statistics import median

import pandas as pd
import pyarrow.parquet as pq

STATION_LINE = re.compile(r'^\s*\d+\s+(\d+)\s+(.+?)\s+(True|False)\s+(True|False)\s*$')
RANGE_LINE = re.compile(r'^\s*(\d+)\s+\|\s*(.*?)\s+\|\s*(.*?)\s+→\s+(.*?)\s*$')


def parse_nb(path):
    nb = json.loads(path.read_text())
    def output(i):
        return ''.join(''.join(o.get('text',[])) for o in nb['cells'][i-1].get('outputs',[]))
    groups = []
    code = ''
    for line in output(14).splitlines():
        if re.fullmatch(r'Parámetro: [\w.-]+',line):
            code = line.split(' ',1)[1]
        match = RANGE_LINE.fullmatch(line)
        if match and code:
            sid,name,start,end = match.groups()
            if not re.fullmatch(r'\d{4}-\d\d-\d\d \d\d:\d\d:\d\d',start) or not re.fullmatch(r'\d{4}-\d\d-\d\d \d\d:\d\d:\d\d',end):
                continue
            groups.append(dict(parametro=code,estacion=int(sid),nombre=name,inicio=start,fin=end))
    names = []
    for line in output(2).splitlines():
        m = STATION_LINE.fullmatch(line)
        if m:
            sid,name,active,collect = m.groups()
            names.append(dict(id=int(sid),name=name,is_active=active,is_collecting_data=collect))
    return names,groups


def stats_times(index):
    t = pd.DatetimeIndex(pd.to_datetime(index,errors='coerce',utc=True)).dropna().sort_values()
    d = t.to_series().diff().dt.total_seconds().dropna()
    pos = d[d>0]
    counts = pos.value_counts()
    return dict(inicio=t.min().isoformat() if len(t) else '',fin=t.max().isoformat() if len(t) else '',
                marcas_validas=len(t),marcas_unicas=t.nunique(),
                intervalo_modal_s=float(counts.index[0]) if len(counts) else '',
                intervalo_modal_n=int(counts.iloc[0]) if len(counts) else '',
                saltos_positivos=len(pos),ultimo_hueco_max_s=float(pos.max()) if len(pos) else '')


def dump(path,rows):
    if not rows: return
    cols=list(dict.fromkeys(k for r in rows for k in r))
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,cols,delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def read(path):
    return json.loads(path.read_text()) if path.is_file() else []


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('notebook',type=Path)
    p.add_argument('archivo_estaciones',type=Path)
    p.add_argument('historico',type=Path,help='raíz de data/mades')
    p.add_argument('en_linea',type=Path)
    p.add_argument('salida',type=Path)
    args=p.parse_args()
    out=args.salida
    out.mkdir(exist_ok=True,parents=True)
    old, ranges=parse_nb(args.notebook)
    olds=read(args.archivo_estaciones)['data']
    current=read(args.en_linea/'estaciones.json')
    params=read(args.en_linea/'parametros.json')
    samples=read(args.en_linea/'muestras.json')
    catalog_log=read(args.en_linea/'consultas.json')
    states={q['etiqueta']:q.get('estado') for q in catalog_log.get('solicitudes',[])} if isinstance(catalog_log,dict) else {}
    detail={s.get('id'):s for s in read(args.en_linea/'detalles.json')}
    for name,data in [('estaciones_notebook',old),('estaciones_archivadas',olds),('parametros_notebook',ranges),('estaciones_actuales',current)]:
        dump(out/f'{name}.tsv', data)
    keys = ('name','type','station_code','city','department','latitude','longitude','is_active','is_collecting_data','is_under_maintenance')
    cat = []
    for sid in sorted({r['id'] for r in old+olds+current}):
        a,b,c = (next((r for r in v if r['id']==sid),{}) for v in (old,olds,current))
        row=dict(estacion=sid,nombre_notebook=a.get('name',''),en_json_archivado=bool(b),
                 en_listado_actual=bool(c) if states.get('catalogo_estaciones')==200 else '',
                 campos_modificados=','.join(k for k in keys if k in b and k in c and b[k]!=c[k]))
        for k in keys:
            row['anterior_'+k]=b.get(k,'')
            row['actual_'+k]=c.get(k,'')
        row.update({k:v for k,v in detail.get(sid,{}).items() if k in ('instrument','instrumentation','manufacturer','model')})
        cat.append(row)
    dump(out/'comparacion_estaciones.tsv',cat)
    files=[]
    other=[]
    series=defaultdict(list)
    for f in sorted(args.historico.rglob('*')):
        if not f.is_file() or '.ipynb_checkpoints' in f.parts: continue
        if f.suffix!='.parquet':
            other.append(dict(archivo=str(f.relative_to(args.historico)),bytes=f.stat().st_size,formato=f.suffix))
            continue
        m=re.fullmatch(r'(.+)_(\d{4})', f.stem)
        if not m: continue
        field, year=m.groups()
        pf=pq.ParquetFile(f)
        schema=pf.schema_arrow
        timecol=next((n for n in schema.names if n in ('date_time','__index_level_0__','timestamp')),None)
        z=pf.read(columns=[timecol]).column(0).to_pandas() if timecol else []
        st=stats_times(z)
        sid=int(f.parent.name) if f.parent.name.isdigit() else None
        row=dict(estacion=sid,parametro=field,anio_archivo=year,archivo=str(f.relative_to(args.historico)),
                 filas=pf.metadata.num_rows,bytes=f.stat().st_size,columna_tiempo=timecol,
                 tipo_tiempo=str(schema.field(timecol).type) if timecol else '',**st)
        files.append(row)
        if sid: series[(sid,field)].append(row)
    dump(out/'parquet_archivados.tsv',files)
    dump(out/'otros_archivos_historicos.tsv',other)
    sample_stats=[]
    for s in samples:
        rows=s['filas']
        stats=stats_times([r.get('date_time') for r in rows])
        sample_stats.append(dict(estacion=s['estacion'],parametro=s['parametro'],fecha=s['fecha'],pagina=s['pagina'],
                                 filas=len(rows),unidades_en_fila='|'.join(sorted({str(r.get('unit') or r.get('units')) for r in rows if r.get('unit') or r.get('units')})),**stats))
    dump(out/'muestras_conteos.tsv',sample_stats)
    rates={}; by_pair={}
    for s in sample_stats:
        value=s['intervalo_modal_s']
        if value and s['saltos_positivos'] and s['intervalo_modal_n']>=3:
            rates.setdefault(s['parametro'],[]).append(value)
            by_pair[(s['estacion'],s['parametro'])]=value
    online_limits=[]
    for e in params:
        field=e['parameter_name']
        for s in e['stations']:
            sid=s.get('id')
            row=dict(parametro=field,estacion=sid,nombre=s.get('name'),inicio=s.get('data_from'),fin=s.get('data_to'),
                     unidad=s.get('unit') or s.get('units') or s.get('unit_symbol') or e.get('unit') or e.get('units') or e.get('unit_symbol'),
                     resolucion_documentada=s.get('resolution') or s.get('frequency') or s.get('sampling_interval') or e.get('resolution') or e.get('frequency') or e.get('sampling_interval'),
                     en_listado_activo=sid in {v['id'] for v in current})
            old_rows=series[(sid,field)]
            c=by_pair.get((sid,field))
            prev=[r for r in old_rows if r['intervalo_modal_n']!='' and r['intervalo_modal_n']>=3]
            if c: origin='muestra exacta actual'
            elif prev:
                c=max(prev,key=lambda r:r['intervalo_modal_n'])['intervalo_modal_s']
                origin='parquet histórico de la serie'
            else: origin=''
            row.update(intervalo_observado_s=c,procedencia_intervalo=origin,n_archivos_historicos=len(old_rows))
            online_limits.append(row)
    dump(out/'parametros_actuales_por_estacion.tsv',online_limits)
    compare=[]
    for k in sorted({(r['estacion'],r['parametro']) for r in ranges+online_limits}):
        a=next((r for r in ranges if (r['estacion'],r['parametro'])==k),{})
        b=next((r for r in online_limits if (r['estacion'],r['parametro'])==k),{})
        compare.append(dict(estacion=k[0],parametro=k[1],inicio_historico=a.get('inicio'),fin_historico=a.get('fin'),
                            inicio_actual=b.get('inicio'),fin_actual=b.get('fin'),
                            estado=('ambos' if a and b else 'solo actual' if b else 'solo histórico') if states.get('catalogo_parametros')==200 else 'actual sin cotejo'))
    dump(out/'comparacion_parametros.tsv',compare)
    volume=[]
    json_rate=[]
    if isinstance(catalog_log,dict):
        json_rate=[q['bytes']/q['filas'] for q in catalog_log['solicitudes'] if q.get('consulta',{}).get('per_page') and q.get('estado')==200 and q.get('filas',0)>=8]
    byte_row=sum(r['bytes'] for r in files)/sum(r['filas'] for r in files)
    bytes_json=median(json_rate) if json_rate else None
    basis=online_limits if states.get('catalogo_parametros')==200 else ranges
    for r in basis:
        field=r['parametro']; sid=r['estacion']
        if not r.get('inicio') or not r.get('fin'): continue
        start,end=(datetime.fromisoformat(r[k]) for k in ('inicio','fin'))
        span=(end-start).total_seconds()
        windows=1+end.year-start.year
        prev=[x for x in series[(sid,field)] if x['intervalo_modal_n']!='' and x['intervalo_modal_n']>=3]
        candidates=[(r.get('intervalo_observado_s'), r.get('procedencia_intervalo'))]
        if prev:
            chosen=max(prev,key=lambda x:x['intervalo_modal_n'])
            candidates.append((chosen['intervalo_modal_s'],'parquet histórico de la serie'))
        for seconds,label in [(3600,'denso 1 hora'),(300,'denso 5 minutos'),(60,'denso 1 minuto')]+[q for q in candidates[:1] if q[0]]+([candidates[1]] if len(candidates)>1 and not candidates[0][0] else []):
            n=math.floor(span/seconds)+1
            pages_min=max(windows,math.ceil(n/100))
            volume.append(dict(fuente='actual' if basis is online_limits else 'histórico celda 14',
                               estacion=sid,parametro=field,inicio=r['inicio'],fin=r['fin'],
                               escenario=label,segundos=seconds,ventanas_anuales=windows,filas_estimadas=n,
                               paginas_min_densas=pages_min,paginas_max_densas=pages_min+windows-1,
                               bytes_parquet_proxy=round(n*byte_row),bytes_http_proxy=round(n*bytes_json) if bytes_json else None))
    dump(out/'volumen_escenarios.tsv',volume)
    print('Estaciones históricas notebook/JSON y actuales:',len(old),len(olds),len(current))
    print('Parámetros históricos/actuales:',len({r["parametro"] for r in ranges}),len(params))
    print('Pares históricos/actuales:',len(ranges),len(online_limits))
    print('Parquet y filas:',len(files),sum(r['filas'] for r in files), 'bytes',sum(r['bytes'] for r in files))
    print('Bytes por fila de Parquet histórico y HTTP proxy:',byte_row,bytes_json)
    for label in ['denso 1 hora','denso 5 minutos','denso 1 minuto']:
        rows=[r for r in volume if r['escenario']==label]
        print(label,{k:sum(r.get(k) or 0 for r in rows) for k in ('filas_estimadas','paginas_min_densas','paginas_max_densas','bytes_parquet_proxy','bytes_http_proxy')})


if __name__=='__main__':
    main()
