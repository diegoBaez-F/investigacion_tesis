import sys; sys.dont_write_bytecode=True
from pathlib import Path
import pandas as pd, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.dates as md
N=Path(__file__).resolve().parents[1]
a=pd.read_csv(N/'tablas/pm25_horaria_estacion.tsv',sep='\t',parse_dates=['local']); a=a[(a.episodio=='E12')&(a.local>='2020-08-29')]
nom={0:'Núcleo (mediana 2–10)',1:'1 Campus UNA',2:'2 Zona Multiplaza*',3:'3 Acceso Sur',4:'4 Perón*',5:'5 Villa Morra*',6:'6 Barrio Jara*',7:'7 San Roque*',8:'8 Centro de Asunción',9:'9 Ñu Guasu',10:'10 Botánico',11:'11 Cerrito'}
O,S='#2a78d6','#eb6834'; tx='#3a3a38'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'text.color':tx,'axes.labelcolor':tx,'xtick.color':tx,'ytick.color':tx})
f,ax=plt.subplots(3,4,figsize=(14,8.6),sharex=True,sharey=True)
for s,x in zip(nom,ax.flat):
    q=a[a.station_id==s].sort_values('local'); x.axvline(pd.Timestamp('2020-08-29 23:00'),color='#8a8a86',lw=1,ls='--')
    x.plot(q.local,q.obs,color=O,lw=2,label='Observado (LME–FIUNA)'); x.plot(q.local,q.sim,color=S,lw=2,label='Simulado (CHIMERE)')
    x.set_yscale('log'); x.set_ylim(.8,1000); x.set_yticks([1,10,100,1000],['1','10','100','1000']); x.set_title(nom[s],loc='left',fontsize=10)
    x.grid(axis='y',color='#e6e5e0',lw=.7); x.spines[['top','right']].set_visible(False); x.xaxis.set_major_locator(md.HourLocator(byhour=[0,12])); x.xaxis.set_major_formatter(md.DateFormatter('%d/%m\n%H:%M'))
for x in ax[:,0]: x.set_ylabel('PM2,5 (µg/m³)')
f.suptitle('E12 · PM2,5 horario por estación, 29 y 30/08/2020 (hora local, UTC−4)',x=.01,ha='left',fontsize=13)
f.legend(*ax[0,0].get_legend_handles_labels(),loc='upper right',ncol=2,frameon=False)
f.text(.01,.008,'Escala logarítmica. Línea discontinua: inicio simulado del viento del sur en el centro de Asunción (29/08 23:00). * Comparten la misma celda del modelo.',fontsize=8.5)
f.tight_layout(rect=(0,.03,1,.97)); f.savefig(N/'figuras/E12_frente_29_30_08_por_estacion.png',dpi=200)
