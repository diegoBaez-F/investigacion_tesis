#!/usr/bin/env python3
"""Inventario local MADES. Lee Parquet y el archivo legado sin modificar insumos."""
import argparse
import csv
from collections import Counter
from datetime import timedelta
from hashlib import file_digest, sha256
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import xlrd

YEARS = (2019,2020,2021)
PM = ('pm25','pm10')
DATE_FIELDS = ('datetime_utc','date_time','timestamp','fecha')
DERIVED_FOLDERS = ('03_data_curated','04_features')
LEGACY = 'MADES_PARAGUAY (libro legado)'


def save(output,name,data):
    pd.DataFrame(data).to_csv(output/f'{name}.tsv',sep='\t',index=False,na_rep='',
                              float_format='%.10g',lineterminator='\n')


def parquet_inventory(root, exp):
    # Se inventaría una sola vez el archivo real al que apunta source_raw.
    groups = [(p,'parquet_historico') for p in sorted(root.rglob('*.parquet'))]
    later = exp/'01_data_raw'/'mades'/'pm10'
    groups.extend((p,'parquet_pm10_adicional') for p in sorted(later.rglob('*.parquet')))
    for folder in DERIVED_FOLDERS:
        groups.extend((p,'parquet_derivado') for p in sorted((exp/folder).rglob('*.parquet'))
                      if 'mades' in p.name.lower())
    assert groups and len({p.resolve() for p,_ in groups})==len(groups)
    rows=[]
    stations=set()
    month_count=Counter()
    for path,kind in groups:
        file=pq.ParquetFile(path)
        columns=file.schema_arrow.names
        field=next((f for f in DATE_FIELDS if f in columns),None)
        if field is None:
            raise ValueError(f'Falta identificar el reloj de {path}')
        timestamps=pd.to_datetime(file.read(columns=[field]).column(field).to_pandas(),errors='raise')
        time_year=timestamps.dt.year
        pollutants=[f for f in columns if f in PM or f in ('pm25_mean','pm10_mean','pm25_regional_mean')]
        station=path.relative_to(root).parts[0] if kind=='parquet_historico' else (
            path.parent.name if kind=='parquet_pm10_adicional' else '')
        row=dict(familia=kind,ubicacion=str(path),estacion_directorio=station,variables_pm='|'.join(pollutants),
                 filas=file.metadata.num_rows,bytes=path.stat().st_size,reloj=field,
                 tipo_reloj=str(timestamps.dtype),desde=timestamps.min(),hasta=timestamps.max(),
                 anios_internos='|'.join(map(str,sorted(time_year.dropna().astype(int).unique()))),
                 fechas_faltantes=int(timestamps.isna().sum()))
        labels={col:'pm25' if 'pm25' in col else 'pm10' for col in pollutants}
        if station:
            stations.add((kind,station))
        for year in YEARS:
            within=time_year==year
            row[f'filas_fecha_{year}']=int(within.sum())
            for tag in PM:
                picked=next((col for col,label in labels.items() if label==tag),None)
                if picked is None or not within.any():
                    count=0
                else:
                    values=file.read(columns=[picked]).column(picked).to_pandas()
                    numeric=np.isfinite(pd.to_numeric(values[within],errors='coerce'))
                    count=int(numeric.sum())
                    if station:
                        months=timestamps[within][numeric].dt.month.value_counts()
                        for month,n in months.items():
                            month_count[kind,station,year,int(month),tag]+=int(n)
                row[f'{tag}_numericos_{year}']=count
        rows.append(row)
    by_month=[dict(familia=kind,estacion_directorio=station,anio=y,mes=m,
                   **{f'{tag}_numericos':month_count[kind,station,y,m,tag] for tag in PM})
              for kind,station in sorted(stations) for y in YEARS for m in range(1,13)]
    assert sum(sum(r[f'{tag}_numericos'] for tag in PM) for r in by_month)==sum(
        sum(r[f'{tag}_numericos_{y}'] for tag in PM for y in YEARS) for r in rows if r['estacion_directorio'])
    return rows,by_month


def fingerprint(p):
    with p.open('rb') as source:
        return file_digest(source,'sha256').hexdigest()


def archive(root, path):
    with ZipFile(path) as source:
        rows=[]
        for item in source.infolist():
            if item.is_dir():
                continue
            local=root/item.filename
            digest=sha256(source.read(item)).hexdigest()
            rows.append(dict(zip=str(path),archivo=item.filename,bytes=item.file_size,sha256=digest,
                             coincide_sha256=local.is_file() and fingerprint(local)==digest))
    return rows


def inspect_workbook(path):
    book=xlrd.open_workbook(path)
    assert book.nsheets==1
    sheet=book.sheet_by_index(0)
    assert sheet.row_values(1)[4:6]==['PM10','PM25']
    stamps=[xlrd.xldate_as_datetime(sheet.cell_value(i,0),book.datemode) for i in range(3,sheet.nrows)]
    assert all(b-a==timedelta(hours=1) for a,b in zip(stamps,stamps[1:]))
    vals={}
    for k,j in [('pm10',4),('pm25',5)]:
        types={sheet.cell_type(i,j) for i in range(3,sheet.nrows)}
        assert types <= {xlrd.XL_CELL_EMPTY,xlrd.XL_CELL_NUMBER}, (path,k,types)
        vals[k]=[sheet.cell_value(i,j) if sheet.cell_type(i,j)==xlrd.XL_CELL_NUMBER else np.nan
                 for i in range(3,sheet.nrows)]
    frame=pd.DataFrame(vals,index=pd.DatetimeIndex(stamps,name='marca_sin_huso'))
    row=dict(archivo=str(path),estacion=sheet.cell_value(0,4),hoja=sheet.name,filas_horarias=len(frame),
             fecha_inicial=min(stamps),fecha_final=max(stamps),sha256=fingerprint(path))
    for k in PM:
        series=frame[k].dropna()
        row[f'{k}_n']=len(series)
        row[f'{k}_primera_celda_numerica']=series.index.min()
        row[f'{k}_primero_positivo']=series[series>0].index.min()
        row[f'{k}_ultimo_numerico']=series.index.max()
    return frame,row


def counts(group):
    data=dict(filas_horarias=len(group))
    for k in PM:
        v=group[k].dropna()
        data.update({f'{k}_numericos':len(v),f'{k}_horas_vacias':len(group)-len(v),
                     f'{k}_negativos':int((v<0).sum()),f'{k}_ceros':int((v==0).sum()),
                     f'{k}_positivos':int((v>0).sum()),
                     f'{k}_dias_con_numericos':len(set(v.index.date))})
    valid=group[list(PM)].notna().all(axis=1)
    data.update(pares_numericos=int(valid.sum()),
                pares_no_negativos=int((valid & group[list(PM)].ge(0).all(axis=1)).sum()),
                dias_con_ambos=len(set(group[valid].index.date)))
    return data


def workbook_coverage(root):
    all_books=[]
    files=[]
    for source in sorted(root.glob('* completo.xls')):
        frame,summary=inspect_workbook(source)
        all_books.append(frame)
        files.append(summary)
    all_data=pd.concat(all_books).sort_index()
    assert all_data.index.is_unique
    scope=all_data[all_data.index.year.isin(YEARS)]
    monthly=[]
    annual=[]
    empty=scope.iloc[:0]
    for year in YEARS:
        yr=scope[scope.index.year==year]
        label='sin libro localizado' if yr.empty else 'XLS legado'
        annual.append(dict(estacion=LEGACY,fuente=label,anio=year,**counts(yr)))
        for month in range(1,13):
            selected=yr[yr.index.month==month] if len(yr) else empty
            monthly.append(dict(estacion=LEGACY,fuente=label,anio=year,mes=month,**counts(selected)))
    return scope,files,annual,monthly


def overlap(legacy, fiuna):
    # Se cruza la fecha escrita, sin convertir husos ni asignar el soporte horario.
    with (fiuna/'ventanas.tsv').open(newline='',encoding='utf-8') as source:
        events=list(csv.DictReader(source,delimiter='\t'))
    prior=pd.read_csv(fiuna/'tablas'/'diario.tsv',sep='\t',usecols=['estacion','fecha','marcas_presentes'],
                      parse_dates=['fecha'])
    date=legacy.index.normalize()
    rows=[]
    joint=[]
    for st,frame in prior.groupby('estacion'):
        for year in YEARS:
            both=frame[(frame.fecha.dt.year==year)&(frame.marcas_presentes>0)]
            legacy_y=legacy[legacy.index.year==year]
            available_days=legacy_y[list(PM)].notna().all(axis=1)
            common=set(legacy_y.index[available_days].normalize()) & set(both.fecha)
            common_pos=set(legacy_y.index[legacy_y[list(PM)].gt(0).all(axis=1)].normalize()) & set(both.fecha)
            joint.append(dict(estacion_fiuna=st,anio=year,dias_fiuna_con_registros=len(both),
                              dias_comunes_ambas_fracciones_numericas=len(common),
                              dias_comunes_ambas_fracciones_positivas=len(common_pos),
                              primer_dia_comun=min(common,default=None),ultimo_dia_comun=max(common,default=None)))
    for event in events:
        anchor=pd.Timestamp(event['ancla'])
        day=anchor.normalize()
        station=int(event['estacion'])
        context=dict(episodio=event['episodio'],estacion_fiuna=station,ancla_fiuna=event['ancla'])
        for width in (7,14):
            for side, a, b in [('antes',day-pd.Timedelta(days=width),day),('dia',day,day+pd.Timedelta(days=1)),
                               ('despues',day+pd.Timedelta(days=1),day+pd.Timedelta(days=1+width))]:
                sel=legacy[(date>=a)&(date<b)]
                reference=prior[(prior.estacion==station)&(prior.fecha>=a)&(prior.fecha<b)]
                common=set(sel.index[sel[list(PM)].notna().all(axis=1)].normalize())&set(
                    reference.loc[reference.marcas_presentes>0,'fecha'])
                rows.append(dict(context,radio_dias=width,tramo=side,inicio=a,fin_exclusivo=b,
                                 dias_comunes_fiuna_con_ambos_pm=len(common),**counts(sel)))
    return joint,rows


def station_metadata(exp):
    import json
    file=exp/'01_data_raw'/'stations_metadata'/'mades_api'/'mades_stations.json'
    data=json.loads(file.read_text())['data']
    return [dict(id=r['id'],nombre=r['name'],tipo_catalogo=r['type'],ciudad=r['city'],departamento=r['department'])
             for r in sorted(data,key=lambda x:x['id'])]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('historico',type=Path)
    p.add_argument('experimento',type=Path)
    p.add_argument('zip',type=Path)
    p.add_argument('transiciones_fiuna',type=Path)
    p.add_argument('salida',type=Path)
    a=p.parse_args()
    if a.historico.resolve()==a.salida.resolve() or a.historico.resolve() in a.salida.resolve().parents:
        p.error('Guarde los resultados fuera del archivo histórico.')
    tables=a.salida/'tablas'
    tables.mkdir(parents=True,exist_ok=True)
    files,station_month=parquet_inventory(a.historico,a.experimento)
    archive_files=archive(a.historico,a.zip)
    legacy,books,annual,monthly=workbook_coverage(a.historico)
    joint,events=overlap(legacy,a.transiciones_fiuna)
    for name,rows in [('inventario_parquet',files),('parquet_pm_por_estacion_mes',station_month),('contenido_zip',archive_files),
                      ('libros_legados',books),('mades_xls_anual_2019_2021',annual),
                      ('mades_xls_mensual_2019_2021',monthly),('dias_comunes_mades_fiuna',joint),
                      ('ventanas_transiciones',events),('catalogo_api_local',station_metadata(a.experimento))]:
        save(tables,name,rows)
    zero=sum(row[f'filas_fecha_{y}'] for row in files for y in YEARS)
    print('Parquet auditados por familia:',pd.Series([row['familia'] for row in files]).value_counts().to_dict())
    print('Filas fechadas 2019–2021 en esos Parquet:',zero)
    print('Entradas ZIP idénticas a su copia extraída:',sum(r['coincide_sha256'] for r in archive_files),'/',len(archive_files))
    print('XLS 2021:',annual[-1])


if __name__=='__main__':
    main()
