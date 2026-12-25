"""Figuras vectoriales del diagnóstico. Ejecutar desde analizar.py."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from analizar import read_model

BLUE='#146080'
ORANGE='#a84620'
GREEN='#367248'


def export(fig,dest,name):
    fig.savefig(dest/f'{name}.pdf',metadata={'CreationDate':None,'ModDate':None})
    plt.close(fig)


def cycles(out,d,blh):
    fig,axes=plt.subplots(1,3,figsize=(11,3.3),layout='constrained')
    b=blh.loc[blh.site.eq('H1')]
    for ax,(data,field,ylabel) in zip(axes,[(d,'speed','Rapidez observada (m/s)'),
                (d,'rhum','HR observada (%)'),(b,'blh','BLH de ERA5 (m AGL)')]):
        for sem,color in [(1,BLUE),(2,ORANGE)]:
            q=data.loc[data.semester.eq(sem)].groupby('hour')[field].quantile([.25,.5,.75]).unstack()
            ax.plot(q.index,q[.5],color=color,label=f'Semestre {sem}')
            ax.fill_between(q.index,q[.25],q[.75],color=color,alpha=.16,linewidth=0)
        ax.set(xlabel='Hora civil de Asunción',ylabel=ylabel,xlim=(0,23),xticks=[0,6,12,18,23])
        ax.grid(alpha=.2)
    axes[0].legend(frameon=False,fontsize=8)
    export(fig,out,'fig01_ciclos_DINAC_y_BLH')


def ventilation(out):
    q=pd.read_csv(out/'03_sensibilidad_bloques.tsv',sep='\t')
    q['id']=q.site.str.removeprefix('Estacion').astype(int)
    fig,ax=plt.subplots(figsize=(7,4),layout='constrained')
    for width,tint,offset in [(7,BLUE,-.14),(14,ORANGE,.14)]:
        data=q.loc[q.days.eq(width)].sort_values('id')
        yy=data.id+offset
        ax.hlines(yy,data.bound_low,data.bound_high,color=tint,lw=1.3)
        ax.scatter(data.difference,yy,color=tint,s=17,label=f'Bloques de {width} días')
    ax.axvline(0,color='.4',lw=.75)
    ax.set(xlabel='Diferencia de medianas de anomalía de PM₂,₅ (µg/m³)',ylabel='Estación FIUNA',
           yticks=range(1,12),ylim=(11.65,.35))
    ax.grid(axis='x',alpha=.24)
    ax.legend(loc='lower right',frameon=False,fontsize=8)
    export(fig,out,'fig02_viento_BLH_y_PM25')


def cases(out,models,w,p,d,f,chem):
    dates={'E03':'2019-09-10T00Z','E05':'2019-10-02T08Z'}
    fig,axes=plt.subplots(4,2,figsize=(10,8),layout='constrained')
    for j,(e,ds) in enumerate(dates.items()):
        t=pd.Timestamp(ds)
        get=lambda tab:tab.loc[tab.time.between(t-pd.Timedelta(hours=12),t+pd.Timedelta(hours=12))]
        met=get(d)
        s=get(w.loc[w.episode.eq(e)&w.site.eq('Asuncion')])
        profile=get(p.loc[p.episode.eq(e)&p.z.le(5000)])
        obs=get(f).groupby('time').pm25.agg(['median','count']).reset_index()
        chem_e=chem.loc[chem.episode.eq(e)].assign(time=lambda x:x.time+pd.Timedelta(minutes=30))
        c=get(chem_e)
        ax=axes[0,j]
        ax.plot(met.time,met.temp,color=BLUE,label='DINAC 86218')
        ax.plot(s.time,s.temp,color=ORANGE,label='WRF Asunción')
        ax.set(title=f'{e} · {t:%d/%m/%Y}',ylabel='Temperatura (°C)')
        ax.legend(frameon=False,fontsize=8)
        ax=axes[1,j]
        ax.plot(s.time,s.PBLH,color=ORANGE,label='PBLH Asunción')
        sc=ax.scatter(profile.time,profile.z,c=profile.theta_v,s=8,cmap='viridis',vmin=296,vmax=318)
        ax.set(ylabel='Altura AGL (m)',ylim=(0,5000))
        ax.legend(frameon=False,fontsize=8)
        ax=axes[2,j]
        ax.bar(s.time+pd.Timedelta(minutes=30),s.rain,width=.035,color=BLUE)
        ax.set(ylabel='Lluvia WRF (mm/h)',ylim=(0,.28))
        ax=axes[3,j]
        ax.plot(obs.time,obs['median'].where(obs['count']>=6),color=BLUE,label='Mediana FIUNA ≥6 sitios')
        ax.plot(c.time,c.pm25_first,color=ORANGE,label='Primera capa CHIMERE')
        ax.set(ylabel='PM₂,₅ (µg/m³)',xlabel='Hora UTC')
        ax.legend(frameon=False,fontsize=8)
        for k in range(4):
            axis=axes[k,j]
            axis.axvline(t,color='.35',lw=.8,ls=':')
            axis.xaxis.set_major_locator(mdates.HourLocator(byhour=[0,6,12,18]))
            axis.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
            axis.tick_params(labelbottom=(k==3))
            axis.grid(alpha=.17)
    fig.colorbar(sc,ax=axes[1,:],label='θᵥ WRF en 86218 (K)',shrink=.95)
    export(fig,out,'fig03_transiciones_E03_E05')
    maps=read_model(models,'map')
    if maps.empty:
        return
    fig,axes=plt.subplots(2,2,figsize=(9,7),layout='constrained',sharex=True,sharey=True)
    for ix,((episode,time),data) in enumerate(maps.groupby(['episode','time'])):
        ax=axes.flat[ix]
        im=ax.tricontourf(data.lon,data.lat,data.t2,levels=np.arange(0,42,2),cmap='RdYlBu_r',extend='both')
        grid_lat=np.floor(data.lat/1.0)
        grid_lon=np.floor(data.lon/1.0)
        arrows=data.loc[~pd.DataFrame({'lat':grid_lat,'lon':grid_lon}).duplicated()]
        ax.quiver(arrows.lon,arrows.lat,arrows.u,arrows.v,color='#222222',scale=160,width=.002)
        ax.scatter(-57.647,-25.2867,marker='x',color='black',s=32)
        ax.set(title=f'{episode} · {time:%d/%m %H:%M} UTC',xlabel='Longitud (°)',ylabel='Latitud (°)')
    fig.colorbar(im,ax=axes,label='Temperatura WRF a 2 m (°C)',shrink=.85)
    export(fig,out,'fig04_campos_regionales_E03_E05')


def deposition(out,dep):
    data=dep.loc[dep.episode.eq('E08')].sort_values('time')
    fig,axes=plt.subplots(3,1,figsize=(9,6),layout='constrained',sharex=True)
    axes[0].bar(data.time,data.topc,width=-.21,align='edge',color=BLUE,label='CHIMERE')
    axes[0].plot(data.time,data.wrf_rain,color=ORANGE,marker='.',label='WRF')
    axes[0].set(ylabel='Precipitación (mm)')
    for field,color in [('DUST',ORANGE),('BCAR',BLUE),('OCAR',GREEN)]:
        for mode,ax in [('DRY',axes[1]),('WET',axes[2])]:
            ax.plot(data.time,data[f'{field}_aerbin{mode}']*1e9,marker='.',lw=1,color=color,label=field)
    for ax,label in zip(axes[1:],['Dep. seca','Dep. húmeda']):
        ax.set(ylabel=f'{label}\n(10⁻⁹ g/cm²/6 h)')
    for ax in axes:
        ax.grid(alpha=.2)
        ax.legend(frameon=False,ncol=3,fontsize=8)
    axes[-1].set(xlabel='Marca final UTC · cadencia de seis horas')
    axes[-1].xaxis.set_major_formatter(mdates.DateFormatter('%d/%m'))
    export(fig,out,'fig05_deposicion_E08')


def plot_all(out,models,d,f,blh,w,p,dep,chem):
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,
                         'axes.spines.right':False,'pdf.fonttype':42})
    cycles(out,d,blh)
    ventilation(out)
    cases(out,models,w,p,d,f,chem)
    deposition(out,dep)
