"""Cronologia observada de E02: episodio, noches del 22 al 24/08 y tormenta del 26/08."""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
import re, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as md
R=Path(__file__).resolve().parents[1]; plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#888','axes.grid':True,'grid.color':'#e6e6e3','grid.linewidth':.6})
v=pd.read_csv(R/'salidas/pm25_horario_estacion_E02.csv',parse_dates=['local']).pivot(index='local',columns='est',values='pm25'); nuc=v[list(range(2,11))].median(axis=1)
m=pd.read_csv(Path.home()/'historia_fisica_E02_E15_20261231/datos/metar/SGAS.csv',header=0,on_bad_lines='skip'); o=[]
for t,x in zip(m.valid,m.metar):
    w=re.search(r' (\d{3}|VRB)0?(\d{2})(?:G\d+)?KT',x); s=x.split('KT',1)[1] if 'KT' in x else ''; vis=10000 if 'CAVOK' in x or ' 9999' in s else float((re.search(r' (\d{4})(?= )',s) or [0,np.nan])[1])
    o.append((pd.Timestamp(t)-pd.Timedelta(hours=4),float(w[1]) if w and w[1]!='VRB' else np.nan,float(w[2])*.5144 if w else np.nan,vis/1000,' FU' in s,bool(re.search(r' -?(TS)?RA|DZ| TS ',s))))
m=pd.DataFrame(o,columns='local dir v vis fu ll'.split()); m=m[(m.local>='2019-08-18')&(m.local<'2019-08-30')]; m.to_csv(R/'salidas/metar_SGAS_leido.csv',index=False)
m.loc[m.v>20,['v','dir']]=np.nan  # 22/08 03 h: errata del parte (130048KT)
r=pd.read_csv(R/'salidas/lluvia_cmorph_asuncion.csv',parse_dates=['local'])
a_=pd.read_csv(R/'salidas/aod_modis_region.csv.gz',parse_dates=['local']); a_=a_[(a_.qa==3)&(np.hypot((a_.lat+25.29)*111.2,(a_.lon+57.63)*111.2*np.cos(np.radians(25.29)))<50)]; A=a_.groupby('local').aod.agg(['median','count']).query('count>=10').rename(columns={'median':'aod'}); A.round(3).to_csv(R/'salidas/aod_50km.csv')
for nom,a,b,fmt in(('episodio','2019-08-18 00','2019-08-29 00','%d/%m'),('noches_22a24ago','2019-08-22 06','2019-08-24 08','%d/%m\n%H h'),('tormenta_26ago','2019-08-25 12','2019-08-27 12','%d/%m\n%H h')):
    f,ax=plt.subplots(5,1,figsize=(9,10.5),sharex=True,height_ratios=[2.4,1.1,1.1,1,1],constrained_layout=True)
    for i,c in enumerate(range(2,11)): ax[0].plot(v.index,v[c],color='#b9b8b2',lw=.8,label='Estaciones 2 a 10' if i==0 else None)
    ax[0].plot(v.index,v[11],color='#eb6834',lw=1.6,label='Cerrito'); ax[0].plot(nuc.index,nuc,color='#2a78d6',lw=2.2,label='Núcleo (mediana)'); ax[0].legend(frameon=False,ncol=3,loc='upper left'); ax[0].set_title('PM2,5 observado (µg/m³)',loc='left')
    ax[0].set_ylim(0,350)
    ax[1].plot(m.local,m.v,color='#2a78d6',lw=1.3); ax[1].axhline(1.5,color='#888',lw=.8,ls='--'); ax[1].set_title('Viento a 10 m en el aeropuerto (m/s); flechas: hacia dónde va; discontinua: calma',loc='left')
    q=m[(m.v>0)&m.dir.notna()].iloc[::(6 if nom=='episodio' else 2)]; ax[1].quiver(q.local,np.full(len(q),14.5),-np.sin(np.radians(q.dir)),-np.cos(np.radians(q.dir)),scale=45 ,width=.002,color='#52514e'); ax[1].set_ylim(0,17)
    ax[2].plot(m.local,m.vis,color='#52514e',lw=1.2); k=m[m.fu]; ax[2].plot(k.local,k.vis,'o',color='#eb6834',ms=8,mec='white',label='Humo informado (FU)'); ax[2].legend(frameon=False,loc='lower left'); ax[2].set_ylim(0,11); ax[2].set_title('Visibilidad en el aeropuerto (km; 10 = 10 o más)',loc='left')
    ax[3].bar(r.local+pd.Timedelta(minutes=30),r.celda,width=1/26,color='#2a78d6'); ax[3].set_title('Lluvia por satélite, celda de Asunción (mm/h)',loc='left')
    ax[4].plot(A.index,A.aod,'o',color='#2a78d6',ms=8,mec='white'); ax[4].set_ylim(0,1); ax[4].set_title('Aerosol en toda la columna: AOD MODIS, mediana a menos de 50 km (sin dato = nubes)',loc='left')
    ax[3].set_xlim(pd.Timestamp(a+':00'),pd.Timestamp(b+':00')); ax[4].xaxis.set_major_formatter(md.DateFormatter(fmt)); ax[4].xaxis.set_major_locator(md.DayLocator() if nom=='episodio' else md.HourLocator(byhour=range(0,24,4))); f.suptitle('E02 · cronología observada en Asunción (hora local, UTC−4)',x=.01,ha='left',fontsize=11); f.savefig(R/f'salidas/cronologia_{nom}.png',dpi=200); plt.close(f)
