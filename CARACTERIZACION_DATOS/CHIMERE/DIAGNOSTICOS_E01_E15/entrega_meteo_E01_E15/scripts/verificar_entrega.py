import csv, os, re, subprocess, time
from datetime import timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
import numpy as np
import pandas as pd

root=Path('/home/dbaez/entrega_meteo_E01_E15')
work=root/'.trabajo'
zone=ZoneInfo('America/Asuncion')
epfile=Path('/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/GFAS/OPENCODE/tablas/episodios_e01_e15.tsv')
episodes=list(csv.DictReader(epfile.open(),delimiter='\t'))
common=['serie_horaria_asuncion.csv','serie_horaria_asuncion.pdf','altura_tiempo_5000m.pdf',
    'tabla_diaria_asuncion.csv','mapas_wrf_isobaras_12h.pdf','mapas_fnl_isobaras_12h.pdf']
def files(ep):
    return common+(['sesgos_asuncion.csv'] if int(ep[1:])<=10 else [])
def expected():
    return [root/e['episodio']/name for e in episodes for name in files(e['episodio'])]

def ready(p):
    if not p.is_file() or p.stat().st_size==0:return False
    if p.suffix=='.pdf':
        with p.open('rb') as f:
            f.seek(max(0,p.stat().st_size-512))
            if b'%%EOF' not in f.read():return False
    return True

def doc(p):
    text=subprocess.check_output(['pdftotext',str(p),'-'],text=True)
    return [page for page in text.split('\x0c') if page.strip()]

def valid_maps(p,ix):
    pages=doc(p)
    dates=[]
    for page in pages:
        a=re.search(r'(\d\d/\d\d/\d{4})\s+(\d\d:\d\d)\s+\(UTC([+-]\d\d)\)',page)
        if not a:raise ValueError(f'{p}: rótulo local ausente')
        dates.append(f'{a[1]} {a[2]} {a[3]}')
    return list(x for x in ix if x not in dates),len(pages)

if __name__=='__main__':
    stop=time.monotonic()+2100
    while time.monotonic()<stop:
        absent=[p for p in expected() if not ready(p)]
        if not absent:break
        time.sleep(24)
    details=[];stats=[];released=[]
    for e in episodes:
        ep=e['episodio'];d=root/ep;dev=int(ep[1:])<=10
        left=pd.Timestamp(e['inicio'],tz='UTC');right=pd.Timestamp(e['fin_exclusivo'],tz='UTC')
        ix=pd.date_range(left,right,freq='h',inclusive='left')
        required=files(ep)
        released.extend(d/name for name in required if ready(d/name))
        for name in required:
            if not ready(d/name):details.append(f'{ep}: falta {name}.')
        if not ready(d/'serie_horaria_asuncion.csv') or not ready(d/'tabla_diaria_asuncion.csv'):continue
        m=pd.read_csv(d/'serie_horaria_asuncion.csv')
        daily=pd.read_csv(d/'tabla_diaria_asuncion.csv')
        assert pd.to_datetime(m.hora_utc,utc=True).equals(pd.Series(ix)),ep
        assert np.array_equal(m.hora_asuncion.to_numpy(),ix.tz_convert(zone).strftime('%Y-%m-%d %H:%M:%S%z')),ep
        assert daily.horas_episodio.sum()==len(ix),ep
        valid=daily['max_rapidez_bajo_1500m_03local_ms'].notna()
        assert (daily.loc[valid,'chorro_nocturno']==daily.loc[valid,'max_rapidez_bajo_1500m_03local_ms'].ge(12)).all(),ep
        assert daily.loc[~valid,'chorro_nocturno'].isna().all(),ep
        assert (daily['horas_calma']<=daily['horas_wrf']).all() and (daily['horas_inversion']<=daily['horas_con_diagnostico_inversion']).all()
        nmet=int(m.temperatura_wrf_c.count())
        npm=int(m.pm25_chimere_centro_ug_m3.count())
        assert daily.horas_pm25_simulado.sum()==npm
        ref_cols=[c for c in m if ('86218' in c or 'fiuna' in c or 'era5' in c)]
        if dev:
            assert ix[-1]<pd.Timestamp('2020-05-01',tz='UTC')
            assert len(ref_cols)>=7
            obst=m.temperatura_86218_c.count()
            obsrh=m.hr_86218_pct.count()
            obsp=m.pnm_86218_hpa.count()
            obsw=m.rapidez_86218_ms.count()
            obsd=m.direccion_86218_deg.count()
            pairs=m.pm25_fiuna_mediana_ug_m3.count(); principal=int(m.pm25_evaluacion_principal.eq(True).sum())
            era=m.capa_limite_era5_m.count()
        else:
            assert not ref_cols and 'pm25_estaciones_pareadas' not in m
            obst=obsrh=obsp=obsw=obsd=pairs=principal=era='—'
        map_ix=ix[::12].tz_convert(zone)
        expected_dates=[x.strftime('%d/%m/%Y %H:%M %z')[:-2] for x in map_ix]
        sizes=[]
        for kind in ['wrf','fnl']:
            path=d/f'mapas_{kind}_isobaras_12h.pdf'
            if ready(path):
                missing,n=valid_maps(path,expected_dates)
                sizes.append(n)
                if missing:details.append(f'{ep}: {kind.upper()} sin {len(missing)} mapas locales: {", ".join(missing)}.')
            else:sizes.append(0)
        if nmet!=len(ix):details.append(f'{ep}: faltan {len(ix)-nmet} horas WRF.')
        if ep!='E03' and len(ix)-npm>1:details.append(f'{ep}: faltan {len(ix)-npm} horas de PM₂,₅ de la celda central.')
        if int(valid.sum())<len(ix[ix.tz_convert(zone).hour==3]):details.append(f'{ep}: falta al menos un corte de las 03 locales.')
        jet=int(daily['chorro_nocturno'].eq(True).sum())
        stats.append((ep,len(ix),nmet,npm,*sizes,int(valid.sum()),jet,obst,obsrh,obsp,obsw,obsd,era,pairs,principal))
        print('VERIFICADO',ep,stats[-1][1:],flush=True)
    manifest=root/'rutas_entrega.txt'
    summary=root/'resumen_y_fallos.txt'
    x=['Paquete meteorológico E01–E15','',
       'Cobertura. Ventanas UTC de cada episodio con extremo final exclusivo. Las figuras, las tablas diarias y el campo hora_asuncion emplean America/Asuncion.',
       'Los mapas se tomaron a las 00 y 12 UTC y se rotularon en hora local. Isobaras de 2 hPa. La presión y la temperatura se suavizaron con σ≈30 km. Los terrenos por encima de 1.500 m quedaron en blanco.',
       'WRF usa la reducción hipsométrica de E10 para la presión al nivel del mar. FNL es el análisis NCEP GDAS/FNL de 0,25° (GDEX d083003), con dominio 45–10° S y 80–40° O.',
       'Altura-tiempo en la celda WRF más cercana a Silvio Pettirossi. Las series incluyen esa celda y la del centro de Asunción. Para las tablas diarias se usó el centro.',
       'Calma: rapidez a 10 m <1,5 m/s. Inversión: aumento de temperatura con base bajo 500 m en el diagnóstico previo. La dirección diaria corresponde al promedio vectorial de u y v.',
       'Chorro nocturno: máximo de rapidez de niveles WRF bajo 1.500 m a las 03 locales ≥12 m/s. Las fechas parciales sin 03 locales tienen el indicador vacío.',
       'PM₂,₅ diario: mediana y máximo de los estados superficiales de CHIMERE archivados para la celda central. Se indica cuántas horas aportan a cada día.',
       'E01–E10: estación OMM 86218 para temperatura, humedad, presión y viento. Se utilizó ERA5 como reanálisis de capa límite. Comparación PM₂,₅: estaciones LME–FIUNA 2–10, al menos seis lecturas válidas por hora, al menos cinco estaciones emparejadas, medianas en las mismas estaciones y media de dos estados consecutivos de CHIMERE. El indicador de evaluación principal excluye las primeras 24 h.',
       'E11–E15: exclusivamente WRF y CHIMERE en las series. Los mapas proceden de WRF y del análisis FNL de forzamiento.',
       'E10 conserva la entrega previa. Los mapas de la nueva carpeta reutilizan las láminas originales con rótulos locales. Se agregaron la tabla diaria, PM₂,₅ y las presentaciones en hora local.',
       '', 'Incidencias y límites de cobertura.',
       'E03: el último día meteorológico se conserva. El 12/09 se asigna a E04 para CHIMERE. Esto reduce la comparación química de E03 con respecto a una unión de ambos episodios.',
       'En las primeras y últimas fechas civiles de cada ventana solo se incluyen las horas dentro del episodio. El cambio de hora de E13 se trata con el huso de Asunción.',
       'Celdas vacías: horas ausentes, sin pares válidos o fuera de la ventana del episodio. La tabla de abajo cuantifica la disponibilidad.',
       'Procesamiento: se reintentaron ciclos NCAR transitorios y se completó la lectura de PM₂,₅ aplicando la conversión numérica del script original.',
       *details,
       '' if details else 'Sin fallos pendientes en la generación de los productos.',
       '', 'ep\thoras previstas\tWRF\tPM centro\tmapas WRF\tmapas FNL\t03 locales\tchorros\tT obs\tHR obs\tPNM obs\tvel obs\tdir obs\tERA5\tPM pares\tPM evaluación principal']
    x+=['\t'.join(map(str,row)) for row in stats]
    summary.write_text('\n'.join(x)+'\n',encoding='utf-8')
    manifest.write_text('\n'.join(str(p) for p in [summary,manifest,*released])+'\n',encoding='utf-8')
    print('ENTREGA',len(released),len(stats),'incidencias:',details,flush=True)
