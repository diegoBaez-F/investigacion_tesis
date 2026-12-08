"""Figuras de contexto de los 94 textos ambiguos de PM10 en FIUNA."""
import argparse
from pathlib import Path
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
import pandas as pd

MARGIN = pd.Timedelta(hours=6)
STEP = pd.Timedelta(minutes=5)
PM = ['pm1','pm25','pm10']
COLORS = ['#0072b2','#009e73','#555555']


def draw(ax, x, y, *, color, label=None):
    """Traza tramos contiguos y dibuja todas las filas originales, incluso repetidas."""
    x = pd.DatetimeIndex(x)
    y = np.asarray(y, dtype=float)
    keep = np.r_[False, np.diff(x.asi8) == STEP.value] if len(x) else np.array([], bool)
    values = np.empty(len(y)*2)
    values[0::2] = np.where(keep, np.r_[np.nan, y][:-1], np.nan)
    values[1::2] = y
    dates = np.repeat(x.to_numpy(),2)
    dates[2::2] = x.to_numpy()[:-1]
    ax.plot(dates, values, color=color, lw=.75, alpha=.9)
    ax.plot(x,y,ls='none',marker='.',ms=1.9,color=color,label=label)


def label_axis(ax, unit, top=None):
    ax.set_ylabel(unit)
    ax.grid(alpha=.24)
    if top is not None:
        ax.set_yscale('symlog',linthresh=10)
        ax.set_ylim(0,top)


def plot_event(file, blocks, views, lo, hi, first, last, affected, name):
    others = [s for s in views if s not in affected]
    # Dos columnas en comparación, mismo eje, escala y límite para todas las concentraciones de la página.
    ncompare = (len(others)+4)//5
    height = 1.27*len(affected) + 1.9*ncompare + 3.25
    fig = plt.figure(figsize=(11.5,height),layout='constrained')
    grid = fig.add_gridspec(len(affected)+ncompare+1,2,
        height_ratios=[1.45]*len(affected)+[1.85]*ncompare+[1.35])
    peak = max(float(blocks.candidato.max()),max(
        (v[PM].max().max() for v in views.values() if v[PM].notna().any().any()),default=0))
    top = peak*1.15
    anchor = None
    axes = []
    def panel(slot):
        nonlocal anchor
        ax = fig.add_subplot(slot,sharex=anchor)
        if anchor is None: anchor=ax
        axes.append(ax)
        return ax

    for i,s in enumerate(affected):
        ax=panel(grid[i,:])
        v=views[s]
        for field,color in zip(PM,COLORS):
            draw(ax,v.utc,v[field],color=color)
        b=blocks[blocks.estacion.eq(s)]
        ax.scatter(b.utc,b.candidato,s=31,marker='D',facecolors='none',edgecolors='#d55e00',lw=1.05,zorder=5)
        ax.set_title(s+' · fracciones registradas',loc='left',fontsize=9)
        label_axis(ax,'µg/m³',top)
        if i==0:
            artists=[Line2D([],[],color=c,lw=1.5,label=k) for c,k in zip(COLORS,['PM₁','PM₂,₅','PM₁₀'])]
            artists.append(Line2D([],[],marker='D',color='#d55e00',markerfacecolor='none',ls='none',label='PM₁₀ candidato'))
            ax.legend(handles=artists,loc='lower left',ncol=4,fontsize=7,frameon=True)

    palette=plt.get_cmap('tab10').colors
    for group in range(ncompare):
        ax=panel(grid[len(affected)+group,:])
        for i,s in enumerate(others[group*5:(group+1)*5], start=group*5):
            v=views[s]
            if v.pm10.notna().any():
                draw(ax,v.utc,v.pm10,color=palette[i%10],label=s)
            else:
                ax.plot([],[],color=palette[i%10],label=s+' (sin PM₁₀)')
        ax.set_title('PM₁₀ · otras estaciones de la red',loc='left',fontsize=9)
        label_axis(ax,'µg/m³',top)
        ax.legend(loc='lower left',fontsize=7,ncol=5,frameon=True)

    ax=panel(grid[-1,:])
    available=[]
    for i,s in enumerate(affected):
        v=views[s]
        if v.hum.notna().any():
            draw(ax,v.utc,v.hum,color=palette[i],label=s)
            available.append(s)
    missing=[s for s in affected if s not in available]
    ax.set_title('Humedad relativa · estaciones afectadas'+
                 (' · sin lecturas: '+', '.join(missing) if missing else ''),loc='left',fontsize=9)
    label_axis(ax,'%')
    ax.set_ylim(0,max(103,max((views[s].hum.max() for s in available),default=0)*1.02))
    if available:
        ax.legend(loc='lower left',fontsize=7,ncol=5)
    for a in axes:
        a.set_xlim(lo,hi)
        if first==last:
            a.axvline(first,color='#d55e00',ls=':',lw=.9,zorder=0)
        else:
            a.axvspan(first,last,color='#e69f00',alpha=.13,lw=0,zorder=0)
        a.tick_params(labelsize=8,labelbottom=a is ax)
    locator=mdates.AutoDateLocator(minticks=4,maxticks=8)
    ax.xaxis.set_major_locator(locator)
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%d/%m %H:%M'))
    ax.set_xlabel('UTC candidato · marcas a cinco minutos')
    fig.suptitle(f'{name} · {first:%d/%m/%Y} · {len(blocks)} registros candidatos\n'
                 'Concentraciones con escala lineal hasta 10 µg/m³ y logarítmica por encima',fontsize=12)
    fig.savefig(file)
    plt.close(fig)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('codex',type=Path,help='directorio FIUNA/CODEX')
    p.add_argument('salida',type=Path)
    args=p.parse_args()
    carbon=args.codex/'REFERENCIA_TEMPORAL'
    sys.path.insert(0,str(carbon))
    sys.path.insert(0,str(carbon/'REVISION_CODEX'))
    from auditar_estructura import raw
    from auditar_procedencia_y_relojes import resolve_fiuna_raw_dir
    # Se reutilizan los cortes y números de línea ya comprobados, sin elegir entre duplicados.
    events=pd.read_csv(carbon/'tablas/ajustes_estacionales_red.tsv',sep='\t')
    blocks=pd.read_csv(carbon/'tablas/bloques_compensatorios_22.tsv',sep='\t')
    inventory=pd.read_csv(args.codex/'PROCESAMIENTO_INTERMEDIO/tablas/rapido/tokens_no_numericos.tsv',
        sep='\t',dtype={'token':str},parse_dates=['fecha'])
    assert len(inventory)==94 and inventory.campo.eq('MP10').all()
    inventory['candidato']=inventory.token.str.replace('.','',n=1,regex=False).astype(float)
    root=resolve_fiuna_raw_dir()
    series={}
    matched=[]
    for s in (f'Estacion{i}' for i in range(1,12)):
        parts=[]
        for year in (2020,2021,2019):
            path=root/f'Datos {year}'/f'{s}.csv'
            if not path.is_file(): continue
            f=raw(path,year)
            t=f.t.copy()
            off=pd.Series(4 if year==2019 else 3,index=f.index)
            for b in blocks[(blocks.estacion==s)&(blocks.anio==year)].itertuples():
                ix=f.linea.between(b.csv_line_inicio,b.csv_line_fin)
                t.loc[ix]-=pd.Timedelta(hours=1)
            for e in events[(events.estacion==s)&(events.anio==year)].itertuples():
                off.loc[f.linea.ge(e.csv_line_nueva)]+=(-1 if e.evento.startswith('primavera') else 1)
            f['utc']=t+pd.to_timedelta(off,unit='h')
            q=inventory[(inventory.estacion==s)&(inventory.anio==year)]
            if len(q):
                trace=q.merge(f[['linea','id','t','pm10','pm1','pm25','hum','utc']],
                              left_on='fila',right_on='linea',validate='one_to_one')
                assert len(trace)==len(q) and trace.token.eq(trace.pm10).all() and trace.fecha.eq(trace.t).all()
                matched.append(trace)
            for v in PM+['hum']:
                f[v]=pd.to_numeric(f[v],errors='coerce')
            parts.append(f[['utc',*PM,'hum']])
        series[s]=pd.concat(parts,ignore_index=True).sort_values('utc',kind='stable')
    if sum(map(len,matched))!=94:
        raise ValueError('Correspondencia incompleta de registros')
    r=pd.concat(matched,ignore_index=True).sort_values(['utc','estacion','fila'])
    r['acontecimiento']=(r.utc.diff().gt(MARGIN).cumsum()+1).map(lambda n:f'E{n:02d}')
    args.salida.mkdir(parents=True,exist_ok=True)
    figures=args.salida/'figuras'
    figures.mkdir(exist_ok=True)
    table=[]
    for name,b in r.groupby('acontecimiento',sort=True):
        first,last=b.utc.min(),b.utc.max()
        lo,hi=first-MARGIN,last+MARGIN
        affected=sorted(set(b.estacion),key=lambda s:int(s.removeprefix('Estacion')))
        views={s:f[f.utc.between(lo,hi)] for s,f in series.items()}
        file=figures/f'{name}_{first:%Y-%m-%d}.pdf'
        plot_event(file,b,views,lo,hi,first,last,affected,name)
        table.append(dict(acontecimiento=name,primera_utc=first,ultima_utc=last,ventana_desde_utc=lo,
                          ventana_hasta_utc=hi,n=len(b),estaciones=', '.join(affected),
                          candidatas_min=b.candidato.min(),candidatas_max=b.candidato.max(),
                          figura=str(file.relative_to(args.salida))))
    cols=['acontecimiento','estacion','anio','fila','id','fecha','utc','token','candidato','pm1','pm25','hum','retenida']
    r[cols].to_csv(args.salida/'REGISTROS_AMBIGUOS.tsv',sep='\t',index=False)
    pd.DataFrame(table).to_csv(args.salida/'ACONTECIMIENTOS.tsv',sep='\t',index=False)
    print(len(r),'filas trazadas y',len(table),'acontecimientos con figuras')


if __name__=='__main__':
    main()
