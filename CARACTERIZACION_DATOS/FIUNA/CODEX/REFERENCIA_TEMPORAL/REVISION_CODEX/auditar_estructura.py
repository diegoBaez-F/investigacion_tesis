"""Auditoría independiente de muestras/ID, sin generar series corregidas."""
import argparse
import hashlib
from pathlib import Path
import numpy as np
import pandas as pd
import pytz

STEP = pd.Timedelta(minutes=5)
HOUR = 12*STEP
SPECS = {
    2019:[('primavera_2019','2019-10-08','2019-10-09',65,1,-1)],
    2020:[('otono_2020_enmascarado','2020-03-23','2020-03-24',5,13,1),
          ('primavera_2020','2020-10-02','2020-10-07',65,1,-1)],
    2021:[('otono_2021','2021-03-29','2021-03-30',-55,1,1),
          ('primavera_2021','2021-10-04','2021-10-05',65,1,-1)]}


def raw(path,yr):
    """Cada fila física conserva su número y los PM10 ambiguos, en texto."""
    with path.open(encoding='utf-8') as f:
        head=f.readline()
    cols='id date hour pm1 pm25 pm10 temp hum pres bat'.split()
    f=pd.read_csv(path,sep=';' if ';' in head else ',',names=cols,header=None,dtype=str)
    f['linea']=np.arange(1,len(f)+1)
    form='%d-%m-%Y' if yr==2019 else '%d/%m/%Y'
    f['t']=pd.to_datetime(f.date.str.strip()+' '+f.hour.str.strip(),format=form+' %H:%M',errors='coerce')
    f['id']=pd.to_numeric(f.id,errors='coerce')
    assert f.t.isna().equals(f.date.isna()|f.hour.isna()),path
    return f.dropna(subset=['t']).reset_index(drop=True)


def hashfile(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def reticula(s):
    grid=pd.date_range(s.min(),s.max(),freq=STEP)
    return s.duplicated().sum(),len(grid.difference(s))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('carbon',type=Path)
    p.add_argument('salida',type=Path)
    a=p.parse_args()
    a.salida.mkdir(parents=True,exist_ok=True)
    read=lambda n:pd.read_csv(a.carbon/'tablas'/f'{n}.tsv',sep='\t')
    blocks=read('bloques_compensatorios_22')
    events=read('ajustes_estacionales_red')
    check=[]
    clocks=[]
    amb=[]
    periodic=[]
    special=[]
    inventory=read('insumos_fuentes')
    integrity=[]
    zona=pytz.timezone('America/Asuncion')
    for x in inventory.itertuples():
        path=Path(x.ruta)
        present=path.is_file()
        match=present and path.stat().st_size==x.bytes and hashfile(path)==x.sha256
        integrity.append(dict(grupo=x.grupo,archivo=x.ruta,existe=present,igual=match))
        if x.grupo!='fiuna_raw_csv':continue
        assert match,path
        sid,year=x.identificador.split('_')
        year=int(year)
        f=raw(path,year)
        dt=f.t.diff().dt.total_seconds()/60
        di=f.id.diff()
        dtu=f.t.copy()
        for b in blocks[(blocks.estacion==sid)&(blocks.anio==year)].itertuples():
            ix=f.index[f.linea.eq(b.csv_line_inicio)][0]
            j=f.index[f.linea.eq(b.csv_line_fin)][0]
            assert j-ix+1==24 and (di.iloc[ix:j+2]==1).all()
            assert dt.at[ix]==65 and dt.at[j+1]==-55 and (dt.iloc[ix+1:j+1]==5).all()
            assert str(f.t.at[ix].date())==str(b.fecha)
            dtu.iloc[ix:j+1]-=HOUR
            stamps=f.t.iloc[ix-1:j+14]
            proposed=dtu.iloc[ix-1:j+14]
            ndup0,nhole0=reticula(stamps)
            ndup1,nhole1=reticula(proposed)
            assert (ndup0,nhole0,ndup1,nhole1)==(12,12,0,0)
            check.append(dict(estacion=sid,anio=year,linea_inicio=b.csv_line_inicio,
                linea_fin=b.csv_line_fin,n=len(f.iloc[ix:j+1]),antes_colisiones=ndup0,
                despues_colisiones=ndup1,antes_posiciones_vacias=nhole0,despues_posiciones_vacias=nhole1))
        off=np.full(len(f),4 if year==2019 else 3)
        for event,a0,a1,dmin,did,change in SPECS[year]:
            indexes=f.index[(f.t>=a0)&(f.t<a1)&dt.eq(dmin)&di.eq(did)]
            refs=events[(events.estacion==sid)&(events.evento==event)]
            assert len(refs)==1
            i=f.index[f.linea.eq(refs.iloc[0].csv_line_nueva)][0]
            assert i in indexes and int(f.id.at[i])==refs.iloc[0].id_nuevo
            off[i:]+=change
            for j in indexes:
                special.append(dict(estacion=sid,anio=year,evento=event,linea=f.linea.at[j],
                    t_previa=f.t.at[j-1],t_nueva=f.t.at[j],delta_min=dt.at[j],delta_id=di.at[j],
                    aplicado=j==i))
            if event=='otono_2020_enmascarado':
                clocks.append(dict(estacion=sid,anio=year,linea=f.linea.at[i],marca=f.t.at[i],
                    id_previo=f.id.at[i-1],id_nuevo=f.id.at[i],n_omitidos_en_ID=int(di.at[i]-1),
                    dmin_crudo=dt.at[i],dmin_candidato=dt.at[i]+60,
                    delta_pres=pd.to_numeric(f.pres,errors='coerce').diff().at[i],
                    delta_temp=pd.to_numeric(f.temp,errors='coerce').diff().at[i]))
        effective=dtu+pd.to_timedelta(off,unit='h')
        asu=f.t.dt.tz_localize(zona,ambiguous='NaT',nonexistent='NaT')
        integrity[-1].update(estacion=sid,anio=year,validas=len(f),perdida_civil=int(asu.isna().sum()),
            duplicados_civil=int(asu.dropna().duplicated().sum()),duplicados_candidato=int(effective.duplicated().sum()),
            filas_movidas_candidato=int((dtu!=f.t).sum()),
            retrocesos_candidato=int(effective.diff().lt(pd.Timedelta(0)).sum()))
        toks=f[f.pm10.str.count(r'\.').gt(1)]
        for r in toks.itertuples():
            assert pd.notna(r.pm10)
            import re
            assert re.fullmatch(r'\d\.\d{3}\.\d{3}',r.pm10)
            amb.append(dict(estacion=sid,anio=year,linea=r.linea,id=r.id,marca=r.t,
                            token=r.pm10,candidato=r.pm10.replace('.','',1),humedad=r.hum))
        if year==2020:
            t=pd.DatetimeIndex(f.t).drop_duplicates().sort_values()
            ds=pd.Series(t,index=t).diff()/STEP
            a3=t[(ds==4).to_numpy()]
            nov=a3[a3.month==11]
            nov_all=t[t.month==11]
            for mark in nov:
                regular_fwd=pd.date_range(mark,periods=6,freq=STEP).isin(t).all()
                regular_bwd=pd.date_range(mark-9*STEP,periods=6,freq=STEP).isin(t).all()
                if regular_fwd and regular_bwd and mark+9*STEP in nov_all and mark+9*STEP in a3:
                    periodic.append(dict(estacion=sid,primer_presente_posterior=mark,
                                         siguiente_ciclo=mark+9*STEP))
    for n,r in [('integridad_insumos',integrity),('bloques_verificados',check),('cortes_verificados',special),
                ('marzo2020_id',clocks),('tokens_pm10',amb),('noviembre2020_ciclos',periodic)]:
        pd.DataFrame(r).to_csv(a.salida/(n+'.tsv'),sep='\t',index=False)
    assert len(check)==22 and len(amb)==94 and len(clocks)==11
    print(pd.DataFrame(integrity).groupby('grupo')[['existe','igual']].agg(['sum','count']))
    print(pd.DataFrame(integrity)[['perdida_civil','duplicados_civil','duplicados_candidato','retrocesos_candidato']].sum())
    print(pd.DataFrame(amb).candidato.astype(float).agg(['min','max']))
    print(pd.DataFrame(special).groupby(['evento','aplicado']).size())
    print(pd.DataFrame(periodic).groupby('estacion').size())

if __name__=='__main__':
    main()
