#!/usr/bin/env python3
"""Verificacion numerica y del sello; independiente de las funciones del generador."""
import argparse, json
from pathlib import Path
import numpy as np
import pandas as pd
import pyarrow.parquet as pq

p=argparse.ArgumentParser(); p.add_argument('--productos',type=Path,required=True); p.add_argument('--input',type=Path,required=True); p.add_argument('--previous',type=Path,required=True); a=p.parse_args()
out=a.productos; h=pd.read_parquet(out/'horario_desarrollo_2A.parquet')
start=pd.Timestamp('2019-04-01T00:00Z'); end=pd.Timestamp('2020-05-01T00:00Z')
assert len(h)==11*9504 and h.inicio_utc.min()==start and h.fin_utc.max()==end
assert h.inicio_utc.lt(end).all() and h.fin_utc.le(end).all() and h.inicio_utc.ge(start).all()
assert not h.duplicated(['estacion','inicio_utc']).any()
for v in ('pm1','pm25','pm10'):
    assert (h[v].notna()==(h[f'{v}_n']>=6)).all()
    assert (h[f'{v}_c9'].notna()==(h[f'{v}_n']>=9)).all()
    assert (h[f'{v}_c12'].notna()==(h[f'{v}_n']==12)).all()
    assert (h[f'{v}_n']<=h.n_registros).all()
    assert (h[f'{v}_comun'].notna()==(h.tripletas_n>=6)).all()
assert (h.n_registros<=h.n_posiciones).all() and (h.n_posiciones<=12).all()
assert h.pm25.notna().sum()==96423
# Tres ventanas independientes por estación, incluidas la incorporación de E1,
# el periodo de actividad de E04 y la frontera final de desarrollo.
checks=0
for st in range(1,12):
    for day in ['2019-04-01','2020-01-01','2020-04-30']:
        begin=pd.Timestamp(day,tz='UTC'); stop=begin+pd.Timedelta('1d'); assert stop<=end
        d=pq.read_table(a.input/f'Estacion{st}.parquet',columns=['utc','pm1','pm25','pm10'],filters=[('utc','>=',begin),('utc','<',stop)]).to_pandas()
        d['inicio_utc']=d.utc.dt.floor('h'); z=h[(h.estacion==st)&(h.inicio_utc>=begin)&(h.inicio_utc<stop)].set_index('inicio_utc');
        for v in ['pm1','pm25','pm10']:
            d[v]=pd.to_numeric(d[v],errors='raise').astype(float); g=d.groupby('inicio_utc')[v].agg(['count','mean']).reindex(z.index); np.testing.assert_array_equal(g['count'].fillna(0).astype(int),z[f'{v}_n']); np.testing.assert_allclose(g['mean'].where(g['count']>=6),z[v],atol=1e-11,rtol=1e-11,equal_nan=True); checks+=len(z)
T=out/'tablas'; dist=pd.read_csv(T/'distribuciones.tsv',sep='\t'); local=pd.read_csv(T/'rachas_locales.tsv',sep='\t'); ext=pd.read_csv(T/'extension_horaria.tsv',sep='\t'); net=pd.read_csv(T/'episodios_multisitio.tsv',sep='\t'); thresh=pd.read_csv(T/'umbrales.tsv',sep='\t'); pairs=pd.read_csv(T/'pares_espaciales.tsv',sep='\t'); acf=pd.read_csv(T/'acf.tsv',sep='\t')
assert len(dist)==66 and len(pairs)==3*55*3 and len(acf)==33*168
for tab in [local,net]:
    s=pd.to_datetime(tab.inicio_utc,utc=True); e=pd.to_datetime(tab.fin_exclusivo_utc,utc=True); assert s.ge(start).all() and e.le(end).all(); np.testing.assert_array_equal((e-s).dt.total_seconds()/3600,tab.duracion_h)
assert (local.horas_superacion<=local.duracion_h).all()
for t in thresh.itertuples():
    v=h.loc[h.estacion==t.estacion,t.fraccion].dropna().to_numpy(); q=np.sort(v)[int(np.ceil(len(v)*t.percentil/100))-1]; assert np.isclose(q,t.umbral,rtol=1e-10,atol=1e-10)
    z=local[(local.estacion==t.estacion)&(local.fraccion==t.fraccion)&(local.percentil==t.percentil)]
    for gap in (0,6): assert z[z.separacion_horas==gap].horas_superacion.sum()==(v>q).sum()
assert (ext.n_superan<=ext.n_validas).all() and (ext.n_validas<=ext.estaciones_cohorte).all()
for key,z in ext.groupby(['fraccion','cohorte','percentil']):
    sub=net[(net.fraccion==key[0])&(net.cohorte==key[1])&(net.percentil==key[2])]; assert sub.duracion_h.sum()==(z.estado_multisitio==1).sum()
    assert (z.loc[z.estado_multisitio==1,'n_superan']>=2).all()
assert (net.max_estaciones_simultaneas>=2).all() and (net.max_estaciones_simultaneas<=net.n_estaciones_union).all()
for c in ['pearson_nivel','spearman_nivel','pearson_anomalia','spearman_anomalia']:
    assert pairs[c].dropna().abs().le(1).all()
old=pd.read_csv(a.previous/'tablas/umbrales_y_rachas_excedencia.tsv',sep='\t').query("tipo_umbral=='relativo_primario'").copy(); old['estacion']=old.estacion.str.replace('Estacion','').astype(int); old['percentil']=old.nombre_umbral.str.extract(r'(\d+)').astype(int)
for row in old.itertuples():
    z=local[(local.fraccion=='pm25')&(local.estacion==row.estacion)&(local.percentil==row.percentil)&(local.separacion_horas==row.tau_sep_horas)]; assert int((~z.censurada).sum())==row.rachas_verificadas_n and int(z.censurada.sum())==row.rachas_censuradas_n and int(z.horas_superacion.sum())==row.horas_excedencia
result={'cotejo_rachas_pm25_previas':len(old),'filas_horarias':len(h),'intervalos_verificados_por_fraccion_en_ventanas_crudas':checks,'conteos_cubre6':{v:int(h[v].notna().sum()) for v in ['pm1','pm25','pm10']},'comprobaciones':'sello temporal, cobertura, retícula, muestreo independiente de agregación, extremos cuantílicos, balance de rachas y episodios, cotas de correlaciones','estado':'satisfactorio; verificación computacional por el mismo agente, validación científica independiente pendiente'}
(out/'VERIFICACION.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n'); print(json.dumps(result,ensure_ascii=False))
