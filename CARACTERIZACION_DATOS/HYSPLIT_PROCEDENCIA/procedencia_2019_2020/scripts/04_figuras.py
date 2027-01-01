"""Figuras: cocientes de PM2,5 y diferencia de AOD con y sin paso por fuegos; ejemplo de procedencia por mes; indice y humo observado."""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
import numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
N=Path(__file__).resolve().parents[1]; plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#888','axes.grid':True,'axes.axisbelow':True,'grid.color':'#e6e6e3','grid.linewidth':.6,'legend.frameon':False})
COMA=FuncFormatter(lambda x,p:f'{x:.2f}'.rstrip('0').rstrip('.').replace(".",",").replace("-","−")); TN={'T1':'Abril 2019 –\nabril 2020','T2':'Mayo –\ndiciembre 2020'}
def guarda(f,n):
    for e in('png','pdf'): f.savefig(N/f'salidas/{n}.{e}',dpi=300)
    plt.close(f)
def puntos(ax,F,ref,lab):
    for k,(c,l,o) in enumerate(F):
        for i,t in enumerate(['T1','T2']):
            v,a,b=lab(t,c); ax.errorbar(i+o,v,[[v-a],[b-v]],fmt='os'[k],color=['#257de0','#8a8983'][k],ms=6,lw=1.6,capsize=3,label=l if i==0 else None)
    ax.axhline(ref,color='#52514e',lw=.9); ax.set_xticks([0,1],[TN['T1'],TN['T2']]); ax.set_xlim(-.5,1.5); ax.grid(axis='x',visible=False); ax.yaxis.set_major_formatter(COMA)
A=pd.read_csv(N/'salidas/A_paso_por_fuegos.csv'); A=A[A.caso=='principal'].set_index(['variable','tramo']); B=pd.read_csv(N/'salidas/B_indice_humo.csv')
f,ax=plt.subplots(1,2,figsize=(7.2,3.4),constrained_layout=True)
F=[('r','Fuegos de la fecha',-.09),('c','Fuegos del otro año',.09)]; K={'r':['real','r_lo','r_hi'],'c':['control','c_lo','c_hi']}
for x,v,ref,y in ((ax[0],'PM2,5 (cociente)',1,'Cociente de PM$_{2{,}5}$, con / sin paso'),(ax[1],'AOD (diferencia)',0,'Diferencia de AOD, con − sin paso')):
    puntos(x,F,ref,lambda t,c,v=v:A.loc[(v,t),K[c]].values.astype(float)); x.set_ylabel(y)
h,l=ax[0].get_legend_handles_labels(); f.legend(h,l,loc='outside upper center',ncol=2); guarda(f,'fig_paso_por_fuegos')
f,ax=plt.subplots(1,3,figsize=(7.2,3.2),constrained_layout=True); B=B[B.variable=='humo']
F=[('general','General',-.09),('dentro','Rangos por mes (AOD) o mismo mes, franja horaria y viento (AUC)',.09)]
for x,p,ref,y in zip(ax,('B1 humo (FU)','B2 visibilidad < 8 km','B3 AOD'),(.5,.5,0),('AUC, humo en METAR','AUC, visibilidad < 8 km','Correlación de Spearman con AOD')):
    g=B[B.prueba==p]; puntos(x,F,ref,lambda t,c,g=g:g[(g.tramo==t)&((g.comparacion=='general')==(c=='general'))][['valor','lo','hi']].values[0]); x.set_ylabel(y); x.tick_params(axis='x',labelsize=7.5); x.set_ylim(*((0.3,1.02) if ref else (-.5,1.02)))
h,l=ax[0].get_legend_handles_labels(); f.legend(h,l,loc='outside upper center',ncol=2); guarda(f,'fig_indice_y_humo_observado')
