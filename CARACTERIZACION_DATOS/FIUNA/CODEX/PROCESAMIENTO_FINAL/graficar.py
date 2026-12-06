"""Figuras descriptivas de la auditoría. Requiere los extractos de auditar.py."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.backends.backend_pdf import PdfPages

MASS = 'µg/m³'
COLORS = ['#2f6092','#bd631a','#008572']


def save(pdf, fig):
    pdf.savefig(fig)
    plt.close(fig)


def series(ax, df, col, symlog=False):
    for suffix, text, color in zip(('_INTERPOLATED','_CORRECTED',''),
                                  ('Interpolado','Corregido','Intermedio observado'),
                                  COLORS):
        ax.plot(df.local,df[col+suffix],color=color,lw=1.3 if suffix else 0,
                marker=None if suffix else '.',markersize=3,label=text)
    ax.set_ylabel(f'{col.replace("MP","PM")} [{MASS}]')
    if symlog:
        ax.set_yscale('symlog',linthresh=.01)
    ax.grid(alpha=.2)
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%d/%m %H:%M'))


def grain(ax, df, log=False):
    for suffix, color, label in zip(('_INTERPOLATED','_CORRECTED',''), COLORS,
                                    ('Interpolado','Corregido','Intermedio observado')):
        diff = df['MP10'+suffix]-df['MP2.5'+suffix]
        ax.plot(df.local,diff,color=color,lw=1.3 if suffix else 0,
                marker=None if suffix else '.',markersize=3,label=label)
    ax.set_ylabel(f'PM₁₀−PM₂,₅ [{MASS}]')
    if log:
        ax.set_yscale('symlog',linthresh=.001)
    ax.grid(alpha=.2)
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%d/%m %H:%M'))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('tablas',type=Path)
    p.add_argument('salida',type=Path)
    args=p.parse_args()
    t=pd.read_csv(args.tablas/'ejemplos_series.tsv',sep='\t',parse_dates=['local'])
    args.salida.mkdir(parents=True,exist_ok=True)
    with PdfPages(args.salida/'transformaciones_fiuna.pdf') as pdf:
        fig,ax=plt.subplots(figsize=(9,4.4),layout='constrained')
        rh=np.linspace(80.00001,100,400)
        ax.plot([45,80],[1,1],color='#252525',label='Sin ajuste (HR ≤ 80 %)')
        ax.plot(rh,1/(1+.014*(rh-40)),color='#2f6092',label='Artículo, §7.4')
        ax.plot(rh,np.exp(-.25*(rh-40)),color='#b64722',label='Notebook y CSV publicado')
        ax.scatter([80],[1],color='black',s=24)
        ax.set(xscale='linear',yscale='log',xlabel='Humedad relativa [%]',
               ylabel='PM ajustado / PM interpolado',title='Factor de la corrección higroscópica')
        ax.set_xticks([45,60,70,80,90,100])
        ax.legend(loc='lower left')
        ax.grid(alpha=.25)
        save(pdf,fig)

        fig,axs=plt.subplots(3,1,figsize=(11,7.2),layout='constrained')
        d=t[t.caso=='periodico']
        series(axs[0],d,'MP2.5')
        axs[0].set_title('Estacion3 · 14/07/2020 · huecos periódicos')
        axs[0].legend(loc='upper right',fontsize=8,ncol=3)
        d=t[t.caso=='hueco_largo']
        for ax,a,b,side in zip(axs[1:],['2020-10-22 13:00','2020-11-22 01:00'],
                                     ['2020-10-23 04:00','2020-11-22 14:00'],['borde inicial','borde final']):
            series(ax,d[d.local.between(a,b)],'MP2.5')
            ax.set_xlim(pd.Timestamp(a),pd.Timestamp(b))
            ax.set_title(f'Estacion10 · {side} del hueco de 2020')
        axs[-1].set_xlabel('Fecha en reloj local según conversión del depósito')
        save(pdf,fig)

        fig,axs=plt.subplots(2,1,figsize=(11,6.3),sharex=True,layout='constrained')
        d=t[t.caso=='ceros']
        series(axs[0],d,'MP2.5',True)
        grain(axs[1],d,True)
        axs[0].legend(ncol=3,fontsize=8)
        axs[0].set_title('Estacion3 · 29/11/2021 · racha de ceros conservada')
        axs[1].set_xlabel('Fecha en reloj local según conversión del depósito')
        save(pdf,fig)

        anchors=pd.read_csv(args.tablas/'transiciones.tsv',sep='\t').drop_duplicates('episodio').set_index('episodio')
        for cases in (['E2-JUN20','E4-ABR','E3-SEP'],['E6-MAR','E11-AGO','E11-OCT','E11-DIC']):
            fig,axs=plt.subplots(len(cases),1,figsize=(11,2.4*len(cases)),layout='constrained')
            for case,ax in zip(cases,axs):
                d=t[t.caso==case]
                grain(ax,d,True)
                ax.axvline(pd.Timestamp(anchors.at[case,'ancla']),color='gray',ls=':',lw=1)
                ax.set_title(f'{anchors.at[case,"estacion"]} · {case} · ±12 h')
                if ax==axs[0]:
                    ax.legend(ncol=3,fontsize=8)
            axs[-1].set_xlabel('Fecha en reloj local según conversión del depósito')
            save(pdf,fig)


if __name__=='__main__':
    main()
