"""Sensibilidad de la media horaria ante máscaras de ausencia observadas en 2020."""
import argparse, hashlib, json, platform
from pathlib import Path
import numpy as np
import pandas as pd
import pyarrow as pa
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BITS = 1 << np.arange(12)
PATTERNS = {int(BITS[((np.arange(12)+phase)%10)<6].sum()) for phase in range(10)}
DEVELOP = [('desarrollo_2019', '2019-01-01','2020-01-01'),('desarrollo_2020','2020-01-16','2020-05-01')]

def wquant(v,w,q):
    ix=np.argsort(v,kind='stable'); x=v[ix]; cw=np.cumsum(w[ix]); return float(x[np.searchsorted(cw,q*cw[-1],side='left')])

def metrics(g):
    e=g.error.to_numpy(); w=g.peso.to_numpy(); y=g.media_completa.to_numpy(); ab=np.abs(e)
    return dict(combinaciones=len(g),horas_completas=g[['estacion','inicio_utc']].drop_duplicates().shape[0],masa_pesos=w.sum(),media_completa=np.average(y,weights=w),sesgo=np.average(e,weights=w),mae=np.average(ab,weights=w),rmse=np.sqrt(np.average(e**2,weights=w)),p50_error_abs=wquant(ab,w,.5),p95_error_abs=wquant(ab,w,.95),p99_error_abs=wquant(ab,w,.99),max_error_abs=ab.max(),mae_rel_media_pct=100*np.average(ab,weights=w)/np.average(y,weights=w) if np.average(y,weights=w)>0 else np.nan)

def groupmetrics(df,keys):
    rows=[]
    for key,g in df.groupby(keys,sort=True,observed=True):
        if not isinstance(key,tuple): key=(key,)
        rows.append(dict(zip(keys,key),**metrics(g)))
    return pd.DataFrame(rows)

def digest(path):
    with path.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()

def main():
    p=argparse.ArgumentParser(); p.add_argument('base',type=Path); p.add_argument('out',type=Path); a=p.parse_args(); out=a.out; out.mkdir(parents=True,exist_ok=False); (out/'detalles').mkdir(); (out/'figuras').mkdir()
    hroot=a.base/'fiuna_horario_exploratorio_v1/horario'; droot=a.base/'fiuna_intermedio_propio_v1/D'; inventory=[]; thresholds=[]; main_frames=[]; full_summaries=[]; full_groups=[]; full_detail=[]; season_rows=[]; weights_rows=[]; phase_runs=[]; manifest={}
    for i in range(1,12):
        st=f'Estacion{i}'; hp=hroot/f'{st}.parquet'; dp=droot/f'{st}.parquet'; manifest[str(hp)]=digest(hp); manifest[str(dp)]=digest(dp)
        # From the hourly product, read only timestamp, observation masks and support; no held-out concentrations.
        h=pd.read_parquet(hp,columns=['inicio_utc','n_posiciones_intervalo_v1','pm25_n','pm25_mascara_5min','registro_mascara_5min']); h['estacion']=st
        year=h[(h.inicio_utc.dt.year==2020)&(h.n_posiciones_intervalo_v1==12)].copy(); year['mes']=year.inicio_utc.dt.month
        assert np.array_equal(year.pm25_n,year.pm25_mascara_5min.map(lambda x:int(x).bit_count()))
        for (mes,mask),g in year.groupby(['mes','pm25_mascara_5min']):
            n=int(mask).bit_count(); slots=np.where(BITS&int(mask))[0]; span=5*(slots[-1]-slots[0]) if n else np.nan
            inventory.append({'estacion':st,'mes':int(mes),'mascara':int(mask),'minutos_presentes':','.join(str(5*j) for j in slots),'n':n,'extension_min':span,'periodico_50min':int(mask) in PATTERNS,'horas':len(g),'mascara_registro_igual':int((g.pm25_mascara_5min==g.registro_mascara_5min).sum())})
        summer=year[year.mes.isin([7,8,9])]; core=summer[summer.pm25_mascara_5min.isin(PATTERNS)]; counts=core.pm25_mascara_5min.value_counts().sort_index(); allcounts=year[year.pm25_n.between(1,11)].pm25_mascara_5min.value_counts().sort_index()
        # Consecutive starts of four-slot gaps, strictly inside July–September.
        bitseries=((summer.registro_mascara_5min.to_numpy()[:,None]&BITS)!=0).ravel(); assert len(summer)==len(pd.date_range('2020-07-01','2020-10-01',freq='h',inclusive='left',tz='UTC'))
        absence=~bitseries; ch=np.diff(np.r_[False,absence,False].astype(int)); starts=np.flatnonzero(ch==1); ends=np.flatnonzero(ch==-1); starts4=starts[(ends-starts)==4]; gaps=np.diff(starts4)*5
        phase_runs.append({'estacion':st,'huecos_4_posiciones':len(starts4),'pares_inicios':len(gaps),'pares_50min':int((gaps==50).sum()),'horas_JAS':len(summer),'horas_patron':len(core),'mascaras_patron':len(counts)})
        # Restrict concentration reads at the parquet filter itself to development windows.
        ds=[]
        for name,start,stop in DEVELOP:
            d=pd.read_parquet(dp,columns=['utc','pm25'],filters=[('utc','>=',pd.Timestamp(start,tz='UTC')),('utc','<',pd.Timestamp(stop,tz='UTC'))]); d['periodo']=name; ds.append(d)
        d=pd.concat(ds,ignore_index=True); d['hora']=d.utc.dt.floor('h'); d['slot']=d.utc.dt.minute//5; d['pm25']=d.pm25.astype(float)
        pivot=d.pivot(index=['periodo','hora'],columns='slot',values='pm25').reindex(columns=range(12)); pivot=pivot.dropna(); vals=pivot.to_numpy(); assert np.isfinite(vals).all()
        pos=pivot.index.get_level_values('hora'); assert (pos<pd.Timestamp('2020-05-01',tz='UTC')).all()
        ref=vals.mean(axis=1); step=np.max(np.abs(np.diff(vals,axis=1)),axis=1); span=np.ptp(vals,axis=1); net=vals[:,-1]-vals[:,0]; q25,q75=np.quantile(step,[.25,.75]); assert q25<q75
        reg=np.select([step<=q25,step>=q75],['estable','cambio_rapido'],default='intermedio'); direction=np.select([net>0,net<0],['ascendente','descendente'],default='sin_cambio_neto')
        thresholds.append({'estacion':st,'horas_completas':len(vals),'horas_2019':int((pivot.index.get_level_values('periodo')=='desarrollo_2019').sum()),'horas_2020':int((pivot.index.get_level_values('periodo')=='desarrollo_2020').sum()),'q25_max_delta5min':q25,'q75_max_delta5min':q75,'estable':int((reg=='estable').sum()),'intermedio':int((reg=='intermedio').sum()),'cambio_rapido':int((reg=='cambio_rapido').sum())})
        # Check means on the frozen hourly product, but only in development periods.
        for name,start,stop in DEVELOP:
            sub=pd.read_parquet(hp,columns=['inicio_utc','pm25_n','pm25_media_c12'],filters=[('inicio_utc','>=',pd.Timestamp(start,tz='UTC')),('inicio_utc','<',pd.Timestamp(stop,tz='UTC'))]).set_index('inicio_utc'); mask=pivot.index.get_level_values('periodo')==name; assert np.array_equal(sub.loc[pos[mask],'pm25_n'],np.full(mask.sum(),12)); assert np.allclose(sub.loc[pos[mask],'pm25_media_c12'],ref[mask],atol=1e-12)
        common=pd.DataFrame({'estacion':st,'inicio_utc':pos,'periodo':pivot.index.get_level_values('periodo'),'regimen':reg,'direccion_neta':direction,'max_delta5min':step,'rango':span,'cambio_neto':net,'media_completa':ref})
        def replay(mask_counts):
            result=[]
            for mask,freq in mask_counts.items():
                chosen=(BITS&int(mask))!=0
                n=int(chosen.sum()); assert n>0
                y=vals[:,chosen].mean(axis=1); g=common.copy(); g['mascara']=int(mask); g['n']=n; g['extension_min']=5*(np.flatnonzero(chosen)[-1]-np.flatnonzero(chosen)[0]); g['frecuencia_observada']=int(freq); g['peso']=freq/mask_counts.sum(); g['media_parcial']=y; g['error']=y-ref
                # Equalize station frequency by normalizing each mask distribution; each complete hour contributes mass 1.
                assert np.allclose(g.error,(12-n)/12*(y-vals[:,~chosen].mean(axis=1)),atol=1e-12) if n<12 else np.allclose(g.error,0)
                result.append(g)
            return pd.concat(result,ignore_index=True)
        main_result=replay(counts); main_result.to_parquet(out/'detalles'/f'{st}_patron_50min.parquet',index=False,compression='zstd'); main_frames.append(main_result)
        other=replay(allcounts); other['criterio']=np.select([other.n<6,other.n<9],['1–5','6–8'],default='9–11'); other.to_parquet(out/'detalles'/f'{st}_ausencias_2020.parquet',index=False,compression='zstd'); full_summaries.append(groupmetrics(other,['estacion','criterio','regimen'])); full_groups.append(groupmetrics(other,['estacion','n','regimen']))
        # For pooled full-year error metrics retain minimal columns only; no concentrations from mask period.
        full_detail.append(other[['estacion','inicio_utc','regimen','criterio','n','extension_min','peso','media_completa','error']]); print(st,len(vals),len(counts),len(allcounts),flush=True)
        for name,mc in [('periodico_JAS',counts),('parcial_2020',allcounts)]:
            for mask,n in mc.items(): weights_rows.append({'estacion':st,'familia':name,'mascara':int(mask),'horas_observadas':int(n),'peso':n/mc.sum()})
    inv=pd.DataFrame(inventory); inv.to_csv(out/'inventario_mascaras_2020.tsv',sep='\t',index=False); pd.DataFrame(phase_runs).to_csv(out/'periodicidad_JAS.tsv',sep='\t',index=False); thr=pd.DataFrame(thresholds); thr.to_csv(out/'regimenes_desarrollo.tsv',sep='\t',index=False); pd.DataFrame(weights_rows).to_csv(out/'pesos_mascaras.tsv',sep='\t',index=False)
    main=pd.concat(main_frames,ignore_index=True); full=pd.concat(full_detail,ignore_index=True)
    groupmetrics(main,['regimen']).to_csv(out/'patron_50min_regimen.tsv',sep='\t',index=False); groupmetrics(main,['n','regimen']).to_csv(out/'patron_50min_n_regimen.tsv',sep='\t',index=False); groupmetrics(main,['estacion','regimen']).to_csv(out/'patron_50min_estacion_regimen.tsv',sep='\t',index=False); groupmetrics(main,['periodo','regimen']).to_csv(out/'patron_50min_periodo_regimen.tsv',sep='\t',index=False); groupmetrics(main[main.regimen=='cambio_rapido'],['direccion_neta']).to_csv(out/'patron_50min_direccion_rapida.tsv',sep='\t',index=False)
    groupmetrics(main,['mascara','regimen']).to_csv(out/'patron_50min_mascara_regimen.tsv',sep='\t',index=False)
    groupmetrics(full,['criterio','regimen']).to_csv(out/'ausencias_2020_cobertura_regimen.tsv',sep='\t',index=False); groupmetrics(full,['n','regimen']).to_csv(out/'ausencias_2020_n_regimen.tsv',sep='\t',index=False); pd.concat(full_summaries).to_csv(out/'ausencias_2020_estacion_regimen.tsv',sep='\t',index=False); pd.concat(full_groups).to_csv(out/'ausencias_2020_estacion_n_regimen.tsv',sep='\t',index=False)
    comparison=[]
    for family,df in [('periodico_JAS',main),('parcial_2020',full)]:
        for label,ok in [('todas',np.ones(len(df),bool)),('>=6',df.n>=6),('>=6_extension30',(df.n>=6)&(df.extension_min>=30)),('>=9',df.n>=9)]:
            g=df[ok]
            if not len(g): continue
            for r,gg in g.groupby('regimen'):
                # retention is computed against same regime, not all regime weights.
                comparison.append({'familia':family,'criterio':label,'regimen':r,'masa_retenida_pct':100*gg.peso.sum()/df.loc[df.regimen==r,'peso'].sum(),**metrics(gg)})
    pd.DataFrame(comparison).to_csv(out/'sensibilidad_criterios.tsv',sep='\t',index=False)
    # Figure of recovered periodic patterns and weighted error by regime.
    fig,axs=plt.subplots(1,2,figsize=(11,4.6),layout='constrained'); masks_sorted=sorted(PATTERNS,key=lambda m:(int(m).bit_count(),m)); mat=np.array([(BITS&m)!=0 for m in masks_sorted]); axs[0].imshow(mat,aspect='auto',cmap=matplotlib.colors.ListedColormap(['#ddd','#176b87']),vmin=0,vmax=1); axs[0].set_xticks(range(12),range(0,60,5)); axs[0].set_xlabel('Minuto de la hora'); axs[0].set_yticks(range(10),[f'{m} ({m.bit_count()})' for m in masks_sorted]); axs[0].set_ylabel('Máscara (lecturas)'); axs[0].set_title('Patrón periódico de 50 min');
    summary=groupmetrics(main,['n','regimen']); order=['estable','intermedio','cambio_rapido']; colors=['#176b87','#d49c29','#a94b59']; x=np.arange(3); width=.24
    for j,(r,c) in enumerate(zip(order,colors)):
        p=summary[summary.regimen==r].set_index('n').reindex([6,7,8]); axs[1].bar(x+(j-1)*width,p.mae,width,label=r.replace('_',' '),color=c); axs[1].scatter(x+(j-1)*width,p.p95_error_abs,marker='d',s=20,color=c,edgecolors='#222',linewidths=.3)
    axs[1].set_xticks(x,[6,7,8]); axs[1].set_xlabel('Observaciones presentes'); axs[1].set_ylabel('Error absoluto (µg/m³)'); axs[1].set_title('MAE (barras) y P95 (rombos)'); axs[1].legend(fontsize=8); axs[1].grid(axis='y',alpha=.2); fig.savefig(out/'figuras/patron_y_error.png',dpi=160); plt.close(fig)
    # Regime error by station as a paired, weighted empirical comparison.
    fig,ax=plt.subplots(figsize=(10,4.5),layout='constrained'); r=groupmetrics(main,['estacion','regimen']); sts=thr.estacion.tolist(); x=np.arange(11)
    for j,(reg,c) in enumerate(zip(order,colors)):
        q=r[r.regimen==reg].set_index('estacion').reindex(sts); ax.bar(x+(j-1)*width,q.mae,width,color=c,label=reg.replace('_',' '))
    ax.set_xticks(x,range(1,12)); ax.set_xlabel('Estación'); ax.set_ylabel('MAE (µg/m³)'); ax.set_title('Sensibilidad por estación al patrón periódico'); ax.legend(); ax.grid(axis='y',alpha=.2); fig.savefig(out/'figuras/error_por_estacion.png',dpi=160); plt.close(fig)
    (out/'MANIFIESTO.json').write_text(json.dumps({'periodos_desarrollo':DEVELOP,'mascaras_2020':'solo metadatos de cobertura; JAS patrón principal, año completo sensibilidad','horas_completas':int(thr.horas_completas.sum()),'mascaras_periodicas':sorted(PATTERNS),'python':platform.python_version(),'pandas':pd.__version__,'numpy':np.__version__,'pyarrow':pa.__version__,'sha256_insumos':manifest},ensure_ascii=False,indent=2)+'\n')
    print('HORAS',int(thr.horas_completas.sum()),'COMBINACIONES',len(main),len(full)); print(groupmetrics(main,['regimen']).to_string(index=False)); print(groupmetrics(full,['criterio','regimen']).to_string(index=False))
if __name__=='__main__': main()
