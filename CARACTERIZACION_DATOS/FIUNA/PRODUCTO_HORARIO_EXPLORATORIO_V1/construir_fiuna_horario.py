"""Producto exploratorio sobre FIUNA v1. No modifica las lecturas de entrada."""
import argparse, hashlib, json, platform, warnings
from pathlib import Path
import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

FIELDS = ['pm1','pm25','pm10','temp','hum','pres','bat']
START = pd.Timestamp('2019-01-01',tz='UTC')
END = pd.Timestamp('2022-01-01',tz='UTC')
STOP = END + pd.Timedelta(hours=3)
TIMES = pd.date_range(START,STOP,freq='h',inclusive='left')
N = len(TIMES)
W = 1 << np.arange(12,dtype=np.uint16)
# Lookup de máscaras: continuidad interna exacta, incluidos huecos en bordes.
BITS = (np.arange(4096)[:,None] & W) != 0
COUNT = BITS.sum(axis=1)
FIRST = np.where(COUNT>0,BITS.argmax(axis=1),-1)
LAST = np.where(COUNT>0,11-BITS[:,::-1].argmax(axis=1),-1)
def longest(row):
    runs=np.diff(np.r_[False,row,False].astype(int)); starts=np.where(runs==1)[0]; ends=np.where(runs==-1)[0]
    return int(max(ends-starts,default=0))
RUN=np.array([longest(row) for row in BITS],dtype=np.uint8)

def masks(a): return (a.astype(np.uint16)*W).sum(axis=1).astype(np.uint16)
def add_support(frame,prefix,mask):
    n=COUNT[mask]
    frame[prefix+'mascara_5min']=mask
    frame[prefix+'n']=n.astype(np.uint8)
    frame[prefix+'primer_min']=np.where(n>0,FIRST[mask]*5,np.nan)
    frame[prefix+'ultimo_min']=np.where(n>0,LAST[mask]*5,np.nan)
    frame[prefix+'extension_min']=np.where(n>0,(LAST[mask]-FIRST[mask])*5,np.nan)
    frame[prefix+'racha_valida_max']=RUN[mask]
    frame[prefix+'racha_ausente_max']=RUN[4095-mask]
    for k in (6,9,12): frame[prefix+f'cubre_{k}']=n>=k

def place(index,values,fill=np.nan):
    row=np.full(N*12,fill,dtype=np.asarray(values).dtype if not pd.isna(fill) else float)
    row[index]=values
    return row.reshape(N,12)

def produce(root,station,sources):
    b=pq.read_table(root/'B'/f'{station}.parquet').to_pandas()
    d=pq.read_table(root/'D'/f'{station}.parquet').to_pandas()
    # Verificar equivalencia de claves y tiempos entre los dos productos de v1.
    observed=d[d.hay_observacion]
    assert np.array_equal(observed.fila_uid.astype('int64'),b.fila_uid)
    assert np.array_equal(observed.utc.astype('int64'),b.utc_asignada.astype('int64'))
    idx=((d.utc.astype('int64').to_numpy()-START.value)//300_000_000_000).astype(int)
    assert idx.min()>=0 and idx.max()<N*12 and np.all(np.diff(idx)==1)
    assert d.hay_observacion.sum()==len(b)
    bidx=idx[d.hay_observacion.to_numpy()]
    obs=place(bidx,np.ones(len(b),bool),False); exposure=place(idx,np.ones(len(d),bool),False)
    frame={'estacion':station,'inicio_utc':TIMES,'fin_utc':TIMES+pd.Timedelta(hours=1),'cola_utc_2022':TIMES>=END,'n_posiciones_intervalo_v1':exposure.sum(axis=1).astype('uint8')}
    add_support(frame,'registro_',masks(obs))
    frame['estado_intervalo']=np.select([exposure.sum(axis=1)==0,exposure.sum(axis=1)<12],['fuera_intervalo','borde_intervalo'],default='dentro_intervalo')
    uid=place(bidx,b.fila_uid.to_numpy(dtype=np.int64),0)
    frame['uids_slots_5min']=[row[row!=0].tolist() for row in uid]
    # Provenir de A preserva decisiones de reloj y copias vinculadas.
    blocks=[]; linked=[]
    for sid in sources.loc[sources.identificador.str.startswith(station+'_'),'fuente_id']:
        a=pq.read_table(root/'A'/f'filas_{sid:02d}.parquet',columns=['fila_uid','destino','representante_uid','bloque_compensatorio','utc_menos_reloj_min','grupo_racha','pm10_normalizado']).to_pandas()
        linked.append(a[a.destino=='B_vinculada'].representante_uid.astype('int64'))
        blocks.append(a[a.destino=='B'])
    meta=pd.concat(blocks).set_index('fila_uid').loc[b.fila_uid]
    copies=pd.concat(linked).value_counts().reindex(b.fila_uid,fill_value=0).to_numpy(dtype=np.int16)
    for key,flag in [('compensacion_horaria',meta.bloque_compensatorio.notna()),('dos_anclas',meta.grupo_racha.notna()),('pm10_normalizado',meta.pm10_normalizado)]:
        mat=place(bidx,flag.to_numpy(dtype=bool),False); frame[key+'_mascara_5min']=masks(mat); frame[key+'_n']=mat.sum(axis=1)
    frame['copias_vinculadas_n']=place(bidx,copies,0).sum(axis=1)
    matrix={}
    for v in FIELDS:
        values=np.array([float(x) if x is not None else np.nan for x in d[v]],float)
        x=place(idx,values); valid=np.isfinite(x); matrix[v]=x
        pref=v+'_'; add_support(frame,pref,masks(valid))
        n=valid.sum(axis=1); mean=np.divide(np.nansum(x,axis=1),n,out=np.full(N,np.nan),where=n>0)
        frame[pref+'media_observada']=mean
        for k in (6,9,12): frame[pref+f'media_c{k}']=np.where(n>=k,mean,np.nan)
        frame[pref+'ceros_n']=(x==0).sum(axis=1); frame[pref+'negativos_n']=(x<0).sum(axis=1)
        with warnings.catch_warnings():
            warnings.simplefilter('ignore',RuntimeWarning)
            frame[pref+'min']=np.nanmin(x,axis=1); frame[pref+'max']=np.nanmax(x,axis=1)
        assert n.sum()==d[v].notna().sum()
    p1,p25,p10=(matrix[v] for v in FIELDS[:3]); hr=matrix['hum']
    trip=np.isfinite(p1)&np.isfinite(p25)&np.isfinite(p10)
    frame['tripletas_n']=trip.sum(axis=1); frame['triples_ceros_n']=((p1==0)&(p25==0)&(p10==0)).sum(axis=1)
    frame['tripletas_invertidas_n']=(trip&((p1>p25)|(p25>p10))).sum(axis=1)
    for label,low,high in [('fina',p1,p25),('gruesa',p25,p10)]:
        pos=(low>0)&(high>0); frame[label+'_pares_positivos_n']=pos.sum(axis=1); frame[label+'_igualdades_positivas_n']=(pos&(low==high)).sum(axis=1)
        frame[label+'_pares_n']=(np.isfinite(low)&np.isfinite(high)).sum(axis=1); frame[label+'_inversiones_n']=(low>high).sum(axis=1)
    frame['pm25_hr_pares_n']=(np.isfinite(p25)&np.isfinite(hr)).sum(axis=1)
    frame['pm25_hr_mayor80_n']=(np.isfinite(p25)&(hr>80)).sum(axis=1)
    result=pd.DataFrame(frame)
    assert result.registro_n.sum()==len(b) and result.n_posiciones_intervalo_v1.sum()==len(d)
    return result

def summaries(df,kind):
    core=df[~df.cola_utc_2022].copy(); core['periodo']=core.inicio_utc.dt.strftime('%Y-%m' if kind=='mes' else '%Y')
    rows=[]
    for period,g in core.groupby('periodo',sort=True):
        for v in ['registro',*FIELDS]:
            p=v+'_'; n=g[p+'n']; active=g.n_posiciones_intervalo_v1>0; full=g.n_posiciones_intervalo_v1==12
            row={'estacion':g.estacion.iloc[0],'periodo':period,'variable':v,'horas_calendario':len(g),'horas_intervalo':int(active.sum()),'horas_intervalo_completo':int(full.sum()),'posiciones_intervalo':int(g.n_posiciones_intervalo_v1.sum()),'observaciones_validas':int(n.sum()),'horas_con_valor':int((n>0).sum()),'horas_sin_valor_en_intervalo':int((active&(n==0)).sum())}
            for k in (6,9,12):
                ok=g[p+f'cubre_{k}']; row[f'horas_c{k}']=int(ok.sum()); row[f'pct_calendario_c{k}']=100*ok.mean(); row[f'pct_intervalo_c{k}']=100*ok.sum()/active.sum() if active.any() else np.nan
                row[f'racha_horas_c{k}']=longest(ok.to_numpy())
                if v!='registro':
                    vals=g.loc[ok,p+'media_observada']; row.update({f'p{q}_c{k}':vals.quantile(q/100) for q in (5,25,50,75,95)}); row[f'max_c{k}']=vals.max()
            row['horas_c6_extension30']=int(((n>=6)&(g[p+'extension_min']>=30)).sum())
            if v!='registro': row.update(ceros=int(g[p+'ceros_n'].sum()),negativos=int(g[p+'negativos_n'].sum()))
            rows.append(row)
    return rows

def plot(st,monthly,prior,figdir):
    m=monthly[(monthly.estacion==st)&(monthly.variable=='pm25')]; x=pd.to_datetime(m.periodo)
    raw,hr,day=prior; a=raw[(raw.estacion==st)&(raw.variable=='PM25')].copy(); a['fecha']=pd.to_datetime(a.mes)
    h=hr[(hr.estacion==st)&(hr.variable=='PM25')].copy(); h['fecha']=pd.to_datetime(h.mes)
    z=day[day.estacion==int(st.removeprefix('Estacion'))].copy(); z['fecha']=pd.to_datetime(z.fecha)
    colors=['#167D9A','#5C6BAA','#CB7950']; fig,ax=plt.subplots(5,1,figsize=(12,11),sharex=True,layout='constrained')
    for k,c in zip((6,9,12),colors):
        ax[0].plot(x,m[f'pct_calendario_c{k}'],marker='.',ms=3,color=c,label=f'≥{k} / 12'); ax[1].plot(x,m[f'p50_c{k}'],color=c,label=f'≥{k}')
    ax[0].set_ylabel('Horas del mes (%)'); ax[0].set_ylim(-3,103); ax[0].legend(ncol=3,loc='lower right'); ax[0].set_title('Cobertura horaria UTC · FIUNA v1')
    ax[1].fill_between(x,m.p5_c6,m.p95_c6,color=colors[0],alpha=.12,label='P5–P95, ≥6'); ax[1].set_ylabel('PM₂,₅ (µg/m³)'); ax[1].set_yscale('symlog',linthresh=0.1); ax[1].set_title('Distribución mensual de medias horarias UTC'); ax[1].legend(ncol=4,fontsize=8)
    ax[2].plot(a.fecha,a.p50,label='P50',color='#146B6E'); ax[2].plot(a.fecha,a.p95,label='P95',color='#D49C29'); ax[2].plot(a.fecha,a.maximo,label='Máximo',color='#843E58',lw=.9); ax[2].set_yscale('symlog',linthresh=.1); ax[2].set_ylabel('PM₂,₅ (µg/m³)'); ax[2].set_title('Estudio histórico · niveles y extremos (marcas originales)'); ax[2].legend(ncol=3,fontsize=8)
    ax[3].plot(z.fecha,z.D10_iguales_pct_entre_positivas.where(z.D10_ambas_positivas>=30),color='#9471B6',lw=.75,label='Igualdad PM₂,₅ = PM₁₀, pares positivos'); ax[3].plot(z.fecha,z.triples_ceros_pct.where(z.tripletas>=30),color='#CB7950',lw=.75,label='Ceros triples'); ax[3].set_ylim(-3,103); ax[3].set_ylabel('Frecuencia (%)'); ax[3].set_title('Estudio histórico · diagnóstico diario (marcas originales, ≥30 pares o tripletas)'); ax[3].legend(fontsize=8,loc='upper left')
    for name,g in h.groupby('estrato'):
        ax[4].plot(g.fecha,g.p50,label=name.replace('HR_hasta_80','HR ≤80 %').replace('HR_mayor_80','HR >80 %').replace('HR_no_disponible','Sin HR'),marker='.',ms=3)
    ax[4].set_yscale('symlog',linthresh=.1); ax[4].set_ylabel('PM₂,₅ (µg/m³)'); ax[4].set_title('Estudio histórico · mediana según humedad concurrente');
    if len(h): ax[4].legend(fontsize=8,ncol=3)
    for axy in ax:
        axy.grid(axis='y',alpha=.22); axy.spines[['top','right']].set_visible(False); axy.axvline(pd.Timestamp('2021-01-01'),color='#999999',ls=':',lw=.8)
        axy.set_xlim(pd.Timestamp('2019-01-01'),pd.Timestamp('2022-01-01'))
    ax[-1].xaxis.set_major_locator(mdates.MonthLocator(interval=3)); ax[-1].xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m')); plt.setp(ax[-1].get_xticklabels(),rotation=35,ha='right')
    fig.suptitle(f'{st} | FIUNA 2019–2021 · cobertura y cambios longitudinales',fontsize=15); fig.savefig(figdir/f'{st}.png',dpi=155); plt.close(fig)

def main():
    p=argparse.ArgumentParser(); p.add_argument('root',type=Path); p.add_argument('codex',type=Path); p.add_argument('out',type=Path); args=p.parse_args()
    root,codex,out=args.root,args.codex,args.out; out.mkdir(parents=True,exist_ok=False)
    for name in ('horario','tablas','figuras'): (out/name).mkdir()
    sources=pq.read_table(root/'A/fuentes.parquet').to_pandas(); monthly=[]; annual=[]; totals=[]
    for s in range(1,12):
        st=f'Estacion{s}'; df=produce(root,st,sources); df.to_parquet(out/'horario'/f'{st}.parquet',index=False,compression='zstd')
        monthly.extend(summaries(df,'mes')); annual.extend(summaries(df,'anio'))
        totals.append({'estacion':st,'horas_calendario':int((~df.cola_utc_2022).sum()),'observaciones_total':int(df.registro_n.sum()),'observaciones_cola':int(df.loc[df.cola_utc_2022,'registro_n'].sum()),'posiciones_v1':int(df.n_posiciones_intervalo_v1.sum()),'copias_vinculadas':int(df.copias_vinculadas_n.sum()),'dos_anclas':int(df.dos_anclas_n.sum()),'pm10_normalizado':int(df.pm10_normalizado_n.sum())}); print(st,'OK',flush=True)
    m=pd.DataFrame(monthly); a=pd.DataFrame(annual); t=pd.DataFrame(totals)
    assert t.observaciones_total.sum()==2897064 and t.posiciones_v1.sum()==3090138 and t.copias_vinculadas.sum()==1620 and t.dos_anclas.sum()==33
    m.to_csv(out/'tablas/cobertura_y_niveles_mensuales.tsv',sep='\t',index=False); a.to_csv(out/'tablas/cobertura_y_niveles_anuales.tsv',sep='\t',index=False); t.to_csv(out/'tablas/balance_estaciones.tsv',sep='\t',index=False)
    for st in t.estacion: m[m.estacion==st].to_csv(out/'tablas'/f'{st}_mensual.tsv',sep='\t',index=False)
    old=codex/'ESTABILIDAD_INSTRUMENTAL_RAW/tablas'; gp=codex/'TRANSICIONES_GRANULOMETRICAS_RAW/tablas'; prior=(pd.read_csv(old/'concentraciones_mensuales.tsv',sep='\t'),pd.read_csv(old/'estratos_hr.tsv',sep='\t'),pd.read_csv(gp/'diario.tsv',sep='\t'))
    for st in t.estacion: plot(st,m,prior,out/'figuras')
    (out/'MANIFIESTO.json').write_text(json.dumps({'origen':str(root),'python':platform.python_version(),'pandas':pd.__version__,'numpy':np.__version__,'pyarrow':pa.__version__,'periodo_utc':['2019-01-01','2022-01-01'],'cola_hasta_exclusiva':str(STOP),'estaciones':11,'filas':N*11,'criterios':[6,9,12],'agregacion':'media aritmetica de valores finitos originales asignados','fuentes_figuras_historicas':[str(old/'concentraciones_mensuales.tsv'),str(old/'estratos_hr.tsv'),str(gp/'diario.tsv')]},indent=2)+'\n')
if __name__=='__main__': main()
