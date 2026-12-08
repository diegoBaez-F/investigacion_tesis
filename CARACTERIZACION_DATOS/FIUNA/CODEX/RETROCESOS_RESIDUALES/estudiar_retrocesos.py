"""Reconcilia los 39 retrocesos candidatos con los expedientes de duplicados."""
import argparse
from collections import defaultdict
from pathlib import Path
import sys

sys.dont_write_bytecode = True

import numpy as np
import pandas as pd

FIELDS = "pm1 pm25 pm10 temp hum pres bat".split()
MINUTE = pd.Timedelta(minutes=1)


def negatives(frame, column):
    dt = frame[column].diff().lt(pd.Timedelta(0)).to_numpy()
    return [(a,b) for i in np.flatnonzero(dt) for a,b in
            [(int(frame.linea.iloc[i-1]),int(frame.linea.iloc[i]))]]


def consolidate(frame, numeric):
    """Primera aparición de la marca con el mismo vector decimal y patrón ausente."""
    groups = defaultdict(list)
    for r in frame[frame.alt.duplicated(keep=False)&frame.id.notna()].itertuples():
        source = tuple(getattr(r,key) for key in FIELDS)
        vals = tuple(numeric(v) for v in source)
        # Un token presente sin interpretación numérica no equivale a un campo ausente.
        if any(v is None and pd.notna(raw) for raw,v in zip(source,vals)):
            continue
        if any(v is not None for v in vals):
            groups[(r.alt,vals)].append(r)
    complete, partial, origins = {}, {}, {}
    for (_, vals), series in groups.items():
        if len({r.id for r in series})<2:
            continue
        first, *others = series
        origins[int(first.linea)] = [(int(r.linea),int(r.id)) for r in series]
        bucket = partial if None in vals else complete
        bucket.update({int(r.linea):int(first.linea) for r in others})
    kept = frame[~frame.linea.isin(complete.keys() | partial.keys())].copy()
    return kept, complete, partial, origins


def load_references(codex, read):
    old = codex/"REFERENCIA_TEMPORAL/REVISION_CODEX/tablas"
    counts = read(old/"integridad_insumos.tsv").query("grupo == 'fiuna_raw_csv'")
    counts = {(r.estacion,int(r.anio)):int(r.retrocesos_candidato) for r in counts.itertuples()}
    residual = codex/"DUPLICADOS_RESIDUALES"
    rachas = codex/"MARCAS_TEMPORALES_REPETIDAS"
    same = codex/"DUPLICADOS_IDENTICOS"
    complete = read(same/"FILAS_COINCIDENTES.tsv")
    drop = {key:set(g.sort_values("linea").groupby("grupo").tail(-1).linea)
            for key,g in complete.groupby(["estacion","anio"],sort=False)}
    bounds = read(same/"SECUENCIAS.tsv").query("bloque_completo == True")
    archived_pairs = []
    for row in read(same/"SECUENCIAS.tsv").itertuples():
        for k,name in enumerate(row.grupos.split(",")):
            archived_pairs.append((row.estacion,row.anio,row.primera_A+k,row.primera_B+k,name))
    archived_pairs = pd.DataFrame(archived_pairs,columns=["estacion","anio","a","b","grupo"]).drop_duplicates()
    assert len(counts)==32 and sum(counts.values())==39
    return dict(counts=counts, complete_drop=drop, complete_sequences=bounds,
                complete_pairs=archived_pairs,
                rachas=read(rachas/"GRUPOS.tsv"),
                residual_cuts=read(residual/"RETROCESOS_VINCULADOS.tsv"),
                residual_pairs=read(residual/"PARES.tsv"),
                e052=read(residual/"E052/COLISIONES_Y_HUECOS_E052.tsv"))


def select(frame,key):
    return frame[frame.estacion.eq(key[0])&frame.anio.eq(key[1])]


def references_for_edge(ref,key,a,b):
    links = []
    for r in select(ref["residual_cuts"],key).itertuples():
        if (r.fila_anterior,r.fila_nueva)==(a,b):
            links.append(f"DUPLICADOS_RESIDUALES/{r.evento}")
    for r in select(ref["complete_sequences"],key).itertuples():
        if r.ultima_A<=a<b<=r.primera_B:
            links.append(f"DUPLICADOS_IDENTICOS/bloque:{r.grupos}")
    # Una racha se vincula por contacto con los extremos del retroceso.
    for r in select(ref["rachas"],key).itertuples():
        if any(r.linea_inicial<=line<=r.linea_final for line in [a,b]):
            links.append(f"MARCAS_TEMPORALES_REPETIDAS/{r.grupo}")
    for r in select(ref["complete_pairs"],key).itertuples():
        if r.a<=a and b<=r.b:
            links.append(f"DUPLICADOS_IDENTICOS/{r.grupo}")
    for r in select(ref["residual_pairs"],key).itertuples():
        if r.fila_a<=a and b<=r.fila_b:
            links.append(f"DUPLICADOS_RESIDUALES/{r.evento}:{r.grupo}")
    return list(dict.fromkeys(links))


def number(x):
    return int(x) if pd.notna(x) else None


def edge_data(indexed,a,b,column):
    first,last=indexed.loc[a],indexed.loc[b]
    return dict(fila_anterior=a,fila_nueva=b,id_anterior=number(first.id),id_nuevo=number(last.id),
                delta_id=number(last.id-first.id),utc_anterior=first[column],utc_nueva=last[column],
                delta_min=(last[column]-first[column])/MINUTE,
                reloj_anterior=first.t,reloj_nuevo=last.t,delta_reloj_min=(last.t-first.t)/MINUTE)


def examine(codex,out):
    temporal=codex/"REFERENCIA_TEMPORAL"
    sys.path.insert(0,str(temporal/"REVISION_CODEX"))
    sys.path.insert(0,str(codex/"DUPLICADOS_IDENTICOS"))
    import auditar_estructura as audit
    from estudiar_duplicados import reconstruct, read_tsv, numeric

    ref=load_references(codex,read_tsv)
    tables=temporal/"tablas"
    files=read_tsv(tables/"insumos_fuentes.tsv").query("grupo == 'fiuna_raw_csv'")
    blocks,events=(read_tsv(tables/f"{name}.tsv") for name in ["bloques_compensatorios_22","ajustes_estacionales_red"])
    pm10=pd.read_csv(codex/"VALORES_AMBIGUOS_PM10/REGISTROS_AMBIGUOS.tsv",sep="\t",
                     dtype={"token":str,"candidato":str})
    counts, ledger, survivors, contexts = [], [], [], []
    n_normalized=0
    for src in files.itertuples():
        station,yr=src.identificador.split("_")
        year=int(yr)
        key=station,year
        path=Path(src.ruta)
        assert audit.hashfile(path)==src.sha256
        f=audit.raw(path,year)
        f["vigente"]=reconstruct(f,station,year,blocks,events,audit)
        f["alt"]=f.vigente.copy()
        f["pm10_original"]=f.pm10
        for r in select(pm10,key).itertuples():
            i=f.index[f.linea.eq(r.fila)][0]
            assert f.pm10.at[i]==r.token and f.id.at[i]==r.id and f.vigente.at[i]==pd.Timestamp(r.utc)
            candidate=r.token.replace(".","",1)
            assert numeric(candidate)==numeric(r.candidato)
            f.at[i,"pm10"]=candidate
            n_normalized+=1
        if key==("Estacion11",2019):
            move=f.linea.isin(ref["e052"].fila_movida)
            f.loc[move,"alt"]-=audit.HOUR
            assert f.loc[move,"alt"].tolist()==pd.to_datetime(ref["e052"].marca_recuperada).tolist()
        old=negatives(f,"vigente")
        after_e052=negatives(f,"alt")
        assert len(old)==ref["counts"][key]
        kept,complete,partial,origins=consolidate(f,numeric)
        assert set(complete)==ref["complete_drop"].get(key,set()),key
        exact_only=f[~f.linea.isin(complete)]
        after_complete=negatives(exact_only,"alt")
        final=negatives(kept,"alt")
        counts.append(dict(estacion=station,anio=year,retrocesos_originales=len(old),tras_e052=len(after_e052),
                           tras_consolidar_completas=len(after_complete),tras_consolidar_ambas=len(final),
                           filas_consolidadas_completas=len(complete),filas_consolidadas_parciales=len(partial)))
        indexed=f.set_index("linea",drop=False)
        edges={}
        for a,b in old:
            name=f"R{len(ledger)+len(edges)+1:02d}"
            edges[(a,b)]=dict(retroceso=name,estacion=station,anio=year,
                **edge_data(indexed,a,b,"vigente"),cotejo_previo=" | ".join(references_for_edge(ref,key,a,b)),
                delta_tras_e052_min=(indexed.at[b,"alt"]-indexed.at[a,"alt"])/MINUTE,
                representante_fila_anterior=complete.get(a,partial.get(a,a)),
                representante_fila_nueva=complete.get(b,partial.get(b,b)),
                nuevos_enlaces=[])
        for a,b in final:
            caused=[row for (start,end),row in edges.items() if a<=start and end<=b]
            assert caused, (key,a,b)
            names=",".join(row["retroceso"] for row in caused)
            name=f"S{len(survivors)+1:02d}"
            links=[row["cotejo_previo"] for row in caused if row["cotejo_previo"]]
            status="vinculado" if links else "pendiente"
            for row in caused:
                row["nuevos_enlaces"].append(name)
            survivors.append(dict(enlace=name,origen=names,estacion=station,anio=year,
                **edge_data(indexed,a,b,"alt"),estado=status,cotejo_previo=" | ".join(dict.fromkeys(links))))
        for pair,row in edges.items():
            if row["nuevos_enlaces"]:
                status="persiste_mismo_par" if pair in final else "persiste_en_enlace_ampliado"
            elif pair not in after_e052:
                status="resuelto_por_E052"
            else:
                status="resuelto_al_consolidar"
            row["estado"]=status
            row["nuevos_enlaces"]=",".join(row["nuevos_enlaces"])
            ledger.append(row)
            if not row["cotejo_previo"]:
                a,b=pair
                lo,hi=a-6,b+12
                view=f[f.linea.between(lo,hi)].copy()
                cases = view.linea
                physical = path.read_text(encoding="utf-8").splitlines()
                view["texto_csv_original"]=[physical[i-1] for i in cases]
                view["delta_vigente_min"]=(f.vigente.diff()/MINUTE).reindex(view.index)
                view["delta_alt_min"]=(f.alt.diff()/MINUTE).reindex(view.index)
                view["delta_id"]=f.id.diff().reindex(view.index)
                view["representante"]=[complete.get(i,partial.get(i,i)) for i in cases]
                view["procedencia"]=[",".join(f"{line}:{rid}" for line,rid in origins.get(i,[])) for i in cases]
                view.insert(0,"retroceso",row["retroceso"])
                contexts.append(view[["retroceso","linea","id","t","vigente","alt","delta_id","delta_vigente_min",
                    "delta_alt_min",*FIELDS,"pm10_original","representante","procedencia","texto_csv_original"]])
    assert n_normalized==94 and len(ledger)==39
    for name,data in [("BALANCE",counts),("RETROCESOS_39",ledger)]:
        pd.DataFrame(data).to_csv(out/f"{name}.tsv",sep="\t",index=False)
    edge_columns = ["enlace","origen","estacion","anio","fila_anterior","fila_nueva","id_anterior","id_nuevo",
                    "delta_id","utc_anterior","utc_nueva","delta_min","reloj_anterior","reloj_nuevo",
                    "delta_reloj_min","estado","cotejo_previo"]
    pd.DataFrame(survivors,columns=edge_columns).to_csv(out/"ENLACES_REMANENTES.tsv",sep="\t",index=False)
    if contexts:
        pd.concat(contexts,ignore_index=True).to_csv(out/"VECINDADES_NUEVAS.tsv",sep="\t",index=False)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--codex",type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument("--salida",type=Path,default=Path(__file__).resolve().parent)
    a=p.parse_args()
    a.salida.mkdir(parents=True,exist_ok=True)
    examine(a.codex,a.salida)


if __name__=="__main__":
    main()
