"""Figuras de E04: series del episodio, frente frio del 16/09 e imagenes VIIRS."""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
import re, locale, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as md
from matplotlib.ticker import FuncFormatter
R=Path(__file__).resolve().parents[1]; plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#888','axes.grid':True,'grid.color':'#e6e6e3','grid.linewidth':.6,'legend.frameon':False})
COMA=FuncFormatter(lambda x,p:f'{x:g}'.replace('.',','))
v=pd.read_csv(R/'salidas/pm25_horario_estacion_E04.csv',parse_dates=['local']).pivot(index='local',columns='est',values='pm25'); nuc=v[list(range(2,11))].median(axis=1)
o=[]; m=pd.read_csv(Path.home()/'historia_fisica_E02_E15_20261231/datos/metar/SGAS.csv',on_bad_lines='skip')
for t,x in zip(m.valid,m.metar):
    if not '2019-09-11'<=t<'2019-09-21': continue
    w=re.search(r' (\d{3}|VRB)0?(\d{2})(?:G\d+)?KT',x); s=x.split('KT',1)[1] if 'KT' in x else ''; vis=10000 if 'CAVOK' in x or ' 9999' in s else float((re.search(r' (\d{4})(?= )',s) or [0,np.nan])[1])
    o.append((pd.Timestamp(t)-pd.Timedelta(hours=4),float(w[1]) if w and w[1]!='VRB' else np.nan,float(w[2])*.5144 if w else np.nan,vis/1000,' FU' in s))
m=pd.DataFrame(o,columns='local dir v vis fu'.split()); m.to_csv(R/'salidas/metar_SGAS_leido.csv',index=False)
a=pd.read_csv(R/'salidas/aod_modis_region.csv.gz',parse_dates=['local']); a=a[(a.qa==3)&(np.hypot((a.lat+25.29)*111.2,(a.lon+57.63)*111.2*np.cos(np.radians(25.29)))<50)]
A=a.groupby('local').aod.agg(['median','count']).query('count>=10'); A.round(3).to_csv(R/'salidas/aod_50km.csv')
T=pd.read_csv(R/'salidas/fiuna_5min_E04.csv',parse_dates=['local']); T=T[T.est.between(2,10)]; T=T.groupby(T.local.dt.floor('10min')).temp.median()
def serie(nom,a,b,loc,fmt,paso,temp):
    f,ax=plt.subplots(4,1,figsize=(7.2,8.2),sharex=True,height_ratios=[2.2,1.2,1,1],constrained_layout=True)
    for i,c in enumerate(range(2,11)): ax[0].plot(v.index,v[c],color='#b9b8b2',lw=.8,label='Estaciones 2 a 10' if i==0 else None)
    ax[0].plot(v.index,v[11],color='#eb6834',lw=1.4,label='Cerrito'); ax[0].plot(nuc.index,nuc,color='#2a78d6',lw=2,label='Mediana de las estaciones 2 a 10')
    q=v[a:b]; ax[0].set_ylim(0,np.ceil(q.max().max()/20)*20+20); ax[0].legend(ncol=3,loc='upper left',fontsize=8); ax[0].set_ylabel('PM$_{2{,}5}$ (µg m$^{-3}$)')
    ax[1].plot(m.local,m.v,color='#2a78d6',lw=1.3); q=m[(m.v>0)&m.dir.notna()&m.local.between(a,b)].iloc[::paso]; ax[1].quiver(q.local,np.full(len(q),14.),-np.sin(np.radians(q.dir)),-np.cos(np.radians(q.dir)),scale=40,width=.0022,color='#52514e'); ax[1].set_ylim(0,17); ax[1].set_ylabel('Viento a 10 m (m s$^{-1}$)')
    ax[2].plot(m.local,m.vis,color='#52514e',lw=1.2); k=m[m.fu]; ax[2].plot(k.local,k.vis,'o',color='#eb6834',ms=7,mec='white',ls='',label='Humo (METAR)'); ax[2].set_ylim(0,11); ax[2].legend(loc='lower left',fontsize=8); ax[2].set_ylabel('Visibilidad (km)')
    if temp: ax[3].plot(T.index,T,color='#2a78d6',lw=1.4); ax[3].set_ylabel('Temperatura (°C)'); ax[3].set_ylim(10,45)
    else: ax[3].plot(A.index,A['median'],'o',color='#2a78d6',ms=6,mec='white'); ax[3].set_ylim(0,1.6); ax[3].set_ylabel('AOD a 550 nm')
    for x,l in zip(ax,'abcd'): x.set_title(f'({l})',loc='left',fontsize=9); x.yaxis.set_major_formatter(COMA)
    ax[3].set_xlim(pd.Timestamp(a),pd.Timestamp(b)); ax[3].xaxis.set_major_locator(loc); ax[3].xaxis.set_major_formatter(md.DateFormatter(fmt)); ax[3].set_xlabel('Hora local (UTC−4)' if temp else 'Fecha (hora local, UTC−4)'); f.align_ylabels(ax)
    for e in('png','pdf'): f.savefig(R/f'salidas/{nom}.{e}',dpi=300)
    plt.close(f)
serie('fig_E04_series','2019-09-12 00:00','2019-09-20 00:00',md.DayLocator(),'%d/%m',6,False)
serie('fig_E04_frente','2019-09-15 12:00','2019-09-18 12:00',md.HourLocator(byhour=[0,12]),'%d/%m\n%H h',3,True)
f,ax=plt.subplots(2,3,figsize=(7.2,5.1),sharex=True,sharey=True,constrained_layout=True)
for x,d,l in zip(ax.flat,range(13,19),'abcdef'):
    x.imshow(plt.imread(R/f'datos/gibs/VIIRS_201909{d}.png'),extent=(-64,-50,-31,-17),interpolation='antialiased'); x.plot(-57.63,-25.29,'o',mfc='none',mec='#ff3b30',mew=1.4,ms=7); x.grid(False); x.set_title(f'({l}) {d}/09/2019',loc='left',fontsize=9)
    x.set_xticks([-62,-58,-54]); x.set_yticks([-30,-26,-22,-18]); x.xaxis.set_major_formatter(FuncFormatter(lambda z,p:f'{-z:.0f}° O')); x.yaxis.set_major_formatter(FuncFormatter(lambda z,p:f'{-z:.0f}° S'))
for e in('png','pdf'): f.savefig(R/f'salidas/fig_E04_viirs.{e}',dpi=300)
