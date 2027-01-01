"""Cronologia observada de E03 y PM2,5 simulado: episodio y entrada del viento sur del 09/09."""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
import re, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as md
R=Path(__file__).resolve().parents[1]; plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#888','axes.grid':True,'grid.color':'#e6e6e3','grid.linewidth':.6})
v=pd.read_csv(R/'salidas/pm25_horario_estacion_E03.csv',parse_dates=['local']).pivot(index='local',columns='est',values='pm25'); nuc=v[list(range(2,11))].median(axis=1)
m=pd.read_csv(Path.home()/'historia_fisica_E02_E15_20261231/datos/metar/SGAS.csv',header=0,on_bad_lines='skip'); o=[]
for t,x in zip(m.valid,m.metar):
    w=re.search(r' (\d{3}|VRB)0?(\d{2})(?:G\d+)?KT',x); s=x.split('KT',1)[1] if 'KT' in x else ''; vis=10000 if 'CAVOK' in x or ' 9999' in s else float((re.search(r' (\d{4})(?= )',s) or [0,np.nan])[1])
    o.append((pd.Timestamp(t)-pd.Timedelta(hours=4),float(w[1]) if w and w[1]!='VRB' else np.nan,float(w[2])*.5144 if w else np.nan,vis/1000,' FU' in s,bool(re.search(r' -?(TS)?RA|DZ| TS ',s))))
m=pd.DataFrame(o,columns='local dir v vis fu ll'.split()); m=m[(m.local>='2019-09-04')&(m.local<'2019-09-14')]; m.to_csv(R/'salidas/metar_SGAS_leido.csv',index=False)
m.loc[m.v>20,['v','dir']]=np.nan  # 22/08 03 h: errata del parte (130048KT)
r=pd.read_csv(R/'salidas/lluvia_cmorph_asuncion.csv',parse_dates=['local'])
a_=pd.read_csv(R/'salidas/aod_modis_region.csv.gz',parse_dates=['local']); a_=a_[(a_.qa==3)&(np.hypot((a_.lat+25.29)*111.2,(a_.lon+57.63)*111.2*np.cos(np.radians(25.29)))<50)]; A=a_.groupby('local').aod.agg(['median','count']).query('count>=10').rename(columns={'median':'aod'}); A.round(3).to_csv(R/'salidas/aod_50km.csv')
H=pd.read_csv(R/'salidas/cronologia_horaria.csv',parse_dates=['local']).set_index('local')
e4=pd.read_csv(Path.home()/'entrega_meteo_E01_E15/E04/serie_horaria_asuncion.csv'); e4['local']=(pd.to_datetime(e4.hora_utc,utc=True)-pd.Timedelta(hours=4)).dt.tz_localize(None); e4=e4.set_index('local')[['pm25_chimere_centro_ug_m3']].rename(columns={'pm25_chimere_centro_ug_m3':'PM_s'}); H=pd.concat([H[['PM_s']].dropna(),e4[(e4.index>H.PM_s.dropna().index.max())&(e4.index<'2019-09-13')]])
T5=pd.read_csv(R/'salidas/fiuna_5min_E03.csv',parse_dates=['local']); T5=T5[T5.est.between(2,10)]; T5=T5.groupby(T5.local.dt.floor('10min')).temp.median()
Z=pd.read_csv(Path.home()/'estructura_3d_E01_E15_20261228/salidas/E03/serie_columna_asuncion.tsv',sep='\t'); Z['l']=pd.to_datetime(Z.hora_local)
for nom,a,b,fmt in(('episodio','2019-09-05 12','2019-09-13 00','%d/%m'),('viento_sur_09sep','2019-09-09 06','2019-09-10 18','%d/%m\n%H h')):
    f,ax=plt.subplots(5,1,figsize=(9,10.5),sharex=True,height_ratios=[2.4,1.1,1.1,1,1],constrained_layout=True)
    for i,c in enumerate(range(2,11)): ax[0].plot(v.index,v[c],color='#b9b8b2',lw=.8,label='Estaciones 2 a 10' if i==0 else None)
    ax[0].plot(v.index,v[11],color='#eb6834',lw=1.6,label='Cerrito'); ax[0].plot(nuc.index,nuc,color='#2a78d6',lw=2.2,label='Núcleo (mediana)'); ax[0].legend(frameon=False,ncol=3,loc='upper left'); ax[0].set_title('PM2,5 observado y simulado (µg/m³)',loc='left')
    ax[0].plot(H.index,H.PM_s,color='#52514e',lw=1.6,ls='--',label='Simulado (centro)'); ax[0].legend(frameon=False,ncol=4,loc='upper left'); ax[0].set_ylim(0,75)
    ax[1].plot(m.local,m.v,color='#2a78d6',lw=1.3); ax[1].axhline(1.5,color='#888',lw=.8,ls='--'); ax[1].set_title('Viento a 10 m en el aeropuerto (m/s); flechas: hacia dónde va; discontinua: calma',loc='left')
    q=m[(m.v>0)&m.dir.notna()].iloc[::(6 if nom=='episodio' else 2)]; ax[1].quiver(q.local,np.full(len(q),14.5),-np.sin(np.radians(q.dir)),-np.cos(np.radians(q.dir)),scale=45 ,width=.002,color='#52514e'); ax[1].set_ylim(0,17)
    ax[2].plot(m.local,m.vis,color='#52514e',lw=1.2); k=m[m.fu]; ax[2].plot(k.local,k.vis,'o',color='#eb6834',ms=8,mec='white',label='Humo informado (FU)'); ax[2].legend(frameon=False,loc='lower left'); ax[2].set_ylim(0,11); ax[2].set_title('Visibilidad en el aeropuerto (km; 10 = 10 o más)',loc='left')
    if nom=='episodio': ax[3].bar(r.local+pd.Timedelta(minutes=30),r.celda,width=1/26,color='#2a78d6'); ax[3].set_title('Lluvia por satélite, celda de Asunción (mm/h)',loc='left')
    else: ax[3].plot(T5.index,T5,color='#2a78d6',lw=1.6,label='Sensores (mediana 2 a 10)'); ax[3].plot(Z.l,Z.t2_C,color='#52514e',lw=1.6,ls='--',label='Simulada a 2 m'); ax[3].legend(frameon=False); ax[3].set_title('Temperatura (°C)',loc='left')
    ax[4].plot(A.index,A.aod,'o',color='#2a78d6',ms=8,mec='white'); ax[4].set_ylim(0,2); ax[4].set_title('Aerosol en toda la columna: AOD MODIS, mediana a menos de 50 km (sin dato = nubes)',loc='left')
    ax[3].set_xlim(pd.Timestamp(a+':00'),pd.Timestamp(b+':00')); ax[4].xaxis.set_major_formatter(md.DateFormatter(fmt)); ax[4].xaxis.set_major_locator(md.DayLocator() if nom=='episodio' else md.HourLocator(byhour=range(0,24,4))); f.suptitle('E03 · cronología en Asunción: observado y simulado (hora local, UTC−4)',x=.01,ha='left',fontsize=11); f.savefig(R/f'salidas/cronologia_{nom}.png',dpi=200); plt.close(f)
