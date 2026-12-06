#!/usr/bin/env python3
"""Figuras de las distribuciones y secuencias crudas diagnosticadas."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import FuncFormatter
import numpy as np
import pandas as pd

BLUE, ORANGE, RED, GRAY = '#176783','#bc5a23','#8b2348','#777777'
D_PALETTE = {'D25':BLUE,'D10':ORANGE}
D_NAMES = {'D25':'PM₂,₅ − PM₁','D10':'PM₁₀ − PM₂,₅'}
META = {'CreationDate':None,'ModDate':None}
PRIORITY=(2,3,4,6,11)


def load(root,name,dates):
    return pd.read_csv(root/'tablas'/f'{name}.tsv',sep='\t',parse_dates=dates)


def axis_level(ax, limit, tiny):
    ax.set_yscale('symlog',linthresh=tiny)
    ax.set_ylim(0,limit)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x,p:f'{x:g}'))


def axes_date(ax,start,stop,detail=False):
    ax.set_xlim(start,stop)
    ax.xaxis.set_major_locator(mdates.AutoDateLocator(minticks=4,maxticks=8) if detail else
                               mdates.MonthLocator(bymonth=(1,4,7,10)))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%d/%m %H:%M' if detail else '%m/%y'))
    ax.grid(axis='y',alpha=.23)


def color(metric):
    return D_PALETTE[metric]


def network(d, dest):
    first,last=pd.Timestamp('2019-04-01'),pd.Timestamp('2022-01-01')
    ticks=pd.to_datetime(['2019-04-01','2020-01-01','2020-07-01','2021-01-01','2021-07-01','2021-12-01'])
    limits=(pd.Timestamp('2020-06-01'),pd.Timestamp('2020-10-01'))
    handle_shade=Patch(facecolor='#eae6dd',label='Jun–sep 2020 · menor cobertura')
    with PdfPages(dest/'01_diferencias_diarias_red.pdf',metadata=META) as pdf:
        for metric in D_NAMES:
            fig,axs=plt.subplots(4,3,figsize=(12.5,8.4),sharex=True,sharey=True,layout='constrained')
            upper=1.1*d[f'{metric}_p95_milli'].max()/1000
            for (st,g),ax in zip(d.groupby('estacion'),axs.flat):
                ax.axvspan(*limits,color='#eae6dd',zorder=-2)
                ax.fill_between(g.fecha,g[f'{metric}_p25_milli']/1000,g[f'{metric}_p75_milli']/1000,
                                color=color(metric),alpha=.18,linewidth=0)
                ax.plot(g.fecha,g[f'{metric}_p50_milli']/1000,color=color(metric),linewidth=.9)
                ax.plot(g.fecha,g[f'{metric}_p95_milli']/1000,color='#777775',linewidth=.65,alpha=.75)
                ax.set_title(f'Estación {st}',loc='left')
                axis_level(ax,upper,.02)
                axes_date(ax,first,last)
                ax.set_xticks(ticks)
                if st>=9:
                    ax.tick_params(labelbottom=True)
            legend=axs.flat[-1]
            legend.set_axis_off()
            legend.legend(handles=[Line2D([],[],color=color(metric),label='Mediana diaria'),
                          Patch(facecolor=color(metric),alpha=.18,label='P25–P75'),
                          Line2D([],[],color='#777775',label='P95'),handle_shade],
                          loc='center left',frameon=False)
            fig.suptitle(f'{D_NAMES[metric]} · distribución diaria en la red',x=.02,ha='left')
            fig.supylabel('Diferencia (µg/m³)')
            pdf.savefig(fig)
            plt.close(fig)
    fig,axs=plt.subplots(4,3,figsize=(12.5,8.4),sharex=True,sharey=True,layout='constrained')
    for (st,g),ax in zip(d.groupby('estacion'),axs.flat):
        ax.axvspan(*limits,color='#eae6dd',zorder=-2)
        for metric,c in D_PALETTE.items():
            sns=g[f'{metric}_iguales_pct_entre_positivas'].where(g[f'{metric}_ambas_positivas']>=30)
            ax.plot(g.fecha,sns,color=c,linewidth=.8)
        ax.plot(g.fecha,g.triples_ceros_pct,color=RED,linewidth=.8)
        ax.set_title(f'Estación {st}',loc='left')
        ax.set_ylim(0,103)
        axes_date(ax,first,last)
        ax.set_xticks(ticks)
        if st>=9:
            ax.tick_params(labelbottom=True)
    legend=axs.flat[-1]
    legend.set_axis_off()
    legend.legend(handles=[Line2D([],[],color=BLUE,label='Diferencia fina cero, par positivo'),
                           Line2D([],[],color=ORANGE,label='Diferencia gruesa cero, par positivo'),
                           Line2D([],[],color=RED,label='Tripletas en cero'),handle_shade],
                  loc='center left',frameon=False)
    fig.suptitle('Igualdades positivas y ceros simultáneos · frecuencias diarias',x=.02,ha='left')
    fig.supylabel('Porcentaje de pares positivos o de tripletas')
    fig.savefig(dest/'02_frecuencias_diarias_red.pdf',metadata=META)
    plt.close(fig)


def focus_daily(d, events, others, dest):
    with PdfPages(dest/'03_cronologia_estaciones_prioritarias.pdf',metadata=META) as pdf:
        for st in PRIORITY:
            a=events[events.estacion==st]
            begin=a.ancla.min().normalize()-pd.Timedelta(days=48)
            end=min(pd.Timestamp('2021-12-31'),a.ancla.max().normalize()+pd.Timedelta(days=140))
            own=d[(d.estacion==st)&d.fecha.between(begin,end)]
            ext=others[others.fecha.between(begin,end)]
            fig,axs=plt.subplots(3,1,figsize=(10.6,7.7),sharex=True,layout='constrained')
            top,mid,bot=axs
            top.fill_between(ext.fecha,ext.minimo/1000,ext.maximo/1000,color=GRAY,alpha=.19,
                             label='Rango entre otras seis estaciones disponibles')
            top.plot(ext.fecha,ext.mediana/1000,color=GRAY,lw=.75,label='Mediana de otras estaciones')
            top.plot(own.fecha,own.PM25_p50_milli/1000,color='#343e42',lw=1.15,label='PM₂,₅ local')
            top.plot(own.fecha,own.PM10_p50_milli/1000,color='#7a5596',lw=1.0,label='PM₁₀ local')
            top.set_title('A. Niveles diarios · medianas',loc='left')
            top.legend(ncol=2,frameon=False,loc='upper left',fontsize=8)
            axis_level(top,1.26*max(own.PM10_p50_milli.max(),ext.maximo.max())/1000,.02)
            for metric,col in D_PALETTE.items():
                mid.fill_between(own.fecha,own[f'{metric}_p25_milli']/1000,own[f'{metric}_p75_milli']/1000,
                                 color=col,alpha=.11)
                mid.plot(own.fecha,own[f'{metric}_p50_milli']/1000,color=col,lw=1.15,label=D_NAMES[metric])
                bot.plot(own.fecha,own[f'{metric}_iguales_pct_entre_positivas'].where(
                    own[f'{metric}_ambas_positivas']>=30),color=col,lw=1.05,label=D_NAMES[metric]+' = 0, par positivo')
            bot.plot(own.fecha,own.triples_ceros_pct,color=RED,lw=1.05,label='Tripletas en cero')
            bot.set_ylim(0,103)
            axis_level(mid,1.12*max(own.D25_p75_milli.max(),own.D10_p75_milli.max())/1000,.02)
            mid.set_title('B. Diferencias diarias · mediana e intervalo P25–P75',loc='left')
            bot.set_title('C. Igualdades positivas y ceros simultáneos',loc='left')
            mid.legend(ncol=2,frameon=False,fontsize=8)
            bot.legend(ncol=2,frameon=False,fontsize=8)
            for ax in axs:
                for j,event in enumerate(a.itertuples(index=False)):
                    ax.axvline(event.ancla,color='#575452',lw=.85,linestyle=':',zorder=0)
                axes_date(ax,begin,end)
            for j,event in enumerate(a.itertuples(index=False)):
                top.text(event.ancla,.05+.12*(j%2),event.ancla.strftime('%d/%m'),
                         transform=top.get_xaxis_transform(),fontsize=8,ha='center',va='bottom',
                         bbox=dict(facecolor='white',edgecolor='none',alpha=.8,pad=.8))
            for ax,label in zip(axs,('µg/m³','µg/m³','%')):
                ax.set_ylabel(label)
            fig.suptitle(f'Estación {st} · cronología diaria',x=.02,ha='left')
            pdf.savefig(fig)
            plt.close(fig)


def focus_hours(h,five,events,dest):
    with PdfPages(dest/'04_detalles_horarios_y_cinco_minutos.pdf',metadata=META) as pdf:
        for event in events[events.foco==1].itertuples(index=False):
            g=h[h.episodio==event.episodio]
            f=five[five.episodio==event.episodio]
            fig, (level,equal,raw) = plt.subplots(3,1,figsize=(10.6,7.7),layout='constrained')
            a,b=g.hora.min(),g.hora.max()
            for v,col,label in [('PM25','#343e42','PM₂,₅'),('PM10','#7a5596','PM₁₀')]:
                level.plot(g.hora,g[f'{v}_p50_milli']/1000,color=col,label=label,lw=1.25)
            level.set_title('A. Niveles · medianas horarias',loc='left')
            for pair,col in D_PALETTE.items():
                equal.plot(g.hora,g[f'{pair}_iguales_pct_entre_positivas'],color=col,lw=1.15,
                           label=D_NAMES[pair]+' = 0, par positivo')
                raw.scatter(f.marca,f[pair]/1000,color=col,s=13,alpha=.67,linewidths=0,label=D_NAMES[pair])
            equal.plot(g.hora,g.triples_ceros_pct,color=RED,lw=.9,label='Tripletas en cero')
            equal.set_ylim(0,103)
            equal.set_title('B. Igualdades y ceros · frecuencias horarias',loc='left')
            raw.set_title('C. Diferencias · registros individuales cada cinco minutos',loc='left')
            x=f.loc[f.triple_cero,'marca']
            if len(x):
                raw.scatter(x,np.zeros(len(x)),facecolor='none',edgecolor=RED,s=28,lw=.85,label='Tripleta en cero')
            axis_level(level,1.15*g.PM10_p50_milli.max()/1000,.02)
            axis_level(raw,1.22*max(f.D25.max(),f.D10.max())/1000,.01)
            for ax,ylabel,lim in ((level,'µg/m³',(a,b)),(equal,'%',(a,b)),
                                   (raw,'µg/m³',(f.marca.min(),f.marca.max()))):
                ax.axvline(event.ancla,color='#575452',linestyle=':',lw=1)
                axes_date(ax,*lim,detail=True)
                ax.set_ylabel(ylabel)
                ax.legend(ncol=3,frameon=False,fontsize=8,loc='upper right')
            fig.suptitle(f'Estación {event.estacion} · entorno del {event.ancla:%d/%m/%Y %H:%M}',
                         x=.02,ha='left')
            pdf.savefig(fig)
            plt.close(fig)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('resultado',type=Path)
    root=parser.parse_args().resultado
    dest=root/'figuras'
    dest.mkdir(parents=True,exist_ok=True)
    plt.rcParams.update({'font.size':9.5,'axes.spines.top':False,'axes.spines.right':False})
    d=load(root,'diario',['fecha'])
    others=load(root,'comparadores_diarios',['fecha'])
    h=load(root,'detalle_horario',['hora'])
    f=load(root,'detalle_cinco_minutos',['marca'])
    schedule=pd.read_csv(Path(__file__).with_name('ventanas.tsv'),sep='\t',parse_dates=['ancla'])
    network(d,dest)
    focus_daily(d,schedule,others,dest)
    focus_hours(h,f,schedule,dest)
