#!/usr/bin/env python3
"""Caracterizacion observacional multifraccion FIUNA, exclusivamente desarrollo 2A.
No modifica entradas. El filtro Arrow se aplica antes de materializar observaciones.
"""
import argparse
import hashlib
import itertools
import json
import math
import platform
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
from scipy.stats import rankdata

START = pd.Timestamp('2019-04-01T00:00:00Z')
END = pd.Timestamp('2020-05-01T00:00:00Z')
COMMON = pd.Timestamp('2020-01-01T03:00:00Z')
GRID = pd.date_range(START, END, freq='h', inclusive='left')
FRACTIONS = ['pm1', 'pm25', 'pm10']
STATIONS = list(range(1, 12))
LABELS = {'pm1': 'PM₁', 'pm25': 'PM₂,₅', 'pm10': 'PM₁₀'}
COLORS = {'pm1': '#236F91', 'pm25': '#D27A36', 'pm10': '#4D7562'}


def sha(path):
    with open(path, 'rb') as handle:
        return hashlib.file_digest(handle, 'sha256').hexdigest()


def quant(x, p):
    x = np.asarray(x, dtype=float)
    x = x[np.isfinite(x)]
    return float(np.quantile(x, p, method='inverted_cdf')) if x.size else np.nan


def stats(x):
    x = np.asarray(x, dtype=float)
    x = x[np.isfinite(x)]
    row = {'n': len(x), 'media': x.mean() if len(x) else np.nan,
           'desv_muestral': x.std(ddof=1) if len(x) > 1 else np.nan,
           'min': x.min() if len(x) else np.nan, 'max': x.max() if len(x) else np.nan}
    row.update({f'p{p}': quant(x,p/100) for p in (5,25,50,75,90,95,99)})
    row['iqr'] = row['p75'] - row['p25']
    return row


def corr(x, y, ranked=False):
    mask = np.isfinite(x) & np.isfinite(y)
    x, y = np.asarray(x)[mask], np.asarray(y)[mask]
    if len(x) < 2: return len(x), np.nan
    if ranked: x, y = rankdata(x), rankdata(y)
    x, y = x - x.mean(), y - y.mean()
    den = np.sqrt(np.dot(x,x)*np.dot(y,y))
    return len(x), float(np.clip(np.dot(x,y)/den,-1,1)) if den > 0 else np.nan


def distance(a, b):
    p1,p2 = np.deg2rad([a.latitud,b.latitud]); dl = np.deg2rad(b.longitud-a.longitud)
    h = np.sin((p2-p1)/2)**2+np.cos(p1)*np.cos(p2)*np.sin(dl/2)**2
    return float(6371*2*np.arcsin(np.sqrt(np.clip(h,0,1))))


def mean_matrix(x, mask):
    n = mask.sum(axis=1)
    mean = np.divide(np.where(mask,x,0).sum(axis=1), n, out=np.full(len(n),np.nan), where=n>0)
    return n, mean


def read_station(root, st):
    path = root/f'Estacion{st}.parquet'
    columns = ['utc','hay_observacion','fila_uid',*FRACTIONS,'hum']
    table = pq.read_table(path, columns=columns, filters=[('utc','>=',START),('utc','<',END)])
    d = table.to_pandas(); utc = pd.to_datetime(d.utc,utc=True)
    assert (utc>=START).all() and (utc<END).all() and utc.is_unique
    idx = ((utc.astype('int64').to_numpy()-START.value)//300_000_000_000).astype(int)
    assert np.all((utc.astype('int64').to_numpy()-START.value)%300_000_000_000==0)
    assert np.all(np.diff(idx)==1) and (idx>=0).all() and (idx<len(GRID)*12).all()
    observed = d.hay_observacion.to_numpy(dtype=bool)
    assert d.loc[observed,'fila_uid'].notna().all()
    assert d.loc[observed,'fila_uid'].is_unique
    def place(x, fill=np.nan):
        flat = np.full(len(GRID)*12,fill,dtype=float)
        flat[idx] = x
        return flat.reshape(len(GRID),12)
    out = pd.DataFrame(index=GRID)
    out.index.name='inicio_utc'; out['estacion']=st
    out['n_posiciones']=place(np.ones(len(d)),0).sum(axis=1).astype(int)
    out['n_registros']=place(observed,0).sum(axis=1).astype(int)
    x = {v:place(pd.to_numeric(d[v],errors='raise').astype(float).to_numpy()) for v in [*FRACTIONS,'hum']}
    for v in x:
        valid = np.isfinite(x[v]); assert not valid[~place(observed,0).astype(bool)].any()
        n, m = mean_matrix(x[v],valid)
        out[f'{v}_n']=n; out[v]=np.where(n>=6,m,np.nan); out[f'{v}_c9']=np.where(n>=9,m,np.nan); out[f'{v}_c12']=np.where(n==12,m,np.nan)
        out[f'{v}_ceros_n']=(valid&(x[v]==0)).sum(axis=1); out[f'{v}_negativos_n']=(valid&(x[v]<0)).sum(axis=1)
    tri = np.logical_and.reduce([np.isfinite(x[v]) for v in FRACTIONS]); out['tripletas_n']=tri.sum(axis=1)
    out['triple_cero_n']=(tri&(x['pm1']==0)&(x['pm25']==0)&(x['pm10']==0)).sum(axis=1)
    out['tripletas_invertidas_n']=(tri&((x['pm1']>x['pm25'])|(x['pm25']>x['pm10']))).sum(axis=1)
    for v in FRACTIONS:
        n,m=mean_matrix(x[v],tri); out[f'{v}_comun']=np.where(n>=6,m,np.nan)
    for name, lo, hi in [('fina','pm1','pm25'),('gruesa','pm25','pm10')]:
        pair=np.isfinite(x[lo])&np.isfinite(x[hi]); positive=pair&(x[lo]>0)&(x[hi]>0)
        out[f'{name}_pares_n']=pair.sum(axis=1); out[f'{name}_positivos_n']=positive.sum(axis=1)
        out[f'{name}_iguales_n']=(positive&(x[lo]==x[hi])).sum(axis=1)
        out[f'{name}_inversiones_n']=(pair&(x[lo]>x[hi])).sum(axis=1)
        n, low=mean_matrix(x[lo],pair); _,high=mean_matrix(x[hi],pair)
        out[f'{name}_diff']=np.where(n>=6,high-low,np.nan)
        out[f'{name}_ratio']=np.divide(low,high,out=np.full(len(n),np.nan),where=(n>=6)&(high>0)&(low>=0))
    assert (out.index>=START).all() and (out.index+pd.Timedelta('1h')<=END).all()
    # Huella del contenido filtrado, sin leer bytes de las observaciones reservadas para calcular hashes.
    digest=hashlib.sha256(); digest.update(pd.util.hash_pandas_object(d,index=False).values.tobytes())
    return out, {'estacion':st,'filas_filtradas':len(d),'primera_utc':str(utc.min()),'ultima_utc':str(utc.max()),'huella_filas_filtradas':digest.hexdigest()}


def split_runs(state, sep=0):
    """1 = evento confirmado, 0 = no, -1 = incierto. Rachas maximas y censura."""
    idx=np.flatnonzero(state==1)
    if not len(idx): return []
    blocks=np.split(idx,np.flatnonzero(np.diff(idx)>1)+1)
    runs=[]
    for b in blocks:
        a,z=int(b[0]),int(b[-1])
        if runs and 0<a-runs[-1][1]-1<sep and np.all(state[runs[-1][1]+1:a]==0):
            runs[-1]=(runs[-1][0],z)
        else: runs.append((a,z))
    return [(a,z,a==0 or state[a-1]!=0 or z==len(state)-1 or state[z+1]!=0) for a,z in runs]


def save_table(out,name,rows):
    pd.DataFrame(rows).to_csv(out/'tablas'/f'{name}.tsv',sep='\t',index=False,float_format='%.12g')


def period_mask(name):
    if name=='desarrollo': return np.ones(len(GRID),bool)
    if name=='comun_11': return np.asarray(GRID>=COMMON)
    if name=='pre_E4': return np.asarray(GRID<pd.Timestamp('2020-04-19T00:00Z'))
    if name=='antes_E4': return np.asarray((GRID>=pd.Timestamp('2020-04-12T00:00Z'))&(GRID<pd.Timestamp('2020-04-19T00:00Z')))
    if name=='despues_E4': return np.asarray((GRID>=pd.Timestamp('2020-04-22T00:00Z'))&(GRID<pd.Timestamp('2020-04-29T00:00Z')))
    raise ValueError(name)


def analyze(out, data, meta):
    distributions=[]; monthly=[]; diurnal=[]; periods=[]; acf=[]; gran=[]; ratios=[]; local=[]; extent=[]; pair_rows=[]; ccf=[]; group_rows=[]; network=[]; phase={}; thresholds={}
    months=GRID.strftime('%Y-%m'); semester=np.where(GRID.month.isin([4,5,6,7,8,9]),'frio_abr_sep','calido_oct_mar'); hour=GRID.hour.to_numpy()
    for st, d in data.items():
        for v in FRACTIONS:
            vals=d[v].to_numpy(); valid=np.isfinite(vals)
            for p in ['desarrollo','comun_11']:
                mask=period_mask(p)
                distributions.append({'estacion':st,'fraccion':v,'periodo':p,'horas_calendario':int(mask.sum()),'horas_activas':int(((d.n_posiciones>0)&mask).sum()), **stats(vals[mask])})
            for m in np.unique(months):
                mask=months==m
                monthly.append({'estacion':st,'fraccion':v,'mes':m,'horas_calendario':int(mask.sum()),'horas_activas':int(((d.n_posiciones>0)&mask).sum()),**stats(vals[mask]),'n_c9':int(d.loc[mask,f'{v}_c9'].notna().sum()),'n_c12':int(d.loc[mask,f'{v}_c12'].notna().sum()),'p50_c9':quant(d.loc[mask,f'{v}_c9'],.5),'p50_c12':quant(d.loc[mask,f'{v}_c12'],.5)})
            for name in ['frio_abr_sep','calido_oct_mar','comun_11']:
                mask=(semester==name) if name!='comun_11' else period_mask(name)
                periods.append({'estacion':st,'fraccion':v,'periodo':name,**stats(vals[mask])})
                for h in range(24):
                    diurnal.append({'estacion':st,'fraccion':v,'periodo':name,'hora_utc':h,**stats(vals[mask&(hour==h)])})
            # mismo centrado robusto que §4.3.6; mediana convencional para anomalías
            med=pd.Series(vals).groupby([semester,hour]).transform('median').to_numpy()
            anomaly=vals-med; phase[st,v]=anomaly
            for lag in range(1,169):
                n,r=corr(vals[:-lag],vals[lag:]); na,ra=corr(anomaly[:-lag],anomaly[lag:]); assert n==na
                acf.append({'estacion':st,'fraccion':v,'lag_horas':lag,'n_pares':n,'acf_nivel':r,'acf_anomalia':ra})
            for p in [90,95]:
                th=quant(vals,p/100); thresholds[st,v,p]=th
                state=np.where(~valid,-1,np.where(vals>th,1,0))
                for sep in [0,6]:
                    for a,b,censored in split_runs(state,sep):
                        sub=vals[a:b+1]
                        local.append({'estacion':st,'fraccion':v,'percentil':p,'umbral':th,'separacion_horas':sep,'inicio_utc':GRID[a],'fin_exclusivo_utc':GRID[b]+pd.Timedelta('1h'),'duracion_h':b-a+1,'horas_superacion':int((state[a:b+1]==1).sum()),'censurada':censored,'max':float(np.nanmax(sub))})
        for name in list(np.unique(months))+['desarrollo','antes_E4','despues_E4']:
            mask=(months==name) if name[:4].isdigit() else period_mask(name)
            for f in ['fina','gruesa']:
                positives=d.loc[mask,f'{f}_positivos_n'].sum(); equals=d.loc[mask,f'{f}_iguales_n'].sum(); pair=d.loc[mask,f'{f}_pares_n'].sum()
                gran.append({'estacion':st,'periodo':name,'fraccion_diferencial':f,'pares_5min':int(pair),'pares_positivos_5min':int(positives),'igualdades_positivas_5min':int(equals),'pct_igualdad_positiva':100*equals/positives if positives else np.nan,'inversiones_5min':int(d.loc[mask,f'{f}_inversiones_n'].sum()),'tripletas_5min':int(d.loc[mask,'tripletas_n'].sum()),'triples_cero_5min':int(d.loc[mask,'triple_cero_n'].sum()),'tripletas_invertidas_5min':int(d.loc[mask,'tripletas_invertidas_n'].sum())})
                for prop in ['diff','ratio']:
                    ratios.append({'estacion':st,'periodo':name,'fraccion_diferencial':f,'magnitud':prop,**stats(d.loc[mask,f'{f}_{prop}'])})
    for v in FRACTIONS:
        for s,r in itertools.combinations(STATIONS,2):
            a,b=data[s][v].to_numpy(),data[r][v].to_numpy(); aa,bb=phase[s,v],phase[r,v]
            cls=' / '.join(sorted([meta.loc[s,'clase'],meta.loc[r,'clase']]))
            for p in ['desarrollo','comun_11','pre_E4']:
                mask=period_mask(p); n,pr=corr(a[mask],b[mask]); _,sr=corr(a[mask],b[mask],True); _,pa=corr(aa[mask],bb[mask]); _,sa=corr(aa[mask],bb[mask],True)
                pair_rows.append({'fraccion':v,'estacion_a':s,'estacion_b':r,'clases':cls,'distancia_km':distance(meta.loc[s],meta.loc[r]),'periodo':p,'n':n,'pearson_nivel':pr,'spearman_nivel':sr,'pearson_anomalia':pa,'spearman_anomalia':sa})
            for lag in range(-12 if r==11 else -6, (12 if r==11 else 6)+1):
                x,y=(aa[lag:],bb[:len(bb)-lag]) if lag>=0 else (aa[:len(aa)+lag],bb[-lag:]); n,c=corr(x,y)
                ccf.append({'fraccion':v,'estacion_a':s,'estacion_b':r,'clases':cls,'lag_horas':lag,'n_pares':n,'pearson_anomalia':c})
        for cohort,ids,p in [('nucleo_10',list(range(2,12)),'desarrollo'),('red_11',STATIONS,'comun_11')]:
            mask=period_mask(p); mat=np.column_stack([data[s][v].to_numpy() for s in ids]); all_valid=np.isfinite(mat).all(axis=1)&mask
            # Todos los grupos sobre exactamente las mismas horas, estación tiene peso igual dentro de tráfico.
            traff=[i for i,s in enumerate(ids) if meta.loc[s,'clase']=='Tráfico']
            traffic=np.median(mat[all_valid][:,traff],axis=1); urban=mat[all_valid,ids.index(9)]; rural=mat[all_valid,ids.index(11)]; subsem=semester[all_valid]
            for season in ['todo','frio_abr_sep','calido_oct_mar']:
                ok=np.ones(len(traffic),bool) if season=='todo' else subsem==season
                for label,x in [('trafico',traffic),('fondo_urbano',urban),('fondo_rural',rural),('rural_menos_trafico',rural-traffic),('urbano_menos_trafico',urban-traffic)]:
                    group_rows.append({'fraccion':v,'cohorte':cohort,'periodo':season,'grupo':label,**stats(x[ok])})
            for pctl in [90,95]:
                thr=np.array([thresholds[s,v,pctl] for s in ids]); num=np.isfinite(mat).sum(axis=1); high=np.isfinite(mat)&(mat>thr); n_high=high.sum(axis=1)
                # Umbral de extensión = dos estaciones (mínimo para coincidencia multisitio); ninguna imputación.
                # Fuera de periodo o con faltantes que podrían cambiar la condición, estado indeterminado.
                state=np.where(~mask,-1,np.where(n_high>=2,1,np.where(n_high+len(ids)-num<2,0,-1)))
                for i in np.flatnonzero(mask):
                    extent.append({'fraccion':v,'cohorte':cohort,'percentil':pctl,'inicio_utc':GRID[i],'estaciones_cohorte':len(ids),'n_validas':int(num[i]),'n_superan':int(n_high[i]),'estado_multisitio':int(state[i])})
                for a,b,censored in split_runs(state):
                    union=high[a:b+1].any(axis=0); involved=[s for s,x in zip(ids,union) if x]
                    max_dist=0.0
                    for ix,jx in itertools.combinations(range(len(ids)),2):
                        if np.any(high[a:b+1,ix]&high[a:b+1,jx]): max_dist=max(max_dist,distance(meta.loc[ids[ix]],meta.loc[ids[jx]]))
                    network.append({'fraccion':v,'cohorte':cohort,'percentil':pctl,'inicio_utc':GRID[a],'fin_exclusivo_utc':GRID[b]+pd.Timedelta('1h'),'duracion_h':b-a+1,'censurada':censored,'max_estaciones_simultaneas':int(n_high[a:b+1].max()),'estaciones_union':','.join(map(str,involved)),'n_estaciones_union':len(involved),'horas_con_toda_cohorte':int((num[a:b+1]==len(ids)).sum()),'distancia_max_simultanea_km':max_dist,'max_concentracion_estacion_hora':float(np.nanmax(mat[a:b+1]))})
    for name,rows in [('distribuciones',distributions),('mensual',monthly),('estacional',periods),('diurno',diurnal),('acf',acf),('granulometria_5min',gran),('granulometria_horaria',ratios),('rachas_locales',local),('extension_horaria',extent),('episodios_multisitio',network),('pares_espaciales',pair_rows),('ccf',ccf),('contrastes_grupos',group_rows),('umbrales',[{'estacion':s,'fraccion':v,'percentil':p,'umbral':x} for (s,v,p),x in thresholds.items()])]:
        save_table(out,name,rows)
    return pd.DataFrame(monthly),pd.DataFrame(distributions),pd.DataFrame(diurnal),pd.DataFrame(acf),pd.DataFrame(pair_rows),pd.DataFrame(gran),pd.DataFrame(extent),pd.DataFrame(network),pd.DataFrame(group_rows),pd.DataFrame(local)


def figures(out, frames, meta, only=None):
    import matplotlib.ticker as mticker
    from matplotlib.lines import Line2D

    monthly,dist,diurnal,acf,pairs,gran,extent,network,groups,local=frames
    selected=set(only) if only is not None else {'01','02','03','04','05','06','07','08'}
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
    def fmt_es(decimals=1, thousands=False):
        def _f(val, _pos):
            if abs(val) < 1e-12:
                val = 0.0
            if decimals == 0:
                s = f'{int(round(val)):,}'.replace(',', '.') if thousands else f'{int(round(val))}'
            else:
                s = f'{val:,.{decimals}f}' if thousands else f'{val:.{decimals}f}'
                if thousands:
                    s = s.replace(',', '_').replace('.', ',').replace('_', '.')
                else:
                    s = s.replace('.', ',')
            return s.replace('-', '−')
        return mticker.FuncFormatter(_f)
    def save(fig,name):
        fig.savefig(out/'figuras'/f'{name}.pdf',bbox_inches='tight'); fig.savefig(out/'figuras'/f'{name}.png',dpi=145,bbox_inches='tight'); plt.close(fig)
    labels=[f'{s} {meta.loc[s,"nombre_corto"]}' for s in STATIONS]
    palette={s:plt.get_cmap('tab20')((s-1)*2%20) for s in STATIONS}; palette[11]='#264D3C'; palette[9]='#AE6336'

    if '01' in selected:
        red11_path=out/'tablas'/'distribuciones_soporte_red_completo.tsv'
        if red11_path.exists():
            dist_red11=pd.read_csv(red11_path,sep='\t')
            dist_01=dist_red11[dist_red11.cohorte=='red_11']
        else:
            dist_01=dist[dist.periodo=='comun_11']
        fig,axs=plt.subplots(1,3,figsize=(13,6),sharey=True,sharex=True,layout='constrained')
        for ax,v in zip(axs,FRACTIONS):
            z=dist_01[dist_01.fraccion==v].set_index('estacion').loc[STATIONS]
            y=np.arange(11)
            for k,c in enumerate(['#366A93' if meta.loc[s,'clase']=='Tráfico' else '#AE6336' if s==9 else '#42846D' for s in STATIONS]):
                row=z.iloc[k]; ax.hlines(k,row.p5,row.p95,color=c,alpha=.65); ax.hlines(k,row.p25,row.p75,color=c,lw=5); ax.plot(row.p50,k,'o',markerfacecolor='white',markeredgecolor='#23313B',markeredgewidth=1,ms=5)
            ax.set_title(LABELS[v]); ax.set_xlabel('µg m⁻³'); ax.set_yticks(y,labels); ax.set_xlim(-1.5,70); ax.set_xticks([0,10,20,30,40,50,60,70]); ax.xaxis.set_major_formatter(fmt_es(0)); ax.grid(axis='x',alpha=.2); ax.invert_yaxis() if ax is axs[0] else None
        legend_handles=[
            Line2D([0],[0],color='#366A93',lw=5,label='Tráfico'),
            Line2D([0],[0],color='#AE6336',lw=5,label='Fondo urbano'),
            Line2D([0],[0],color='#42846D',lw=5,label='Fondo rural'),
        ]
        axs[0].legend(handles=legend_handles,loc='lower right',frameon=True,facecolor='white',framealpha=0.95,fontsize=8.6)
        fig.suptitle('Distribuciones horarias · ventana común ene.–abr. 2020 · 2.893 h\nP5–P95, intervalo intercuartílico y mediana'); save(fig,'01_distribuciones')

    if '02' in selected:
        fig,axs=plt.subplots(3,1,figsize=(13,10),sharex=True,layout='constrained')
        for ax,v in zip(axs,FRACTIONS):
            for st in STATIONS:
                z=monthly[(monthly.fraccion==v)&(monthly.estacion==st)]; ax.plot(pd.to_datetime(z.mes),z.p50,label=str(st),color=palette[st],lw=2 if st in (9,11) else .9,ls='--' if st==11 else '-')
            ax.set_ylabel(f'{LABELS[v]} (µg m⁻³)'); ax.grid(alpha=.2)
        axs[0].legend(title='Estación',ncol=11,fontsize=8); fig.suptitle('Medianas mensuales de la concentración horaria'); save(fig,'02_evolucion_mensual')

    if '03' in selected:
        season_titles={'frio_abr_sep':'frío · abr.–sep.','calido_oct_mar':'cálido · oct.–mar.'}
        row_ylims={'pm1':(0,25,[0,5,10,15,20,25]),'pm25':(0,31,[0,5,10,15,20,25,30]),'pm10':(0,40,[0,5,10,15,20,25,30,35,40])}
        fig,axs=plt.subplots(3,2,figsize=(12,9),sharex=True,sharey='row',layout='constrained')
        for k,v in enumerate(FRACTIONS):
            ylo,yhi,yticks=row_ylims[v]
            for j,season in enumerate(['frio_abr_sep','calido_oct_mar']):
                ax=axs[k,j]; z=diurnal[(diurnal.fraccion==v)&(diurnal.periodo==season)&(diurnal.estacion!=1)]
                for s in range(2,12):
                    q=z[z.estacion==s]; ax.plot(q.hora_utc,q.p50,color='#8299AD' if s not in (9,11) else '#AE6336' if s==9 else '#42846D',lw=.8 if s not in (9,11) else 2,alpha=.65 if s not in (9,11) else 1,label=({2:'Tráfico',9:'Fondo urbano',11:'Fondo rural'}.get(s)))
                ax.set_title(f'{LABELS[v]} · {season_titles[season]}')
                ax.set_ylim(ylo,yhi); ax.set_yticks(yticks); ax.yaxis.set_major_formatter(fmt_es(0))
                ax.set_xlim(-0.5,23.5); ax.set_xticks([0,3,6,9,12,15,18,21])
                if j==0: ax.set_ylabel('µg m⁻³')
                else: ax.tick_params(axis='y',labelleft=True)
                ax.grid(alpha=.2)
        axs[0,0].legend(fontsize=8.5,frameon=True,facecolor='white',framealpha=0.95); axs[-1,0].set_xlabel('Hora UTC (inicio)'); axs[-1,1].set_xlabel('Hora UTC (inicio)'); fig.suptitle('Ciclos horarios de las diez estaciones con archivos desde 2019 (núcleo 2–11)'); save(fig,'03_ciclos_diurnos')

    if '04' in selected:
        fig,axs=plt.subplots(3,1,figsize=(11,9),sharex=True,sharey=True,layout='constrained')
        for ax,v in zip(axs,FRACTIONS):
            z=acf[(acf.fraccion==v)&(acf.estacion!=1)]
            for prop,color,lbl in [('acf_nivel','#236F91','Nivel (mediana e IQR)'),('acf_anomalia','#D27A36','Anomalía (mediana e IQR)')]:
                a=z.groupby('lag_horas')[prop].agg(['median',lambda x:x.quantile(.25),lambda x:x.quantile(.75)]); ax.plot(a.index,a['median'],color=color,label=lbl); ax.fill_between(a.index,a.iloc[:,1],a.iloc[:,2],color=color,alpha=.14)
            ax.axhline(0,color='0.5',lw=.8); ax.set_title(LABELS[v]); ax.set_ylabel('Pearson'); ax.yaxis.set_major_formatter(fmt_es(1)); ax.set_xlim(0,170); ax.set_xticks([0,24,48,72,96,120,144,168]); ax.grid(alpha=.2)
        axs[0].legend(frameon=True,facecolor='white',framealpha=0.95); axs[-1].set_xlabel('Desfase (h)'); fig.suptitle('Autocorrelación por pares observados en tiempo físico · núcleo 2–11 (10 estaciones)\nLínea: mediana entre estaciones · banda sombreada: rango intercuartílico (IQR)'); save(fig,'04_dependencia_temporal')

    if '05' in selected:
        fig,axs=plt.subplots(1,3,figsize=(14,5),layout='constrained')
        for ax,v in zip(axs,FRACTIONS):
            mat=np.eye(11); z=pairs[(pairs.fraccion==v)&(pairs.periodo=='comun_11')]
            for row in z.itertuples(): mat[row.estacion_a-1,row.estacion_b-1]=mat[row.estacion_b-1,row.estacion_a-1]=row.spearman_anomalia
            im=ax.imshow(mat,vmin=0.3,vmax=1.0,cmap='YlGnBu'); ax.set_xticks(range(11),STATIONS); ax.set_yticks(range(11),STATIONS); ax.set_title(LABELS[v]); ax.set_xlabel('Estación')
        axs[0].set_ylabel('Estación')
        cbar=fig.colorbar(im,ax=axs,label='Correlación de Spearman (anomalías)',ticks=[0.3,0.4,0.5,0.6,0.7,0.8,0.9,1.0])
        cbar.ax.yaxis.set_major_formatter(fmt_es(1))
        fig.suptitle('Coherencia espacial de anomalías · ventana común de 2020'); save(fig,'05_dependencia_espacial')

    if '06' in selected:
        month_ticks=pd.to_datetime(['2019-04','2019-06','2019-08','2019-10','2019-12','2020-02','2020-04'])
        fig,axs=plt.subplots(2,1,figsize=(12,7),sharex=True,layout='constrained')
        for ax,f in zip(axs,['fina','gruesa']):
            z=gran[(gran.fraccion_diferencial==f)&(gran.periodo.str.match(r'^\d{4}-\d{2}$'))]
            for st in STATIONS:
                q=z[z.estacion==st]; ax.plot(pd.to_datetime(q.periodo),q.pct_igualdad_positiva,label=str(st),color=palette[st],lw=2 if st==4 else .9,ls='--' if st==11 else '-')
            ax.set_ylabel('% sobre pares positivos'); ax.yaxis.set_major_formatter(fmt_es(1)); ax.set_title('PM₁ = PM₂,₅' if f=='fina' else 'PM₂,₅ = PM₁₀'); ax.grid(alpha=.2)
        axs[-1].set_xticks(month_ticks); axs[-1].set_xticklabels([d.strftime('%Y-%m') for d in month_ticks])
        axs[0].legend(title='Estación',ncol=11,fontsize=8); fig.suptitle('Estabilidad de la separación granulométrica · observaciones simultáneas 5 min'); save(fig,'06_estabilidad_granulometrica')

    if '07' in selected:
        fig,axs=plt.subplots(3,1,figsize=(13,8),sharex=True,layout='constrained')
        for ax,v in zip(axs,FRACTIONS):
            z=extent[(extent.fraccion==v)&(extent.cohorte=='nucleo_10')&(extent.percentil==90)].copy(); dates=pd.to_datetime(z.inicio_utc,utc=True); ax.plot(dates,z.n_superan,color=COLORS[v],lw=.55,label='Estaciones sobre P90 propio'); ax.fill_between(dates,z.n_validas,10,color='0.6',alpha=.25,label='Estaciones sin hora elegible'); ax.set_ylim(0,10.5); ax.set_ylabel('Estaciones'); ax.set_title(LABELS[v]); ax.grid(alpha=.2)
        axs[0].legend(ncol=2,fontsize=8); fig.suptitle('Extensión observada de concentraciones elevadas · núcleo de 10 estaciones'); save(fig,'07_extension_episodios')

    if '08' in selected:
        fig,axs=plt.subplots(1,3,figsize=(13.2,4.6),sharey=True,sharex=True,layout='constrained')
        z=network[(network.cohorte=='nucleo_10')&(network.percentil==90)&(~network.censurada)]
        cells=z.groupby(['fraccion','duracion_h','max_estaciones_simultaneas']).max_concentracion_estacion_hora.agg(['size','median']).reset_index()
        norm=matplotlib.colors.LogNorm(vmin=cells['median'].min(),vmax=cells['median'].max())
        for ax,v in zip(axs,FRACTIONS):
            a=cells[cells.fraccion==v]; scatter=ax.scatter(a.duracion_h,a.max_estaciones_simultaneas,s=10+9*np.sqrt(a['size']),c=a['median'],norm=norm,cmap='viridis',alpha=.85,edgecolors='none')
            ax.set_title(LABELS[v]); ax.set_xlabel('Duración (h)'); ax.grid(alpha=.2); ax.set_xscale('log')
            ax.set_xlim(0.85,36); ax.set_xticks([1,2,5,10,20,30]); ax.xaxis.set_major_formatter(fmt_es(0)); ax.xaxis.set_minor_formatter(mticker.NullFormatter())
            ax.set_yticks([2,3,4,5,6,7,8,9,10])
        size_handles=[
            axs[1].scatter([],[],s=10+9*np.sqrt(n),color='#555555',alpha=0.78,edgecolors='none',label=f'n = {n}')
            for n in (1,5,20,100)
        ]
        axs[1].legend(handles=size_handles,title='Frecuencia',loc='lower right',frameon=True,facecolor='white',framealpha=0.95,fontsize=8.2,title_fontsize=8.5,labelspacing=0.65,borderpad=0.5)
        cbar=fig.colorbar(scatter,ax=axs,label='Mediana del máximo (µg m⁻³)',ticks=[30,100,300,1000,2500])
        cbar.ax.yaxis.set_major_formatter(fmt_es(0,thousands=True))
        cbar.ax.minorticks_off()
        axs[0].set_ylabel('Máximo de estaciones simultáneas'); fig.suptitle('Duración, extensión e intensidad de episodios multisitio verificados · núcleo 2–11 (10 estaciones), P90 local'); save(fig,'08_intensidad_persistencia_multisitio')


def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--input',type=Path,required=True); parser.add_argument('--metadata',type=Path,required=True); parser.add_argument('--output',type=Path,required=True); parser.add_argument('--previous',type=Path,required=True); args=parser.parse_args()
    out=args.output; out.mkdir(parents=True,exist_ok=False); (out/'tablas').mkdir(); (out/'figuras').mkdir()
    meta=pd.read_csv(args.metadata,sep='\t').set_index('id'); assert meta.clase.value_counts().to_dict()=={'Tráfico':9,'Fondo urbano':1,'Fondo rural':1}
    data={}; sources=[]
    for st in STATIONS:
        data[st],source=read_station(args.input,st); sources.append(source)
    hourly=pd.concat(data.values()).reset_index(); hourly['fin_utc']=hourly.inicio_utc+pd.Timedelta('1h')
    assert hourly.inicio_utc.min()==START and hourly.fin_utc.max()==END and not hourly.duplicated(['estacion','inicio_utc']).any()
    counts={v:int(hourly[v].notna().sum()) for v in FRACTIONS}
    assert counts['pm25']==96423 and int(hourly.loc[hourly.estacion==1,'pm25'].notna().sum())==2900
    hourly.to_parquet(out/'horario_desarrollo_2A.parquet',index=False,compression='zstd')
    frames=analyze(out,data,meta); figures(out,frames,meta)
    # Comparacion con resultados anteriores ya publicados del mismo soporte (sin leer archivos reservados).
    prev=pd.read_csv(args.previous/'tablas/acf_niveles_y_anomalias.tsv',sep='\t'); prev.estacion=prev.estacion.str.replace('Estacion','').astype(int)
    new=frames[3].query("fraccion=='pm25'").merge(prev,on=['estacion','lag_horas'],suffixes=('_nuevo','_previo'),validate='one_to_one')
    assert len(new)==len(prev)==1848
    assert (new.n_pares_nuevo==new.n_pares_previo).all()
    acf_error=max(float(np.nanmax(np.abs(new[f'{c}_nuevo']-new[f'{c}_previo']))) for c in ['acf_nivel','acf_anomalia']); assert acf_error<1e-10
    prevq=pd.read_csv(args.previous/'tablas/umbrales_y_rachas_excedencia.tsv',sep='\t').query("tipo_umbral=='relativo_primario' and tau_sep_horas==0"); prevq.estacion=prevq.estacion.str.replace('Estacion','').astype(int); prevq['percentil']=prevq.nombre_umbral.str.extract(r'(\d+)').astype(int)
    th=pd.read_csv(out/'tablas/umbrales.tsv',sep='\t').query("fraccion=='pm25'").merge(prevq,on=['estacion','percentil']); assert len(th)==22 and np.allclose(th.umbral,th.valor_umbral_ug_m3,atol=1e-10,rtol=1e-10)
    manifest={'inicio_inclusivo':str(START),'fin_exclusivo':str(END),'lectura':'Arrow: utc >= inicio y utc < fin, aplicada a D antes de materializar; reticula horaria UTC; sin lectura analitica de reserva','fracciones':FRACTIONS,'horas_calendario_por_estacion':len(GRID),'conteos_cubre6':counts,'insumos_filtrados':sources,'metadata_sha256':sha(args.metadata),'manifiesto_previo_sha256':sha(args.previous/'MANIFIESTO.json'),'cotejo_pm25':{'n_acf':len(new),'error_max_abs_acf':acf_error,'umbrales_coincidentes':len(th)},'versiones':{'python':platform.python_version(),'numpy':np.__version__,'pandas':pd.__version__,'matplotlib':matplotlib.__version__},'definicion_episodio':'dos o mas estaciones con c>percentil local de desarrollo; horas contiguas; estado incierto si faltantes pueden cambiar condición; censura en bordes o vecindad incierta; núcleo 2–11 y red 1–11 desde 2020-01-01 03 UTC; sensibilidad P95','nota_huella':'huella de filas filtradas basada en hash_pandas_object de la version registrada, no hash de Parquet completo'}
    (out/'MANIFIESTO.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n'); print(json.dumps({'conteos':counts,'acf_error':acf_error,'umbrales':len(th)},ensure_ascii=False))

if __name__=='__main__': main()
