from pathlib import Path
import pandas as pd
import numpy as np
from evaluar_ausencias_fiuna import groupmetrics
OUT=Path('/home/dbaez/pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_evaluacion_ausencias_2020')
parts=[pd.read_parquet(p) for p in sorted((OUT/'detalles').glob('*_patron_50min.parquet'))]; main=pd.concat(parts,ignore_index=True)
main['franja_media_completa']=pd.cut(main.media_completa,[-np.inf,5,10,25,np.inf],labels=['<=5','(5,10]','(10,25]','>25'])
groupmetrics(main,['franja_media_completa','regimen']).to_csv(OUT/'patron_50min_nivel_regimen.tsv',sep='\t',index=False)
# Paired comparison for exactly the same station-hours: number 6 versus 8.
sub=main[main.n.isin([6,8])].copy(); sub['absponderado']=sub.error.abs()*sub.peso
paired=sub.groupby(['estacion','inicio_utc','regimen','n'])[['absponderado','peso']].sum(); paired['mae_condicional']=paired.absponderado/paired.peso
q=paired.mae_condicional.unstack('n'); assert q.notna().all().all(); q['diferencia_6_menos_8']=q[6]-q[8]
rows=[]
for r,g in q.groupby('regimen'):
 rows.append({'regimen':r,'horas_pareadas':len(g),'mae_mascara_6':g[6].mean(),'mae_mascara_8':g[8].mean(),'diferencia_media':g.diferencia_6_menos_8.mean(),'pct_horas_menor_error_con_8':100*(g.diferencia_6_menos_8>0).mean()})
pd.DataFrame(rows).to_csv(OUT/'patron_50min_comparacion_pareada_6_8.tsv',sep='\t',index=False)
main.nlargest(20,'error').to_csv(OUT/'mayores_sobreestimaciones.tsv',sep='\t',index=False); main.nsmallest(20,'error').to_csv(OUT/'mayores_subestimaciones.tsv',sep='\t',index=False)
print(pd.read_csv(OUT/'patron_50min_nivel_regimen.tsv',sep='\t')[['franja_media_completa','regimen','horas_completas','mae','p95_error_abs']].to_string(index=False)); print(pd.DataFrame(rows).to_string(index=False))
