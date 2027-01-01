"""Una figura por episodio: PM2,5 observado y indice de humo estimado (serie HYSPLIT x GFAS dividida por su maximo del episodio)."""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
import pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as md
from matplotlib.ticker import FuncFormatter
H=Path.home(); N=Path(__file__).resolve().parents[1]; d=pd.read_csv(H/'historia_humo_hysplit_E01_E04_20261231/salidas/humo_por_region.csv',parse_dates=['local'])
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#888','axes.grid':True,'axes.axisbelow':True,'grid.color':'#e6e6e3','grid.linewidth':.6,'legend.frameon':False})
COMA=FuncFormatter(lambda x,p:f'{x:g}'.replace('.',','))
o=[]
for e,g in d.groupby('episodio'):
    v=pd.read_csv(H/f'historia_fisica_{e}_20261231/salidas/pm25_horario_estacion_{e}.csv',parse_dates=['local']).pivot(index='local',columns='est',values='pm25').reindex(g.local); g=g.set_index('local')
    f,ax=plt.subplots(2,1,figsize=(7.2,5.4),sharex=True,constrained_layout=True)
    ax[0].plot(v.index,v[11],color='#a09f99',lw=1.2,label='Cerrito'); ax[0].plot(v.index,v[list(range(2,11))].median(axis=1),color='#191919',lw=1.9,label='Mediana de las estaciones 2 a 10')
    y=g.humo/g.humo.max(); o.append(pd.DataFrame({'episodio':e,'indice':y})); ax[1].fill_between(y.index,y,color='#257de0',alpha=.18,lw=0); ax[1].plot(y.index,y,color='#257de0',lw=1.6)
    ax[0].set_ylabel('PM$_{2{,}5}$ observado (µg m$^{-3}$)'); ax[1].set_ylabel('Índice de humo estimado (0–1)')
    for x,l in zip(ax,'ab'): x.set_title(f'({l})',loc='left',fontsize=9); x.yaxis.set_major_formatter(COMA)
    ax[0].set_ylim(0,ax[0].dataLim.ymax*1.18); ax[1].set_ylim(0,1.05); ax[0].legend(ncol=2,loc='upper left',fontsize=7.5,borderaxespad=.1)
    ax[1].set_xlim(g.index[0],g.index[-1]+pd.Timedelta(hours=1)); ax[1].xaxis.set_major_locator(md.DayLocator()); ax[1].xaxis.set_major_formatter(md.DateFormatter('%d/%m')); ax[1].set_xlabel('Fecha (hora local, UTC−4)'); f.align_ylabels(ax)
    for s in('png','pdf'): f.savefig(N/f'salidas/fig_{e}_indice_humo.{s}',dpi=300)
    plt.close(f)
pd.concat(o).to_csv(N/'salidas/indice_humo.csv',float_format='%.4f')
