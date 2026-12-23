#!/usr/bin/env python3
"""Resumen de productos de desarrollo y sensibilidad de poblaciones, sin releer D."""
import argparse
from pathlib import Path
import pandas as pd
import numpy as np
from caracterizar import GRID, COMMON, STATIONS, FRACTIONS, quant, stats, split_runs

p=argparse.ArgumentParser(); p.add_argument('--productos',type=Path,required=True); args=p.parse_args(); out=args.productos; t=out/'tablas'
def read(n): return pd.read_csv(t/f'{n}.tsv',sep='\t')
def save(n,rows): pd.DataFrame(rows).to_csv(t/f'{n}.tsv',sep='\t',index=False,float_format='%.12g')
h=pd.read_parquet(out/'horario_desarrollo_2A.parquet'); assert h.fin_utc.max()==pd.Timestamp('2020-05-01T00:00Z')
print('Cobertura, coincidencia de máscaras y tripletas')
print(h[['pm1','pm25','pm10']].notna().sum()); print('mascaras coinciden',h.pm1.notna().equals(h.pm25.notna()) and h.pm25.notna().equals(h.pm10.notna()),'tripletas',h.tripletas_n.sum(),'inversiones',h.tripletas_invertidas_n.sum(),'triples cero',h.triple_cero_n.sum(),'negativos',h[[f'{v}_negativos_n' for v in FRACTIONS]].sum().to_dict())
rows=[]; sens=[]; throws=[]; network_summary=[]
for v in FRACTIONS:
    piv=h.pivot(index='inicio_utc',columns='estacion',values=v).reindex(GRID)
    for name,ids,mask in [('nucleo_10',list(range(2,12)),np.ones(len(GRID),bool)),('red_11',STATIONS,GRID>=COMMON)]:
        mat=piv[ids].to_numpy(); complete=mask&np.isfinite(mat).all(axis=1)
        for j,s in enumerate(ids): rows.append({'cohorte':name,'fraccion':v,'estacion':s,**stats(mat[complete,j])})
        if name=='red_11':
            for pct in [90,95]:
                th=np.array([quant(mat[mask,j],pct/100) for j in range(len(ids))]);
                for s,u in zip(ids,th): throws.append({'fraccion':v,'estacion':s,'percentil':pct,'umbral_comun':u,'n_calibracion':int(np.isfinite(mat[mask,ids.index(s)]).sum())})
                ok=np.isfinite(mat); n=ok.sum(axis=1); nh=(ok&(mat>th)).sum(axis=1); state=np.where(~mask,-1,np.where(nh>=2,1,np.where(nh+len(ids)-n<2,0,-1)))
                for x,y,censored in split_runs(state):
                    sens.append({'fraccion':v,'percentil':pct,'inicio_utc':GRID[x],'fin_exclusivo_utc':GRID[y]+pd.Timedelta('1h'),'duracion_h':y-x+1,'censurada':censored,'max_estaciones_simultaneas':int(nh[x:y+1].max()),'max_concentracion':float(np.nanmax(mat[x:y+1]))})
                print('sensibilidad periodo comun',v,pct,'horas multis',int((state==1).sum()),'n todo',int((state==1).sum()),'horas 11',int(((nh==11)&mask).sum()))
save('distribuciones_soporte_red_completo',rows); save('umbrales_sensibilidad_comun_11',throws); save('episodios_sensibilidad_comun_11',sens)
comp=pd.DataFrame(rows); print('\nMedianas rango y estaciones extremos en horas completas red 11:'); print(comp[comp.cohorte.eq('red_11')].pivot(index='estacion',columns='fraccion',values='p50').round(2).to_string()); print('n red11',comp.query("cohorte=='red_11'").n.unique(),'n nucleo',comp.query("cohorte=='nucleo_10'").n.unique())
print('\nMedianas de grupos sobre horas completas:'); g=read('contrastes_grupos'); print(g.query("cohorte=='nucleo_10' and grupo in ['trafico','fondo_urbano','fondo_rural']").pivot(index=['periodo','grupo'],columns='fraccion',values='p50').round(2).to_string()); print('\nventana comun:'); print(g.query("cohorte=='red_11' and periodo=='todo'").pivot(index='grupo',columns='fraccion',values='p50').round(2).to_string())
print('\nACF mediana (nucleo 10, anomalias):'); acf=read('acf'); print(acf.query('estacion!=1 and lag_horas in [1,3,6,12,24,48,168]').groupby(['fraccion','lag_horas']).acf_anomalia.median().unstack().round(3).to_string()); print('ACF sin E4',acf.query('estacion not in [1,4] and lag_horas in [1,6,24]').groupby(['fraccion','lag_horas']).acf_anomalia.median().unstack().round(3).to_string())
print('\nCoherencia pares comunes:'); pa=read('pares_espaciales'); print(pa.query("periodo=='comun_11'").groupby(['clases','fraccion']).spearman_anomalia.median().unstack().round(3).to_string()); print('categorias n',pa.query("periodo=='comun_11' and fraccion=='pm25'").groupby('clases').size().to_dict())
print('\nGranulometria, tasas en E4 y demas estaciones:'); gran=read('granulometria_5min'); print(gran.query("estacion==4 and periodo in ['antes_E4','despues_E4']") [['periodo','fraccion_diferencial','pares_positivos_5min','igualdades_positivas_5min','pct_igualdad_positiva']].round(3).to_string(index=False)); print(gran.query("periodo=='desarrollo'").pivot(index='estacion',columns='fraccion_diferencial',values='pct_igualdad_positiva').round(3).to_string()); rr=read('granulometria_horaria'); print(rr.query("estacion==4 and periodo in ['antes_E4','despues_E4'] and magnitud=='diff'") [['periodo','fraccion_diferencial','n','p50']].round(4).to_string(index=False)); print('Ratios mediana'); print(rr.query("periodo=='desarrollo' and magnitud=='ratio'").pivot(index='estacion',columns='fraccion_diferencial',values='p50').round(3).to_string())
print('\nRachas locales verificadas y censuradas'); loc=read('rachas_locales'); z=loc.query('estacion!=1 and percentil==90 and separacion_horas==0'); print(z.groupby(['fraccion','censurada']).duracion_h.agg(['size','median','max']).to_string()); print('\nRed:'); ext=read('extension_horaria'); net=read('episodios_multisitio')
for (cohort,frac,pctl),g in net.groupby(['cohorte','fraccion','percentil']):
    e=ext[(ext.cohorte==cohort)&(ext.fraccion==frac)&(ext.percentil==pctl)]; v=g[~g.censurada]; maxco=10 if cohort=='nucleo_10' else 11
    row={'cohorte':cohort,'fraccion':frac,'percentil':pctl,'n_confirmadas':len(v),'n_censuradas':int(g.censurada.sum()),'horas_evento':int((e.estado_multisitio==1).sum()),'horas_inciertas':int((e.estado_multisitio==-1).sum()),'horas_todas_superan':int((e.n_superan==maxco).sum()),'mediana_duracion':v.duracion_h.median(),'max_duracion':v.duracion_h.max(),'max_conc':g.max_concentracion_estacion_hora.max(),'max_distancia_km':g.distancia_max_simultanea_km.max()}; network_summary.append(row)
save('resumen_episodios_multisitio',network_summary); print(pd.DataFrame(network_summary).round(2).to_string(index=False))
print('\nCasos extensos P90, nucleo 10 PM25:'); print(net.query("cohorte=='nucleo_10' and fraccion=='pm25' and percentil==90 and not censurada").nlargest(5,'duracion_h')[['inicio_utc','duracion_h','max_estaciones_simultaneas','max_concentracion_estacion_hora','distancia_max_simultanea_km']].round(2).to_string(index=False))
print('\nSensibilidad cobertura mensual:'); m=read('mensual'); m['p50_delta_c12']=m.p50_c12-m.p50; print(m.groupby('fraccion').p50_delta_c12.agg(['median','min','max']).round(4).to_string()); print('n c6 c9 c12 por fraccion:'); print(h.groupby(lambda _:True).size()); print({v:(int(h[v].notna().sum()),int(h[f'{v}_c9'].notna().sum()),int(h[f'{v}_c12'].notna().sum())) for v in FRACTIONS})
# Contexto de los máximos horarios, preservando todos los valores finitos elegibles.
maxrows=[]
for st in STATIONS:
    z=h[h.estacion==st]
    for v in FRACTIONS:
        r=z.loc[z[v].idxmax()]; simultaneous=h[(h.inicio_utc==r.inicio_utc)&(h.estacion!=st)][v]
        maxrows.append({'estacion':st,'fraccion':v,'inicio_utc':r.inicio_utc,'max':r[v],'n_lecturas_fraccion':r[f'{v}_n'],'pm1_misma_hora':r.pm1,'pm25_misma_hora':r.pm25,'pm10_misma_hora':r.pm10,'n_otras_estaciones':int(simultaneous.notna().sum()),'mediana_otras':quant(simultaneous,.5),'max_otras':simultaneous.max()})
save('maximos_horarios_contexto',maxrows); print('\nMaximos mas altos por fraccion:'); print(pd.DataFrame(maxrows).sort_values('max',ascending=False).groupby('fraccion').head(2).round(2).to_string(index=False))
# Contexto simultáneo en los máximos globales por fracción, horas ya incluidas en desarrollo.
peaks=pd.DataFrame(maxrows); dates=peaks.loc[peaks.groupby('fraccion')['max'].idxmax(),'inicio_utc'].unique(); context=h.loc[h.inicio_utc.isin(dates),['inicio_utc','estacion','pm1','pm25','pm10','hum','hum_n']].sort_values(['inicio_utc','estacion']); context.to_csv(t/'contexto_maximos_globales.tsv',sep='\t',index=False,float_format='%.12g')
print('\nContexto de maximos globales:'); print(context.round(2).to_string(index=False))
# Sensibilidad del perfil diario al abril duplicado, según el diagnóstico aprobado §4.3.6.
cycles=[]
for st in STATIONS:
    z=h[h.estacion==st].copy(); z['mes_calendario']=z.inicio_utc.dt.month; z['hora_utc']=z.inicio_utc.dt.hour
    for v in FRACTIONS:
        available=z.dropna(subset=[v]); ordinary=available.groupby('hora_utc')[v].mean(); bymonth=available.groupby(['mes_calendario','hora_utc'])[v].mean().unstack('hora_utc'); weighted=bymonth.mean(axis=0); cycles.append({'estacion':st,'fraccion':v,'n_meses_calendario':len(bymonth),'amplitud_media_horaria':ordinary.max()-ordinary.min(),'amplitud_media_horaria_equiponderada':weighted.max()-weighted.min(),'diferencia_amplitud':(weighted.max()-weighted.min())-(ordinary.max()-ordinary.min())})
save('sensibilidad_ciclo_peso_calendario',cycles)
# Desfases descriptivos, manteniendo categorías funcionales separadas y sin inferir propagación.
ccf=read('ccf'); ccf['grupo']=np.where(ccf.estacion_b.eq(11),'con_Cerrito','metropolitanos'); merged=ccf.groupby(['fraccion','grupo','lag_horas']).pearson_anomalia.agg(['median','size']).reset_index(); merged.to_csv(t/'resumen_ccf.tsv',sep='\t',index=False,float_format='%.12g'); print('\nCCF mediana lags -1,0,1:'); print(merged[merged.lag_horas.isin([-1,0,1])].pivot(index=['fraccion','grupo'],columns='lag_horas',values='median').round(3).to_string()); print('Sensibilidad doble abril (solo nucleo):',pd.DataFrame(cycles).query('estacion!=1').groupby('fraccion').diferencia_amplitud.agg(['min','max']).round(3).to_string())
