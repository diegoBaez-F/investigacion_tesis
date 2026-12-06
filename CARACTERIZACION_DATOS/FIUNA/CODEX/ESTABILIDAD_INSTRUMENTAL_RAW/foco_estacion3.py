#!/usr/bin/env python3
"""Examina a cinco minutos la corrida de ceros más larga de Estacion3 en 2021."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from analizar_estabilidad import PM, load_file

STATION = 'Estacion3'
YEAR = 2021


def analyze(raw, root):
    tables = root/'tablas'
    source = pd.read_csv(tables/'fuentes_raw.tsv',sep='\t')
    expected = dict(zip(source.archivo,source.sha256))
    runs = pd.read_csv(tables/'corridas_constantes_12_o_mas.tsv',sep='\t',parse_dates=['inicio','fin'])
    selection = runs[(runs.estacion==STATION) & (runs.variable=='PM25')
                     & (runs.inicio.dt.year==YEAR) & (runs.valor==0)]
    event = selection.sort_values(['marcas','inicio'],ascending=[False,True]).iloc[0]
    blocks = []
    for i in range(1,12):
        station = f'Estacion{i}'
        data = load_file(raw/f'Datos {YEAR}'/f'{station}.csv',YEAR,station,expected,[],[])
        data['estacion'] = station
        blocks.append(data)
    data = pd.concat(blocks,ignore_index=True)
    s = data[data.estacion==STATION].copy()
    s['fecha'] = s.marca.dt.normalize()
    s['tripleta'] = s[list(PM)].notna().all(axis=1)
    s['triple_cero'] = (s[list(PM)]==0).all(axis=1)
    daily = s.groupby('fecha').agg(filas=('marca','size'),tripletas=('tripleta','sum'),
                                  triples_ceros=('triple_cero','sum'))
    daily['triple_cero_pct'] = 100*daily.triples_ceros/daily.tripletas
    daily.to_csv(tables/'estacion3_ceros_diarios_2021.tsv',sep='\t',float_format='%.10g')
    hour = pd.Timedelta(hours=1)
    around = data[data.marca.between(event.inicio-hour,event.fin+hour)].copy()
    around['dentro_corrida'] = around.marca.between(event.inicio,event.fin)
    assert len(around[around.dentro_corrida & around.estacion.eq(STATION)])==event.marcas
    keep = ['estacion','marca','id','linea',*PM,'hr','dentro_corrida']
    around[keep].to_csv(tables/'estacion3_corrida_y_pares_2021.tsv',sep='\t',index=False,float_format='%.12g')
    around['pm25_positivo'] = around['PM25']>0
    event_rows = around[around.dentro_corrida]
    stats = event_rows.groupby('estacion').agg(filas=('marca','size'),marcas=('marca','nunique'),
               pm25_numericos=('PM25','count'),pm25_positivos=('pm25_positivo','sum'),
               pm25_min=('PM25','min'),pm25_max=('PM25','max'),
               hr_min=('hr','min'),hr_max=('hr','max')).reset_index()
    own_raw = pd.read_csv(raw/f'Datos {YEAR}'/f'{STATION}.csv',sep=';',header=None,
                          usecols=[6,7,8,9],names=['temperatura','hr','presion','bateria'])
    extract = own_raw.iloc[event_rows[event_rows.estacion==STATION].linea.to_numpy()-1]
    for k in ('temperatura','hr','presion','bateria'):
        stats.loc[stats.estacion==STATION,k+'_distintos'] = extract[k].nunique()
        stats.loc[stats.estacion==STATION,k+'_min'] = extract[k].min()
        stats.loc[stats.estacion==STATION,k+'_max'] = extract[k].max()
    stats.to_csv(tables/'estacion3_corrida_resumen.tsv',sep='\t',index=False,float_format='%.12g')
    return daily,event,around


def plot(daily,event,values,root):
    fig, axes = plt.subplots(2,1,figsize=(9.8,6.3),layout='constrained')
    a,b=axes
    a.plot(daily.index,daily.triple_cero_pct,color='#1b6980',linewidth=1.2)
    a.axvline(event.inicio,color='#994e24',linewidth=1,linestyle=':')
    a.set(ylim=(0,102),ylabel='Tripletas en cero (%)')
    a.set_title('A. Estación 3 · proporción diaria de ceros simultáneos',loc='left')
    a.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    a.xaxis.set_major_formatter(mdates.DateFormatter('%m/%Y'))
    own=values[values.estacion==STATION]
    peers=values[values.estacion!=STATION]
    b.axvspan(event.inicio,event.fin,color='#e9dfcd',label='Corrida de ceros en estación 3',zorder=-3)
    b.scatter(peers.marca,peers.PM25,s=8,c='#587080',alpha=.37,linewidths=0,
              label='Otras estaciones · lecturas crudas')
    b.scatter(own.marca,own.PM25,s=11,c='#a23d22',linewidths=0,label='Estación 3 · lecturas crudas')
    b.set(ylabel='PM₂,₅ (µg/m³)',xlabel='Hora del CSV')
    b.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    b.set_title(f'B. {event.inicio:%d/%m/%Y} · lecturas simultáneas a cinco minutos',loc='left')
    for ax in axes:
        ax.grid(axis='y',alpha=.22)
        ax.spines[['top','right']].set_visible(False)
    b.legend(loc='upper center',bbox_to_anchor=(.5,-.23),ncol=3,frameon=False,fontsize=9)
    fig.savefig(root/'figuras'/'05_foco_estacion3.pdf',metadata=dict(CreationDate=None,ModDate=None))
    plt.close(fig)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('raw',type=Path)
    parser.add_argument('resultado',type=Path)
    args=parser.parse_args()
    (args.resultado/'figuras').mkdir(parents=True,exist_ok=True)
    result=analyze(args.raw,args.resultado)
    plot(*result,args.resultado)
