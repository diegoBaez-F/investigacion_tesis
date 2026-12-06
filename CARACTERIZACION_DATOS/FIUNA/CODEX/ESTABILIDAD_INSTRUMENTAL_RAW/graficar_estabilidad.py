#!/usr/bin/env python3
"""Representa los diagnósticos, a partir de las tablas reproducibles."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.colors import PowerNorm
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import FuncFormatter
import numpy as np
import pandas as pd

STATIONS = [f'Estacion{i}' for i in range(1,12)]
MONTHS = pd.period_range('2019-04','2021-12',freq='M').astype(str)
X = np.arange(len(MONTHS))
TICKS = [i for i,m in enumerate(MONTHS) if m in ('2019-04','2021-12') or (m>='2020-01' and m.endswith(('-01','-07')))]
LABELS = [m[5:]+'/'+m[2:4] for m in MONTHS[TICKS]]
LOW = (list(MONTHS).index('2020-06')-.5, list(MONTHS).index('2020-09')+.5)
PM_LABELS = {'PM1':'PM₁','PM25':'PM₂,₅','PM10':'PM₁₀'}
COLOURS = ('#15566f','#976415','#66569a')
FIG_METADATA = dict(CreationDate=None,ModDate=None)


def read(root,name):
    return pd.read_csv(root/'tablas'/f'{name}.tsv',sep='\t')


def get(sub, station):
    return sub[sub.estacion==station].set_index('mes').reindex(MONTHS)


def axes_grid(title, label):
    fig, axes = plt.subplots(4,3,figsize=(12.4,8.6),sharex=True,sharey=True,layout='constrained')
    for i,ax in enumerate(axes.flat):
        if i==11:
            ax.set_axis_off()
            continue
        ax.set_title(f'Estación {i+1}',loc='left',fontsize=10)
        ax.axvspan(*LOW,color='#eae7e1',zorder=-3)
        ax.set_xlim(-.5,len(X)-.5)
        ax.grid(axis='y',alpha=.22)
        ax.set_xticks(TICKS,LABELS)
        if i>=9 or i==8:
            ax.tick_params(labelbottom=True)
    fig.suptitle(title,ha='left',x=.02)
    fig.supylabel(label,fontsize=10)
    return fig, axes


def level_axis(ax):
    ax.set_yscale('symlog',linthresh=5)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda y,_: f'{y:g}'))


def concentrations(root):
    data=read(root,'concentraciones_mensuales')
    with PdfPages(root/'figuras'/'01_niveles_y_dispersion.pdf',metadata=FIG_METADATA) as pdf:
        for var,label in PM_LABELS.items():
            series=data[data.variable==var]
            fig, axes=axes_grid(f'{label} crudo · distribución mensual por estación','Concentración (µg/m³)')
            for station,ax in zip(STATIONS,axes.flat):
                d=get(series,station)
                ax.fill_between(X,d.p25.to_numpy(),d.p75.to_numpy(),color='#91bfcd',alpha=.55)
                ax.plot(X,d.p50,color=COLOURS[0],linewidth=1.45)
                ax.plot(X,d.p95,color='#39565c',linewidth=.9,linestyle='--')
                level_axis(ax)
                ax.set_ylim(0,1.12*series.p95.max())
            axes.flat[11].legend(handles=[Line2D([],[],color=COLOURS[0],label='Mediana'),
                 Patch(facecolor='#91bfcd',alpha=.55,label='Intervalo P25–P75'),
                 Line2D([],[],color='#39565c',linestyle='--',label='Percentil 95'),
                 Patch(facecolor='#eae7e1',label='Jun–Sep 2020 · baja cobertura')],
                 loc='center left',fontsize=9,frameon=False)
            pdf.savefig(fig)
            plt.close(fig)


def ratios(root):
    frame=read(root,'cocientes_mensuales')
    order=('PM1_PM25','PM25_PM10','PM1_PM10')
    labels=('PM₁ / PM₂,₅','PM₂,₅ / PM₁₀','PM₁ / PM₁₀')
    fig, axes=axes_grid('Cocientes granulométricos · medianas mensuales','Cociente (adimensional)')
    upper=max(1.0,float(frame.p50.max())*1.03)
    for station,ax in zip(STATIONS,axes.flat):
        for var,col in zip(order,COLOURS):
            d=get(frame[frame.variable==var],station)
            ax.plot(X,d.p50,color=col,linewidth=1.25)
            if var=='PM25_PM10':
                ax.fill_between(X,d.p25.to_numpy(),d.p75.to_numpy(),color=col,alpha=.14)
        ax.set_ylim(0,upper)
    handles=[Line2D([],[],color=c,label=s) for c,s in zip(COLOURS,labels)]
    handles.append(Patch(facecolor=COLOURS[1],alpha=.16,label='P25–P75 de PM₂,₅ / PM₁₀'))
    handles.append(Patch(facecolor='#eae7e1',label='Jun–Sep 2020 · baja cobertura'))
    axes.flat[11].legend(handles=handles,loc='center left',fontsize=9,frameon=False)
    fig.savefig(root/'figuras'/'02_cocientes.pdf',metadata=FIG_METADATA)
    plt.close(fig)


def anomalies(root):
    raw=read(root,'concentraciones_mensuales')
    pm=raw[raw.variable=='PM25']
    order=read(root,'orden_mensual')
    constant=read(root,'frecuencia_constancia')
    const=constant[constant.variable=='PM25']
    panels=[(pm,'ceros_pct','A. PM₂,₅ igual a cero','Filas con PM₂,₅ numérico (%)'),
            (order,'tripletas_invertidas_pct','B. Alguna inversión en la tripleta de PM','Tripletas numéricas (%)'),
            (const,'pares_iguales_pct','C. PM₂,₅ idéntico en marcas consecutivas','Pares inequívocos (%)'),
            (pm,'sobre_p999_estacion_pct','D. PM₂,₅ por encima del P99,9 de su estación','Filas con PM₂,₅ numérico (%)')]
    fig, axes=plt.subplots(4,1,figsize=(12.6,10.8),sharex=True,layout='constrained')
    cmap=plt.get_cmap('YlOrRd').with_extremes(bad='#dedede')
    for ax,(series,metric,title,label) in zip(axes,panels):
        values=np.stack([get(series,st)[metric].to_numpy() for st in STATIONS])
        hi=float(np.nanmax(values))
        image=ax.imshow(values,aspect='auto',interpolation='nearest',cmap=cmap,
                        norm=PowerNorm(gamma=.55,vmin=0,vmax=hi if hi>0 else 1))
        ax.set_title(title,loc='left')
        ax.set_yticks(range(11),list(range(1,12)),fontsize=8)
        ax.set_ylabel('Estación')
        for year in ('2020-01','2021-01'):
            ax.axvline(list(MONTHS).index(year)-.5,color='#747474',linewidth=.7)
        if hi==0:
            ax.text(.99,.06,'0 inversiones',transform=ax.transAxes,ha='right',va='bottom',fontsize=9)
        fig.colorbar(image,ax=ax,pad=.01,label=label,ticks=None if hi>0 else [0],
                     format=FuncFormatter(lambda x,_: f'{x:.3g}'))
    axes[-1].set_xticks(TICKS,LABELS)
    axes[-1].set_xlabel('Mes/año · gris: sin estimación en ese mes')
    fig.savefig(root/'figuras'/'03_anomalias_mensuales.pdf',metadata=FIG_METADATA)
    plt.close(fig)


def humidity(root):
    frame=read(root,'estratos_hr')
    frame=frame[frame.variable=='PM25']
    fig, axes=axes_grid('PM₂,₅ crudo · medianas por estrato de humedad','Concentración (µg/m³)')
    for station,ax in zip(STATIONS,axes.flat):
        limits=(0,1.1*frame.loc[frame.estrato!='HR_no_disponible','p50'].max())
        for label,col in zip(('HR_hasta_80','HR_mayor_80'),COLOURS):
            d=get(frame[frame.estrato==label],station)
            ax.plot(X,d.p50,color=col,linewidth=1.3)
        level_axis(ax)
        ax.set_ylim(limits)
        if station=='Estacion11':
            ax.text(.5,.48,'Sin humedad cruda',ha='center',va='center',transform=ax.transAxes,fontsize=10)
    axes.flat[11].legend(handles=[Line2D([],[],color=COLOURS[0],label='HR ≤ 80 %'),
                                  Line2D([],[],color=COLOURS[1],label='HR > 80 %'),
                                  Patch(facecolor='#eae7e1',label='Jun–Sep 2020 · baja cobertura')],
                         loc='center left',frameon=False,fontsize=9)
    fig.savefig(root/'figuras'/'04_contexto_humedad.pdf',metadata=FIG_METADATA)
    plt.close(fig)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('resultado',type=Path)
    root=parser.parse_args().resultado
    (root/'figuras').mkdir(parents=True,exist_ok=True)
    plt.rcParams.update({'font.size':9.5,'axes.spines.top':False,'axes.spines.right':False})
    concentrations(root)
    ratios(root)
    anomalies(root)
    humidity(root)


if __name__=='__main__':
    main()
