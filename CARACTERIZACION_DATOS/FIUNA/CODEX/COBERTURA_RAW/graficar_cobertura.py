#!/usr/bin/env python3
"""Figuras derivadas del inventario de cobertura, sin acceso a los archivos crudos."""
import argparse
from collections import Counter
import csv
from datetime import datetime, timedelta
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, ListedColormap, PowerNorm
from matplotlib.patches import Patch
import numpy as np

from analizar_cobertura import ABSENT, START, STEP, STATIONS, YEARS, SLOTS_DAY, dt, grid_index

MONTHS = ('ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic')
YEAR_COLORS = ('#34618a','#ac542a','#367867')
GRAY = '#dfdfdf'


def read_table(root, name):
    with (root/'tablas'/f'{name}.tsv').open(encoding='utf-8', newline='') as source:
        return list(csv.DictReader(source, delimiter='\t'))


def labeled_stations(ax):
    ax.set_yticks(range(len(STATIONS)), labels=[str(s) for s in STATIONS])
    ax.set_ylabel('Estación')


def save(fig, output, name):
    fig.savefig(output/f'{name}.pdf', dpi=210, metadata={'CreationDate': None, 'ModDate': None})
    plt.close(fig)


def heatmap(root, output):
    months = [(y,m) for y in YEARS for m in range(1,13) if y>2019 or m>=4]
    matrix = np.full((len(STATIONS),len(months)),np.nan)
    for row in read_table(root,'cobertura_mensual'):
        year, month = int(row['anio']),int(row['mes'])
        if (year,month) not in months or not row['cobertura_temporal_pct']:
            continue
        idx = int(row['estacion'][8:])-1
        matrix[idx,months.index((year,month))] = float(row['cobertura_temporal_pct'])
    fig,ax=plt.subplots(figsize=(13.3,4.6), layout='constrained')
    cmap = plt.get_cmap('YlGnBu').with_extremes(bad=GRAY)
    image=ax.imshow(matrix,aspect='auto',cmap=cmap,vmin=0,vmax=100,interpolation='none')
    for row in read_table(root,'cobertura_mensual'):
        y,m = int(row['anio']),int(row['mes'])
        if (y,m) in months and 0<int(row['esperadas_reticula'])<int(row['posiciones_calendario']):
            col,st=months.index((y,m)),int(row['estacion'][8:])-1
            ax.scatter(col,st,s=16,facecolors='white',edgecolors='#161616',linewidths=0.65,zorder=5)
    for i, (year, month) in enumerate(months):
        if month==1:
            ax.axvline(i-0.5,color='white',linewidth=1.4)
        if month==1 or i==0:
            indices=[j for j,(y,m) in enumerate(months) if y==year]
            ax.text(np.mean(indices),1.035,str(year),transform=ax.get_xaxis_transform(),
                    ha='center',va='bottom',fontweight='bold')
    ax.set_xticks(range(len(months)),labels=[MONTHS[m-1] for y,m in months],rotation=55,ha='right')
    labeled_stations(ax)
    ax.set_title('Cobertura temporal mensual',loc='left',pad=30)
    fig.colorbar(image,ax=ax,pad=0.02,label='Marcas con registro (%)')
    fig.supxlabel('Gris: fuera del intervalo observado  ·  Círculo: mes observado parcialmente',
                  fontsize=10,ha='left',x=0.012)
    save(fig,output,'01_cobertura_mensual')


def timeline(root, output, states):
    day_start=datetime(2019,4,1)
    last=datetime(2022,1,1)
    day_offset=grid_index(day_start.toordinal()*1440)
    daily=states[:,day_offset:].reshape(len(STATIONS),-1,SLOTS_DAY)
    eligible=(daily>=ABSENT).sum(axis=2)
    missing=(daily==ABSENT).sum(axis=2)
    fractions=np.divide(missing*100,eligible,where=eligible>0,
                        out=np.full(eligible.shape,np.nan,dtype=float))

    # Primer máximo de coincidencia entre las 12 y las 14 del mes con más saltos de 25 min de 2020.
    focus=[r for r in read_table(root,'saltos25_cronologicos') if r['anio']=='2020']
    monthly = Counter()
    for row in focus:
        monthly[row['marca_presente_anterior'][:7]] += int(row['cantidad_estaciones'])
    peak_month = monthly.most_common(1)[0][0]
    midday = [r for r in focus if r['marca_presente_anterior'].startswith(peak_month)
              and '12' <= r['marca_presente_anterior'][11:13] < '14']
    selected = max(midday, key=lambda r:int(r['cantidad_estaciones']))
    max_shared = int(selected['cantidad_estaciones'])
    event=datetime.fromisoformat(selected['marca_presente_anterior'])
    zoom=event.replace(minute=0)-timedelta(minutes=30)
    other=(zoom+timedelta(days=365)) if (zoom.month,zoom.day)==(2,29) else zoom.replace(year=zoom.year+1)

    fig=plt.figure(figsize=(12.6,8),layout='constrained')
    layout=fig.add_gridspec(2,2,height_ratios=(1.3,1))
    full=fig.add_subplot(layout[0,:])
    cmap=plt.get_cmap('magma_r').with_extremes(bad=GRAY)
    overview=full.imshow(fractions,aspect='auto',interpolation='nearest',cmap=cmap,
                         norm=PowerNorm(gamma=0.45,vmin=0,vmax=100),
                         extent=(mdates.date2num(day_start),mdates.date2num(last),10.5,-0.5))
    full.xaxis.set_major_locator(mdates.MonthLocator(interval=4))
    full.xaxis.set_major_formatter(mdates.DateFormatter('%m/%Y'))
    labeled_stations(full)
    full.set_title('A. Proporción diaria de marcas sin registro',loc='left')
    fig.colorbar(overview,ax=full,pad=0.02,label='Ausencias dentro del día (%)',
                 ticks=[0,5,25,50,75,100])

    colors = [GRAY,'#b44c26','#e5ba57','#157c72']
    cmap=ListedColormap(colors)
    norm=BoundaryNorm([-1.5,-0.5,0.5,1.5,2.5],len(colors))
    for column,(label,start) in enumerate(zip(('B','C'),(zoom,other))):
        ax=fig.add_subplot(layout[1,column])
        span=180
        grid=grid_index(start.toordinal()*1440 + start.hour*60 + start.minute)
        end=start+timedelta(minutes=span)
        ax.imshow(states[:,grid:grid+span//STEP],aspect='auto',interpolation='nearest',cmap=cmap,norm=norm,
                  extent=(mdates.date2num(start),mdates.date2num(end),10.5,-0.5))
        labeled_stations(ax)
        ax.xaxis.set_major_locator(mdates.MinuteLocator(byminute=(0,30)))
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
        ax.set_xlabel('Hora en el CSV')
        ax.set_title(f'{label}. {start:%d/%m/%Y} a cinco minutos',loc='left')
    fig.legend(handles=[Patch(color=col,label=label) for col,label in zip(colors,
               ('Fuera del intervalo','Sin registro','Registro sin PM₂,₅ numérico','Registro con PM₂,₅ numérico'))],
               loc='outside lower center',ncol=4,frameon=False,fontsize=10)
    save(fig,output,'02_cronologia_presencia')
    return f'Primera ventana de detalle: {zoom:%Y-%m-%d %H:%M}. Segunda: {other:%Y-%m-%d %H:%M}. El salto ilustrado entre marcas de 2020 comienza a las {event:%H:%M} y coincide en {max_shared} estaciones.'


def duration(root, output):
    rows=read_table(root,'distribucion_huecos')
    bounds = (1,2,3,4,5,12,72,288,2016)
    labels = ('5 min','10 min','15 min','20 min','25–55 min','1–<6 h','6–<24 h','1–<7 días','≥7 días')
    episodes = np.zeros((3,len(bounds)),dtype=int)
    slots = np.zeros_like(episodes)
    for row in rows:
        years_idx=YEARS.index(int(row['anio']))
        n=int(row['marcas_ausentes'])
        col=np.searchsorted(bounds,n,side='right')-1
        episodes[years_idx,col]+=int(row['episodios'])
        slots[years_idx,col]+=int(row['marcas_ausentes_totales'])
    fig,axes=plt.subplots(2,1,figsize=(10.5,6.4),sharex=True,layout='constrained')
    across=np.arange(len(labels))
    for ax,matrix,title,ylab in zip(axes,(episodes,slots),
            ('A. Frecuencia de huecos por duración','B. Marcas ausentes acumuladas por duración'),
            ('Huecos (conteo)','Marcas (conteo)')):
        ax.set_axisbelow(True)
        ax.grid(axis='y',alpha=.23)
        for i,(year,c) in enumerate(zip(YEARS,YEAR_COLORS)):
            ax.bar(across+(i-1)*0.25,matrix[i],width=0.22,color=c,label=str(year))
        ax.set_yscale('symlog',linthresh=1)
        ax.set_ylabel(ylab)
        ax.set_title(title,loc='left')
    axes[0].legend(frameon=False,ncol=3,loc='upper right')
    axes[-1].set_xticks(across,labels=labels,rotation=22,ha='right')
    axes[-1].set_xlabel('Duración del hueco en la retícula de cinco minutos')
    save(fig,output,'03_duracion_huecos')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('resultado',type=Path,help='Directorio producido por analizar_cobertura.py')
    args=parser.parse_args()
    root=args.resultado
    output=root/'figuras'
    output.mkdir(parents=True,exist_ok=True)
    with np.load(root/'reticula.npz') as data:
        assert int(data['inicio_minuto'])==START and int(data['paso_minutos'])==STEP
        states=data['estados']
    plt.rcParams.update({'font.size':10.5,'axes.spines.top':False,'axes.spines.right':False})
    heatmap(root,output)
    note=timeline(root,output,states)
    duration(root,output)
    (output/'ventanas_ilustradas.txt').write_text(note+'\n',encoding='utf-8')
    print(note)


if __name__=='__main__':
    main()
