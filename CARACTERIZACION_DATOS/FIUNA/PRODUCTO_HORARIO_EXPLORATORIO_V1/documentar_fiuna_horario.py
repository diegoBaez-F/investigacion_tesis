from pathlib import Path
import hashlib,json,shutil
import pandas as pd
import numpy as np
BASE=Path('/home/dbaez/pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_horario_exploratorio_v1')
CODEX=Path('/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FIUNA/CODEX')
FIELDS=['pm1','pm25','pm10','temp','hum','pres','bat']
old=CODEX/'ESTABILIDAD_INSTRUMENTAL_RAW/tablas'; threshold=pd.read_csv(old/'umbrales_extremos.tsv',sep='\t').set_index(['estacion','variable']).p999
rows=[]; pairrows=[]
for i in range(1,12):
    st=f'Estacion{i}'; d=pd.read_parquet(BASE/'horario'/f'{st}.parquet'); d=d[~d.cola_utc_2022].copy(); d['mes']=d.inicio_utc.dt.strftime('%Y-%m')
    for mes,g in d.groupby('mes'):
        paircols=['tripletas_n','triples_ceros_n','tripletas_invertidas_n','fina_pares_n','fina_pares_positivos_n','fina_igualdades_positivas_n','fina_inversiones_n','gruesa_pares_n','gruesa_pares_positivos_n','gruesa_igualdades_positivas_n','gruesa_inversiones_n','pm25_hr_pares_n','pm25_hr_mayor80_n','copias_vinculadas_n','compensacion_horaria_n','dos_anclas_n','pm10_normalizado_n']
        pairrows.append({'estacion':st,'mes':mes,**{k:int(g[k].sum()) for k in paircols}})
        for v in FIELDS:
            p=v+'_'; valid=g[p+'n']>0; thr=threshold.get((st,v.upper()),np.nan)
            rows.append({'estacion':st,'mes':mes,'variable':v,'observaciones_validas':int(g[p+'n'].sum()),'horas_con_valor':int(valid.sum()),'horas_con_ceros':int((g[p+'ceros_n']>0).sum()),'observaciones_cero':int(g[p+'ceros_n'].sum()),'observaciones_negativas':int(g[p+'negativos_n'].sum()),'minimo_lectura':g[p+'min'].min(),'maximo_lectura':g[p+'max'].max(),'umbral_p999_historico_raw':thr,'horas_con_max_mayor_p999_raw':int((g[p+'max']>thr).sum()) if pd.notna(thr) else np.nan,'horas_con_dos_anclas_y_valor':int(((g.dos_anclas_mascara_5min & g[p+'mascara_5min'])!=0).sum()),'horas_con_compensacion_y_valor':int(((g.compensacion_horaria_mascara_5min & g[p+'mascara_5min'])!=0).sum())})
pd.DataFrame(rows).to_csv(BASE/'tablas/calidad_mensual_por_variable.tsv',sep='\t',index=False); pd.DataFrame(pairrows).to_csv(BASE/'tablas/calidad_y_procedencia_mensual.tsv',sep='\t',index=False)
manifest=json.loads((BASE/'MANIFIESTO.json').read_text())
def sha(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
for name in ['umbrales_extremos.tsv','cocientes_mensuales.tsv','frecuencia_constancia.tsv','corridas_constantes_12_o_mas.tsv','comparaciones_mismo_mes.tsv','cambios_meses_consecutivos.tsv','extremos_por_estacion.tsv','orden_mensual.tsv']:
    p=old/name; manifest['insumos'][str(p)]=sha(p)
for p in [CODEX/'ESTABILIDAD_INSTRUMENTAL_RAW/ANTECEDENTES_INSTRUMENTALES.md',CODEX/'TRANSICIONES_GRANULOMETRICAS_RAW/tablas/rachas_diarias.tsv',CODEX/'COBERTURA_RAW/tablas/cobertura_mensual.tsv']:
    manifest['insumos'][str(p)]=sha(p)
(BASE/'MANIFIESTO.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
shutil.copyfile(__file__,BASE/'documentar_fiuna_horario.py')
