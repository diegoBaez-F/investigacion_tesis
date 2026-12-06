#!/usr/bin/env python3
"""Figuras y contraste adicional con el mismo soporte para ambos tratamientos MADES."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter
import numpy as np
import pandas as pd

from contrastar import VARIABLES,SCHEMES,THRESHOLDS,DAYS,pair,description,corr,save

LABEL={'PM25':'PM₂,₅','PM10':'PM₁₀','D10':'PM₁₀ − PM₂,₅'}
COLS=('#176783','#b15e29','#872448')
META=dict(CreationDate=None,ModDate=None)
MONTHS=pd.date_range('2021-03-01','2021-12-01',freq='MS')
DISPLAY_DAYS=DAYS[DAYS.month>=3]


def setup(root):
    tables=root/'tablas'
    d=pd.read_csv(tables/'diario.tsv',sep='\t',parse_dates=['fecha'])
    unshifted=d[d.desplazamiento.eq(0)]
    def reshape(frame):
        out=frame.pivot(index='fecha',columns='variable',values=['media','n'])
        return out.rename(columns={'media':'valor'},level=0)
    fi={i:reshape(unshifted[unshifted.fuente==f'FIUNA_{i}']) for i in range(1,12)}
    md={s:reshape(unshifted[(unshifted.fuente=='MADES')&(unshifted.variante==s)]) for s in SCHEMES}
    rows=[]
    for i,f in fi.items():
        for c in THRESHOLDS:
            for v in VARIABLES:
                pairs={s:pair(f,md[s],v,c) for s in SCHEMES}
                same=pairs[SCHEMES[0]].index.intersection(pairs[SCHEMES[1]].index)
                assert len(same)==len(pairs['no_negativos'])
                for s,g in pairs.items():
                    for scope,z in [('propio',g),('comun',g.loc[same])]:
                        info=description(z)
                        if v=='D10': info.update(dias_cociente=0,mediana_cociente=np.nan)
                        pear,spear=corr(z)
                        rows.append(dict(estacion=i,variante=s,cobertura=c,variable=v,soporte=scope,
                                         pearson=pear,spearman=spear,**info))
    save(pd.DataFrame(rows),tables,'sensibilidad_soporte_comun')
    return fi,md


def formatting(ax,lo,hi):
    ax.set_yscale('symlog',linthresh=5)
    ax.set_ylim(lo,hi)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x,_:f'{x:g}'))
    ax.grid(axis='y',alpha=.23)
    ax.axhline(0,color='#666666',lw=.35,zorder=-1)


def addlines(ax,z,idx,monthly=False):
    for k,col,style in zip(('fiuna','mades','mades_no_negativos'),COLS,('-','-','--')):
        ax.plot(idx,z[k],color=col,linewidth=1.22 if monthly else .75,linestyle=style,
                marker='o' if monthly else None,markersize=2.5)


def series_data(fi,md,v):
    all_pairs={}
    for i,f in fi.items():
        groups={s:pair(f,md[s],v,.75) for s in SCHEMES}
        same=groups['numericos'].index.intersection(groups['no_negativos'].index)
        z=groups['numericos'].loc[same,['fiuna','mades']].assign(
            mades_no_negativos=groups['no_negativos'].loc[same,'mades'])
        all_pairs[i]=z
    return all_pairs


def limits(pairs):
    x=np.concatenate([g.to_numpy().ravel() for g in pairs.values()])
    lower=float(min(0,x.min()))
    return lower*1.15, float(x.max())*1.15


def panels(title):
    fig,axes=plt.subplots(4,3,figsize=(12.4,8.1),sharex=True,sharey=True,layout='constrained')
    for i,ax in enumerate(axes.flat,1):
        if i==12:
            ax.set_axis_off()
            continue
        ax.set_title(f'Estación {i}',loc='left',fontsize=9)
        if i>=9:
            ax.tick_params(labelbottom=True)
    fig.suptitle(title,x=.015,ha='left',fontsize=13)
    return fig,axes


def comparison_figures(fi,md,out):
    handles=[Line2D([],[],color=c,linestyle=s,label=l) for c,s,l in
             zip(COLS,['-','-','--'],['FIUNA','MADES · numéricos','MADES · no negativos'])]
    with PdfPages(out/'01_niveles_diarios_y_mensuales.pdf',metadata=META) as pdf:
        for v in VARIABLES:
            storage=series_data(fi,md,v)
            low,high=limits(storage)
            for monthly in (False,True):
                title='Medias mensuales de días comunes' if monthly else 'Medias diarias, fechas registradas'
                fig,axes=panels(f'{LABEL[v]} · {title} · cobertura ≥75 %')
                dates=MONTHS if monthly else DISPLAY_DAYS
                for i,ax in enumerate(axes.flat[:11],1):
                    g=storage[i]
                    if monthly: g=g.resample('MS').mean()
                    addlines(ax,g.reindex(dates),dates,monthly)
                    formatting(ax,low,high)
                    ax.set_xlim(pd.Timestamp('2021-03-01'),pd.Timestamp('2021-12-31'))
                    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=(3,5,7,9,11)))
                    ax.xaxis.set_major_formatter(mdates.DateFormatter('%m/%y'))
                axes.flat[-1].legend(handles=handles,loc='center left',fontsize=9,frameon=False)
                fig.supylabel('Valores en escala original (µg/m³ inferidos para MADES)')
                pdf.savefig(fig); plt.close(fig)
    with PdfPages(out/'02_cocientes_mensuales.pdf',metadata=META) as pdf:
        for v in VARIABLES[:2]:
            series=series_data(fi,md,v)
            fig,axes=panels(f'{LABEL[v]} · mediana mensual de los cocientes diarios FIUNA/MADES')
            rr={}
            for i,g in series.items():
                ratios=pd.DataFrame({c:g.fiuna/g[c].where(g[c]>0) for c in ('mades','mades_no_negativos')})
                common=ratios.dropna().resample('MS').median().reindex(MONTHS)
                rr[i]=common
            top=max(float(g.max().max()) for g in rr.values())
            for i,ax in enumerate(axes.flat[:11],1):
                for j,k in enumerate(('mades','mades_no_negativos'),1):
                    ax.plot(MONTHS,rr[i][k],color=COLS[j],linestyle='-' if j==1 else '--',marker='o',markersize=2)
                ax.set_ylim(0,1.10*max(top,1))
                ax.axhline(1,color='#666666',lw=.6)
                ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=(3,5,7,9,11)))
                ax.xaxis.set_major_formatter(mdates.DateFormatter('%m/%y'))
                ax.grid(axis='y',alpha=.23)
            axes.flat[-1].legend(handles=handles[1:],loc='center left',fontsize=9,frameon=False)
            fig.supylabel('Cociente sobre valores archivados · denominadores positivos')
            pdf.savefig(fig); plt.close(fig)


def transitions(fi,md,anchor,out):
    windows=pd.read_csv(anchor,sep='\t',parse_dates=['ancla'])
    windows=windows[windows.estacion.isin([3,6,11])]
    st={v:series_data(fi,md,v) for v in VARIABLES}
    with PdfPages(out/'03_transiciones.pdf',metadata=META) as pdf:
        for row in windows.itertuples():
            t=row.ancla.normalize()
            ix=pd.date_range(t-pd.Timedelta(days=14),t+pd.Timedelta(days=14))
            fig,axes=plt.subplots(3,1,figsize=(10.2,6.9),sharex=True,layout='constrained')
            for v,ax in zip(VARIABLES,axes):
                g=st[v][row.estacion].reindex(ix)
                addlines(ax,g,ix,True)
                formatting(ax,*limits(st[v]))
                ax.axvline(t,color='#555555',lw=.8,linestyle=':')
                ax.set_title(LABEL[v],loc='left')
                ax.set_ylabel('µg/m³*')
            axes[0].legend(handles=[Line2D([],[],color=c,linestyle=s,label=l) for c,s,l in
                zip(COLS,['-','-','--'],['FIUNA','MADES numéricos','MADES no negativos'])],
                loc='upper right',ncol=3,frameon=False,fontsize=8)
            axes[-1].xaxis.set_major_formatter(mdates.DateFormatter('%d/%m'))
            axes[-1].set_xlabel('Fecha registrada · *unidad inferida para MADES')
            fig.suptitle(f'Estación {row.estacion} · {row.episodio} · {t:%d/%m/%Y}',x=.02,ha='left')
            pdf.savefig(fig); plt.close(fig)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('resultado',type=Path)
    p.add_argument('ventanas',type=Path)
    a=p.parse_args()
    dest=a.resultado/'figuras'; dest.mkdir(exist_ok=True)
    plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False})
    fi,md=setup(a.resultado)
    comparison_figures(fi,md,dest)
    transitions(fi,md,a.ventanas,dest)
