"""Verificación independiente de la agregación, figuras y manifiesto del producto exploratorio."""
import hashlib,json,platform,shutil
from pathlib import Path
import numpy as np,pandas as pd,pyarrow as pa,pyarrow.parquet as pq
from construir_fiuna_horario import FIELDS, START, END, STOP, TIMES, plot, plt
import matplotlib.dates as mdates
BASE=Path('/home/dbaez/pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo')
ROOT=BASE/'fiuna_intermedio_propio_v1'; OUT=BASE/'fiuna_horario_exploratorio_v1'
CODEX=Path('/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FIUNA/CODEX')

def sha(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
# Verify generated hours directly against D using pandas grouping instead of reshape.
validated=[]
for s in range(1,12):
    st=f'Estacion{s}'; d=pd.read_parquet(ROOT/'D'/f'{st}.parquet'); h=pd.read_parquet(OUT/'horario'/f'{st}.parquet'); assert len(h)==len(TIMES) and h.inicio_utc.equals(pd.Series(TIMES))
    assert (h.fin_utc-h.inicio_utc==pd.Timedelta(hours=1)).all()
    d['hora']=d.utc.dt.floor('h'); grouped=d.groupby('hora'); obs=grouped.hay_observacion.sum().reindex(TIMES,fill_value=0).to_numpy(); assert np.array_equal(obs,h.registro_n)
    assert np.array_equal(grouped.size().reindex(TIMES,fill_value=0),h.n_posiciones_intervalo_v1)
    keys=d.loc[d.hay_observacion].groupby('hora').fila_uid.apply(lambda x:[int(v) for v in x]); actual=h.set_index('inicio_utc').uids_slots_5min
    assert all(list(actual.loc[t])==uid for t,uid in keys.items()) and np.array_equal(actual.map(len),obs)
    for v in FIELDS:
        d[v]=d[v].astype(float); g=d.groupby('hora')[v]; n=g.count().reindex(TIMES,fill_value=0).to_numpy(); means=g.mean().reindex(TIMES).to_numpy(); assert np.array_equal(n,h[v+'_n']); assert np.allclose(means,h[v+'_media_observada'],equal_nan=True,rtol=1e-13,atol=1e-13)
        assert np.array_equal(h[v+'_mascara_5min'].map(lambda z:int(z).bit_count()),n)
        for k in (6,9,12):
            assert np.array_equal(h[f'{v}_cubre_{k}'],n>=k); assert np.allclose(h[f'{v}_media_c{k}'],np.where(n>=k,means,np.nan),equal_nan=True,rtol=1e-13,atol=1e-13)
    validated.append({'estacion':st,'horas':len(h),'observaciones':int(obs.sum())}); print(st,'validado',flush=True)
# Historical tables are read directly, never recomputed.
old=CODEX/'ESTABILIDAD_INSTRUMENTAL_RAW/tablas'; gp=CODEX/'TRANSICIONES_GRANULOMETRICAS_RAW/tablas'
prior=(pd.read_csv(old/'concentraciones_mensuales.tsv',sep='\t'),pd.read_csv(old/'estratos_hr.tsv',sep='\t'),pd.read_csv(gp/'diario.tsv',sep='\t'))
m=pd.read_csv(OUT/'tablas/cobertura_y_niveles_mensuales.tsv',sep='\t'); a=pd.read_csv(OUT/'tablas/cobertura_y_niveles_anuales.tsv',sep='\t'); t=pd.read_csv(OUT/'tablas/balance_estaciones.tsv',sep='\t')
for st in t.estacion: plot(st,m,prior,OUT/'figuras')
fig,axs=plt.subplots(3,1,figsize=(13,8),sharex=True,layout='constrained')
months=sorted(m.periodo.unique()); sts=t.estacion.tolist(); pm=m[m.variable=='pm25'];
for ax,k in zip(axs,[6,9,12]):
    mat=pm.pivot(index='estacion',columns='periodo',values=f'pct_calendario_c{k}').reindex(index=sts,columns=months)
    support=pm.pivot(index='estacion',columns='periodo',values='horas_intervalo').reindex(index=sts,columns=months)
    values=mat.mask(support==0).to_numpy(); cmap=plt.get_cmap('viridis').copy(); cmap.set_bad('#dedede'); im=ax.imshow(values,aspect='auto',vmin=0,vmax=100,cmap=cmap); ax.set_yticks(range(11),[str(i) for i in range(1,12)],fontsize=8); ax.set_ylabel('Estación'); ax.set_title(f'≥{k} mediciones válidas por hora'); ax.axvline(23.5,color='white',lw=.8,ls='--')
axs[-1].set_xticks(range(0,36,3),months[::3],rotation=35,ha='right'); fig.colorbar(im,ax=axs,label='Horas del mes calendario UTC (%)',shrink=.8); fig.suptitle('Cobertura de PM₂,₅ · FIUNA v1 · gris = fuera de intervalo'); fig.savefig(OUT/'figuras/RED_COBERTURA_PM25.png',dpi=155); plt.close(fig)
# Red y año: denominadores preservados por variable.
cols=['horas_calendario','horas_intervalo','horas_intervalo_completo','posiciones_intervalo','observaciones_validas','horas_con_valor','horas_sin_valor_en_intervalo','horas_c6','horas_c9','horas_c12','horas_c6_extension30']
red=a.groupby(['periodo','variable'])[cols].sum().reset_index()
for k in (6,9,12):
    red[f'pct_calendario_c{k}']=100*red[f'horas_c{k}']/red.horas_calendario; red[f'pct_intervalo_c{k}']=100*red[f'horas_c{k}']/red.horas_intervalo
red.to_csv(OUT/'tablas/red_anual.tsv',sep='\t',index=False)
# Explicitly document historical source checksums and v1 provenance.
sourcepaths=[old/'concentraciones_mensuales.tsv',old/'estratos_hr.tsv',gp/'diario.tsv',CODEX/'ESTABILIDAD_INSTRUMENTAL_RAW/README.md',CODEX/'TRANSICIONES_GRANULOMETRICAS_RAW/README.md',CODEX/'COBERTURA_RAW/README.md',ROOT/'MANIFIESTO_PRODUCTO.json']
for f in sorted((ROOT/'D').glob('*.parquet'))+sorted((ROOT/'B').glob('*.parquet'))+sorted((ROOT/'A').glob('*.parquet')): sourcepaths.append(f)
manifest={'origen':str(ROOT),'python':platform.python_version(),'pandas':pd.__version__,'numpy':np.__version__,'pyarrow':pa.__version__,'periodo_utc':['2019-01-01','2022-01-01'],'cola_hasta_exclusiva':str(STOP),'estaciones':11,'filas':sum(x['horas'] for x in validated),'criterios':[6,9,12],'agregacion':'media aritmetica de valores finitos originales asignados','insumos':{str(p):sha(p) for p in sourcepaths},'verificacion':validated}
(OUT/'MANIFIESTO.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
shutil.copyfile('/tmp/construir_fiuna_horario.py',OUT/'construir_fiuna_horario.py'); shutil.copyfile(__file__,OUT/'finalizar_fiuna_horario.py')
print(red[red.variable=='pm25'].to_string(index=False)); print('COLA',t.observaciones_cola.sum()); print('totals',t.sum(numeric_only=True).to_dict())
