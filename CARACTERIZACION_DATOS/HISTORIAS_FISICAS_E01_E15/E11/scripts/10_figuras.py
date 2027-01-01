"""Figuras de E11, con el formato de las series y las imágenes de E04."""
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.dates as md
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter
import numpy as np
import pandas as pd
import shapefile
from ventana import OFFSET, HUSO, H1

R = Path(__file__).resolve().parents[1]
O = R/'salidas'
plt.rcParams.update({
    'font.size':9,'axes.spines.top':False,'axes.spines.right':False,
    'axes.edgecolor':'#888','axes.grid':True,'axes.axisbelow':True,
    'grid.color':'#e6e6e3','grid.linewidth':.6,'legend.frameon':False,
    'pdf.fonttype':42,
})
BLUE, ORANGE, GRAY = '#236fbd', '#c34e20', '#555550'
COMA = FuncFormatter(lambda x,p:f'{x:g}'.replace('.',',').replace('-','−'))
WEST = FuncFormatter(lambda z,p:f'{abs(z):.0f}° O')
SOUTH = FuncFormatter(lambda z,p:f'{abs(z):.0f}° S')
PM = 'PM$_{2{,}5}$ (µg m$^{-3}$)'
x = pd.read_csv(O/'cronologia_horaria.csv',parse_dates=['local']).set_index('local')
m = pd.read_csv(O/'metar_leido.csv',parse_dates=['local'])
m = m.loc[m.station.eq('SGAS')]
a = pd.read_csv(O/'aod_50km.csv',parse_dates=['local']).query('valida')

def save(fig, name):
    for ax in fig.axes:
        assert not ax.texts and not ax.get_title() and not ax.get_title(loc='left')
    fig.canvas.draw()
    bounds = fig.get_tightbbox(fig.canvas.get_renderer())
    w, h = fig.get_size_inches()
    assert 0 <= bounds.x0 <= bounds.x1 <= w and 0 <= bounds.y0 <= bounds.y1 <= h, name
    for ext in ('pdf','png'):
        fig.savefig(O/f'fig_E11_{name}.{ext}',dpi=300)
    plt.close(fig)

def series(ratios, height):
    return plt.subplots(len(ratios),1,figsize=(7.2,height),sharex=True,
                        height_ratios=ratios,layout='constrained')

def date_axis(fig, axes, start=None, end=None, zoom=False):
    for ax in axes:
        ax.yaxis.set_major_formatter(COMA)
    ax = axes[-1]
    ax.set_xlim(start if start is not None else x.index[0],
                end if end is not None else x.index[-1]+pd.Timedelta(hours=1))
    ax.xaxis.set_major_locator(md.HourLocator(byhour=[0,4,8,12,16,20]) if zoom else md.DayLocator())
    ax.xaxis.set_major_formatter(md.DateFormatter('%d/%m\n%H:%M' if zoom else '%d/%m'))
    ax.set_xlabel(f'Hora local ({HUSO})' if zoom else f'Fecha local ({HUSO})')
    fig.align_ylabels(axes)

def pm(fig, ax, all_stations=True):
    if all_stations:
        for s in range(2,11):
            ax.plot(x.index,x[str(s)],color='#b7b7b0',lw=.7,
                    label='Estaciones 2 a 10' if s==2 else None)
    ax.plot(x.index,x.cerrito,color=ORANGE,lw=1.15,label='Cerrito')
    ax.plot(x.index,x.nucleo,color=BLUE,lw=1.7,label='Mediana de las estaciones 2 a 10')
    if all_stations:
        values = x[[str(s) for s in range(2,11)]+['nucleo','cerrito']]
        low = values.min().min()
        high = values.max().max()
        if low > 0:
            ax.set_yscale('log')
            lower, upper = low*.85, high*1.15
            ticks = [.1,.2,.5,1,2,5,10,20,50,100,200,500]
            ax.set_yticks([tick for tick in ticks if lower<=tick<=upper])
            ax.set_ylim(lower,upper)
        else:
            ax.set_yscale('symlog',linthresh=1)
            ax.set_ylim(min(0,low),high*1.15)
    else:
        ax.set_ylim(bottom=0)
    ax.set_ylabel(PM)
    handles, labels = ax.get_legend_handles_labels()
    fig.legend(handles,labels,loc='outside upper center',ncol=len(handles),fontsize=8)

def wind(ax, window, step):
    ax.plot(window.local,window.v,color=BLUE,lw=1.1)
    exact = window.local.dt.minute.eq(0)
    at_interval = window.local.dt.hour.mod(step).eq(0)
    q = window.loc[window.v.gt(0)&window.dir.notna()&exact&at_interval]
    angle = np.radians(q.dir)
    wind_top = max(16., window.v.max() * 1.12)
    ax.quiver(q.local,np.full(len(q),wind_top * 13 / 16),-np.sin(angle),-np.cos(angle),
              scale=45,width=.002,color=GRAY)
    ax.set_ylim(0,wind_top)
    ax.set_ylabel('Viento (m s$^{-1}$)')

f, ax = series([2.1,1,1,1],7.5)
pm(f,ax[0])
wind(ax[1],m,4)
ax[2].plot(m.local,m.vis,color=GRAY,lw=1.0)
for target, key in [('FU','Humo (FU)'),('HZ','Calima (HZ)')]:
    q = m[m.fu] if target=='FU' else m[m.fenomenos.fillna('').str.contains(target)]
    if not q.empty:
        ax[2].scatter(q.local,q.vis,s=12,marker='x' if target=='HZ' else 'o',
                      color=ORANGE if target=='HZ' else BLUE,label=key,zorder=3)
if ax[2].get_legend_handles_labels()[0]:
    ax[2].legend(loc='lower right',fontsize=8)
ax[2].set_ylim(0,11)
ax[2].set_ylabel('Visibilidad (km)')
for satellite, label, marker in [('MOD','Terra','o'),('MYD','Aqua','s')]:
    q = a[a.sat.eq(satellite)]
    ax[3].scatter(q.local,q.aod,label=label,marker=marker,color=BLUE if satellite=='MOD' else ORANGE,s=19)
if not a.empty:
    ax[3].set_ylim(bottom=min(0,a.aod.min()-.005))
if a.empty:
    ax[3].set_ylim(0,1)
ax[3].set_ylabel('AOD (550 nm)')
if not a.empty:
    ax[3].legend(loc='upper left',ncol=2,fontsize=8)
date_axis(f,ax)
save(f,'series')

f, ax = series([1.6,1,1,1,1,1],9.3)
pm(f,ax[0],False)
peak_time = x.nucleo.idxmax()
start = max(x.index[0],peak_time-10*H1)
end = min(x.index[-1]+H1,peak_time+14*H1)
zoom = x.loc[start:end]
ax[0].set_ylim(0,zoom[['nucleo','cerrito']].max().max()*1.15)
ax[4].set_ylim(0,max(.1,zoom.celda.max()*1.15))
wind(ax[1],m[m.local.between(start,end)],2)
ax[2].plot(m.local,m.temperatura,color=ORANGE,lw=1.1)
ax[2].set_ylabel('Temperatura (°C)')

ax[3].plot(m.local,m.qnh,color=GRAY,lw=1.1)
ax[3].set_ylabel('QNH (hPa)')

hours = md.date2num(x.index)
ax[4].bar(hours,x.celda,width=1/24,align='edge',color=BLUE)
ax[4].set_ylabel('Lluvia estimada\n(mm h$^{-1}$)')
ax[4].set_ylim(bottom=0)
ax[5].plot(zoom.index,zoom.capa_limite_centro_wrf_m,color=ORANGE,lw=1.1,label='WRF')
ax[5].plot(zoom.index,zoom.capa_limite_era5_m,color=BLUE,lw=1.1,label='ERA5')
ax[5].set_ylim(0, 1.25 * zoom[['capa_limite_centro_wrf_m','capa_limite_era5_m']].max().max())
ax[5].set_ylabel('Capa límite (m)')
ax[5].legend(loc='upper right',ncol=2,fontsize=8)
date_axis(f,ax,start,end,True)
save(f,'detalle')
print('Detalle',start,end)

f, ax = series([1.7,1,1],5.6)
pm(f,ax[0],False)
ax[1].plot(x.index,x.indice,color=BLUE,lw=1.35)
ax[1].set_ylabel('Índice de humo\n(0–1)')
ax[1].set_ylim(0,1.06)
ax[2].plot(x.index,x.paso_por_fuegos_h,color=GRAY,lw=1.2)
ax[2].set_ylabel('Paso por fuegos\n(h equivalentes)')
ax[2].set_ylim(bottom=0)
date_axis(f,ax)
save(f,'indice_humo')

peak_times = []
for name in ('picos_nucleo.csv','picos_cerrito.csv'):
    peak_times.extend(pd.read_csv(O/name,parse_dates=['local']).local)
dates = sorted({t.normalize() for t in [*peak_times,*m.loc[m.fu,'local']]})
local_gibs = R/'datos/gibs'
gibs = Path.home()/'historia_fisica_E02_E15_20261231/datos/gibs'
available = []
for date in dates:
    name = f'VIIRS_{date:%Y%m%d}.png'
    for folder in (gibs, local_gibs):
        source = folder / name
        if source.is_file():
            available.append((date, source))
            break
if available:
    ncols = min(3,len(available))
    nrows = (len(available)+ncols-1)//ncols
    f, axes = plt.subplots(nrows,ncols,figsize=(2.3*ncols,2.4*nrows+.3),squeeze=False,layout='constrained')
    for ax,(d,source) in zip(axes.flat,available):
        ax.imshow(plt.imread(source),extent=(-64,-50,-31,-17),interpolation='antialiased')
        ax.plot(-57.63,-25.29,'o',mfc='none',mec='#ff3b30',mew=1.2,ms=6)
        ax.grid(False)
        ax.set_xticks([-62,-58,-54])
        ax.set_yticks([-30,-26,-22,-18])
        ax.xaxis.set_major_formatter(WEST)
        ax.yaxis.set_major_formatter(SOUTH)
        ax.set_xlabel(f'Longitud (°) · {d:%d/%m/%Y}')
        ax.set_ylabel('Latitud (°)')
    for ax in list(axes.flat)[len(available):]:
        ax.set_axis_off()
    f.legend(handles=[Line2D([0],[0],marker='o',ls='none',mfc='none',mec='#ff3b30',label='Asunción')],
             loc='outside upper center',fontsize=8)
    save(f,'viirs')
print('VIIRS', [str(d.date()) for d,_ in available], 'sin imagen', [str(d.date()) for d in dates if d not in dict(available)])

boundary_file = Path.home()/'.local/share/cartopy/shapefiles/natural_earth/cultural/ne_10m_admin_0_countries.shp'
borders = []
for record in shapefile.Reader(str(boundary_file),encoding='utf-8').iterShapeRecords():
    if record.record['ADMIN'] in {'Paraguay','Argentina','Bolivia','Brazil','Uruguay','Chile','Peru'}:
        points = np.asarray(record.shape.points)
        ends = [*record.shape.parts,len(points)]
        borders += [points[i:j] for i,j in zip(ends,ends[1:])]

def map_axes(ax, limits=(-66,-46,-33,-14)):
    for line in borders:
        ax.plot(*line.T,color='#676761',lw=.38,zorder=2)
    ax.plot(-57.63,-25.29,'o',mfc='none',mec=ORANGE,mew=1,ms=5,zorder=3)
    ax.set(xlim=limits[:2],ylim=limits[2:],aspect='equal')
    ax.set_xticks([-65,-60,-55,-50])
    ax.set_yticks([-30,-25,-20,-15])
    ax.xaxis.set_major_formatter(WEST)
    ax.yaxis.set_major_formatter(SOUTH)
    ax.grid(False)

receptor = Line2D([0],[0],marker='o',ls='none',mfc='none',mec=ORANGE,label='Asunción')
cases = [x.nucleo.idxmax(), x.cerrito.idxmax(), x.nucleo.idxmin()]
with np.load(O/'residencia_hysplit.npz') as saved:
    local = pd.DatetimeIndex(saved['local'])
    values = saved['horas'][local.get_indexer(cases)]
    lat,lon = saved['lat'],saved['lon']
ncols = min(4,len(cases))
nrows = (len(cases)+ncols-1)//ncols
f, axes = plt.subplots(nrows,ncols,figsize=(9,3.2*nrows),squeeze=False,sharex=True,sharey=True,layout='constrained')
for ax in list(axes.flat)[len(cases):]:
    ax.set_axis_off()
for ax, values_at in zip(axes.flat, values):
    field = ax.pcolormesh(lon,lat,np.ma.masked_less(values_at,.01),cmap='Blues',
                          norm=LogNorm(.01,15),rasterized=True)
    map_axes(ax)
for ax in list(axes.flat)[max(0,len(cases)-ncols):len(cases)]:
    ax.tick_params(labelbottom=True)
    ax.set_xlabel('Longitud (°)')
for ax in axes[:,0]:
    ax.set_ylabel('Latitud (°)')
cb = f.colorbar(field,ax=axes,shrink=.82,format=COMA,ticks=[.01,.1,1,10])
cb.set_label('Residencia (h)')
f.legend(handles=[receptor],loc='outside upper center',fontsize=8)
save(f,'procedencia')
print('Residencia', [t.strftime('%d/%m %H:%M') for t in cases])

fire = pd.read_csv(O/'fuegos_region.csv',parse_dates=['local'],usecols=['local','sat','latitude','longitude'])
fire = fire.loc[fire.local.between(x.index[0],x.index[-1]+pd.Timedelta(hours=1),inclusive='left')]
lat,lon = np.arange(-33,-14+.5,.5),np.arange(-66,-46+.5,.5)
f, axes = plt.subplots(1,2,figsize=(7.2,3.45),sharex=True,sharey=True,layout='constrained')
for ax,family,color in zip(axes,('VIIRS','MODIS'),('Blues','Purples')):
    q = fire.loc[fire.sat.str.startswith(family)]
    data = np.histogram2d(q.latitude,q.longitude,bins=(lat,lon))[0]
    field = ax.pcolormesh(lon,lat,np.ma.masked_less(data,1),cmap=color,
                          norm=LogNorm(1,1000),rasterized=True)
    cb = f.colorbar(field,ax=ax,shrink=.81,ticks=[1,10,100,1000],format=COMA)
    cb.set_label(f'{family} (detecciones/celda)')
    map_axes(ax)
    ax.set_xlabel('Longitud (°)')
axes[0].set_ylabel('Latitud (°)')
f.legend(handles=[receptor],loc='outside upper center',fontsize=8)
save(f,'focos')
