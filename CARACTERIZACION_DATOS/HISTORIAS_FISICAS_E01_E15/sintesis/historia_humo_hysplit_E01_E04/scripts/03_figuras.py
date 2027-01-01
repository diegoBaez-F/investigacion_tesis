"""Una figura por episodio: PM2,5 observado y humo estimado por region de origen."""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
import pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as md
from matplotlib.ticker import FuncFormatter
H=Path.home(); N=Path(__file__).resolve().parents[1]; d=pd.read_csv(N/'salidas/humo_por_region.csv',parse_dates=['local'])
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#888','axes.grid':True,'axes.axisbelow':True,'grid.color':'#e6e6e3','grid.linewidth':.6,'legend.frameon':False})
REG=dict(zip(['Bolivia','Brasil','Paraguay Occidental','Paraguay Oriental','Argentina'],['#257de0','#f47230','#00b894','#f2a600','#ee7fac'])); COMA=FuncFormatter(lambda x,p:f'{x:g}'.replace('.',','))
for e,g in d.groupby('episodio'):
    v=pd.read_csv(H/f'historia_fisica_{e}_20261231/salidas/pm25_horario_estacion_{e}.csv',parse_dates=['local']).pivot(index='local',columns='est',values='pm25').reindex(g.local); g=g.set_index('local')
    f,ax=plt.subplots(2,1,figsize=(7.2,5.4),sharex=True,constrained_layout=True)
    ax[0].plot(v.index,v[11],color='#a09f99',lw=1.2,label='Cerrito'); ax[0].plot(v.index,v[list(range(2,11))].median(axis=1),color='#191919',lw=1.9,label='Mediana de las estaciones 2 a 10')
    ax[1].stackplot(g.index,[g[r] for r in REG],colors=list(REG.values()),labels=list(REG),edgecolor='white',linewidth=.4)
    ax[0].set_ylabel('PM$_{2{,}5}$ observado (µg m$^{-3}$)'); ax[1].set_ylabel('PM$_{2{,}5}$ de humo estimado (µg m$^{-3}$)')
    for x,l,n in zip(ax,'ab',(2,5)): x.set_ylim(0,x.dataLim.ymax*1.18); x.set_title(f'({l})',loc='left',fontsize=9); x.yaxis.set_major_formatter(COMA); x.legend(ncol=n,loc='upper left',fontsize=7.5,columnspacing=1.2,handlelength=1.4,borderaxespad=.1)
    ax[1].set_xlim(g.index[0],g.index[-1]+pd.Timedelta(hours=1)); ax[1].xaxis.set_major_locator(md.DayLocator()); ax[1].xaxis.set_major_formatter(md.DateFormatter('%d/%m')); ax[1].set_xlabel('Fecha (hora local, UTC−4)'); f.align_ylabels(ax)
    for s in('png','pdf'): f.savefig(N/f'salidas/fig_{e}_humo.{s}',dpi=300)
    plt.close(f)
