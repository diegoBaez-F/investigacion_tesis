"""Construye el intermedio FIUNA v1 exclusivamente desde CSV y expedientes aprobados."""
import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path
import platform
import sys

sys.dont_write_bytecode = True

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

FIELDS = "pm1 pm25 pm10 temp hum pres bat".split()
NUMERIC = {k: pa.decimal128(18, 6) for k in FIELDS}
STEP = pd.Timedelta(minutes=5)
ASSIGN = {"M021","M023","M028","M030"}
UTC = pa.timestamp("ns", "UTC")
NAIVE = pa.timestamp("ns")


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream,"sha256").hexdigest()


def select(data, station, year):
    return data[data.estacion.eq(station) & data.anio.eq(year)]


def references(codex):
    temporal = codex/"REFERENCIA_TEMPORAL"
    sys.path[:0] = [str(temporal/"REVISION_CODEX"),str(codex/"DUPLICADOS_IDENTICOS")]
    import auditar_estructura as audit
    from estudiar_duplicados import reconstruct, numeric, read_tsv

    ref = temporal/"tablas"
    duplicates = codex/"DUPLICADOS_IDENTICOS"
    residual = codex/"DUPLICADOS_RESIDUALES"
    runs = codex/"MARCAS_TEMPORALES_REPETIDAS"
    paths = {
        "fuentes":ref/"insumos_fuentes.tsv", "bloques":ref/"bloques_compensatorios_22.tsv",
        "eventos":ref/"ajustes_estacionales_red.tsv",
        "pm10":codex/"VALORES_AMBIGUOS_PM10/REGISTROS_AMBIGUOS.tsv",
        "vacios":codex/"FECHAS_AUSENTES/FILAS_SIN_FECHA.tsv",
        "identicos":duplicates/"FILAS_COINCIDENTES.tsv",
        "residuales":residual/"PARES.tsv", "e052":residual/"E052/COLISIONES_Y_HUECOS_E052.tsv",
        "rachas":runs/"GRUPOS.tsv", "filas_rachas":runs/"REGISTROS.tsv",
        "m032":runs/"IGUALDADES_PARCIALES.tsv",
        "auditar_estructura":temporal/"REVISION_CODEX/auditar_estructura.py",
        "estudiar_duplicados":duplicates/"estudiar_duplicados.py",
    }
    tables = {k:read_tsv(v) for k,v in paths.items() if v.suffix==".tsv"}
    tables["pm10"] = pd.read_csv(paths["pm10"],sep="\t",dtype={"token":str,"candidato":str})
    tables["filas_rachas"] = tables["filas_rachas"].merge(
        tables["rachas"][["grupo","estacion","anio"]],on="grupo",validate="many_to_one")
    tables["fuentes"] = tables["fuentes"].query("grupo=='fiuna_raw_csv'").reset_index(drop=True)
    tables["fuentes"]["fuente_id"] = np.arange(1,len(tables["fuentes"])+1)
    return tables, paths, audit, reconstruct, numeric


def write(out, filename, table):
    path = out/filename
    path.parent.mkdir(parents=True,exist_ok=True)
    pq.write_table(table,path,compression="zstd",compression_level=3,
                   use_dictionary=True,write_statistics=True,row_group_size=131072)


def arrow(frame, types):
    arrays = []
    for name, dtype in types.items():
        column = frame[name]
        if name in NUMERIC:
            array = pc.cast(pa.array(column, type=pa.string(), from_pandas=True),dtype)
        else:
            array = pa.array(column,type=dtype,from_pandas=True)
        arrays.append(array)
    return pa.Table.from_arrays(arrays,names=list(types))


def original_bytes(path):
    with path.open("rb") as file:
        lines = file.readlines()
    lengths = np.fromiter((len(line) for line in lines),dtype=np.int32,count=len(lines))
    offsets = np.cumsum(lengths,dtype=np.int64)-lengths
    return lines,lengths,offsets


def pair_key(left,right):
    return tuple(sorted((int(left),int(right))))


def archive_pairs(tables, station, year):
    full = select(tables["identicos"],station,year)
    complete = set()
    for _, block in full.groupby("grupo"):
        first, *others = sorted(block.linea)
        complete.update(pair_key(first,r) for r in others)
    residual = select(tables["residuales"],station,year)
    comparable = residual[residual.n_variables_distintas.eq(0)&residual.ausencia_asimetrica.isna()]
    # El triplete incluye el par 2–3. La procedencia se expresa desde la primera fila.
    partial = {(int(g.fila_a.min()),int(row))
               for _,g in comparable.groupby("grupo")
               for row in set(g.fila_a)|set(g.fila_b) if row!=g.fila_a.min()}
    if (station,year)==("Estacion11",2020):
        for row in tables["m032"].itertuples():
            a,b = map(int,row.lineas.split(","))
            partial.add(pair_key(a,b))
    return complete, partial


def add_clock(f,station,year,tables,audit,reconstruct):
    f["utc_revision"] = reconstruct(f,station,year,tables["bloques"],tables["eventos"],audit)
    f["utc_candidata"] = f.utc_revision
    f["bloque_compensatorio"] = None
    original = f.t.copy()
    for block in select(tables["bloques"],station,year).itertuples():
        mask = f.linea.between(block.csv_line_inicio,block.csv_line_fin)
        assert mask.sum()==block.n_registros_bloque
        original.loc[mask] -= audit.HOUR
        f.loc[mask,"bloque_compensatorio"] = f"{station}/{year}/{block.csv_line_inicio}"
    if (station,year)==("Estacion11",2019):
        e052=tables["e052"]
        mask=f.linea.isin(e052.fila_movida)
        assert f.loc[mask,"utc_revision"].tolist()==pd.to_datetime(e052.marca_antes_duplicada).tolist()
        f.loc[mask,"utc_candidata"] -= audit.HOUR
        original.loc[mask] -= audit.HOUR
        assert f.loc[mask,"utc_candidata"].tolist()==pd.to_datetime(e052.marca_recuperada).tolist()
        f.loc[mask,"bloque_compensatorio"]="E052"
    f["utc_menos_reloj_min"]=(f.utc_candidata-f.t).dt.total_seconds().div(60).astype("int16")
    return f


def apply_runs(f, station, year, tables):
    archive = select(tables["filas_rachas"],station,year).set_index("linea")
    runs = select(tables["rachas"],station,year)
    f["grupo_racha"] = None
    f["utc_ancla_anterior"] = pd.NaT
    f["utc_ancla_posterior"] = pd.NaT
    f["utc_asignada"] = f.utc_candidata
    if archive.empty:
        return
    assert archive.index.is_unique
    by_line = f.set_index("linea")
    known = by_line.loc[archive.index]
    assert known.id.tolist()==archive.id.tolist()
    assert known.utc_candidata.tolist()==pd.to_datetime(archive.utc).tolist()
    occupied = f.utc_candidata.value_counts()
    all_proposals=[]
    for g in runs.itertuples():
        r = archive[archive.grupo.eq(g.grupo)]
        assert len(r)==g.n
        block=f.linea.isin(r.index)
        f.loc[block,"grupo_racha"] = g.grupo
        f.loc[block,"utc_ancla_anterior"] = pd.to_datetime(r.utc_izquierda).to_numpy()
        f.loc[block,"utc_ancla_posterior"] = pd.to_datetime(r.utc_derecha).to_numpy()
        if g.grupo not in ASSIGN:
            f.loc[block,"utc_asignada"] = pd.NaT
            continue
        left = pd.Timestamp(g.marca_previa)+STEP*(known.loc[r.index,"id"]-g.id_previo)
        right = pd.Timestamp(g.marca_posterior)+STEP*(known.loc[r.index,"id"]-g.id_posterior)
        assert by_line.loc[g.linea_inicial-1,"utc_candidata"]==pd.Timestamp(g.marca_previa)
        assert by_line.loc[g.linea_final+1,"utc_candidata"]==pd.Timestamp(g.marca_posterior)
        assert by_line.loc[g.linea_inicial-1,"id"]==g.id_previo
        assert by_line.loc[g.linea_final+1,"id"]==g.id_posterior
        assert g.compatible_dos_anclas_sin_colision and left.equals(right)
        assert left.tolist()==pd.to_datetime(r.utc_izquierda).tolist()
        assert left.diff().iloc[1:].eq(STEP).all() and left.is_unique
        inner = known.loc[r.index,"utc_candidata"].value_counts()
        assert all(occupied.get(t,0)==inner.get(t,0) for t in left)
        all_proposals.extend(left)
        f.loc[block,"utc_asignada"] = left.to_numpy()
    assert len(all_proposals)==len(set(all_proposals))


def consolidate(f, numeric, expected_complete, expected_partial):
    # Se conserva toda fila física. representante indica igualdad de contenido, no orden temporal.
    groups=defaultdict(list)
    is_candidate=f.utc_candidata.duplicated(keep=False)
    for row in f[is_candidate].itertuples():
        raw=tuple(getattr(row,k) for k in FIELDS)
        vals=tuple(numeric(v) for v in raw)
        assert not any(v is None and pd.notna(t) for t,v in zip(raw,vals))
        if not any(v is not None for v in vals):
            continue
        # Una asignación por dos anclas no se confunde con otra posición de la misma racha.
        domain = row.grupo_racha if pd.isna(row.utc_asignada) else None
        time = row.utc_candidata if domain else row.utc_asignada
        groups[(domain,time,vals)].append(row)
    complete, partial = set(), set()
    f["representante_uid"] = f.fila_uid
    f["tipo_consolidacion"] = None
    lookup = f.set_index("linea").fila_uid
    for (_,_,vals), records in groups.items():
        if len(records)==1:
            continue
        first, *others=records
        for row in others:
            pair = pair_key(first.linea,row.linea)
            target = partial if None in vals else complete
            target.add(pair)
            i = row.Index
            f.loc[i,"representante_uid"] = lookup.at[first.linea]
            f.loc[i,"tipo_consolidacion"] = "parcial" if None in vals else "completa"
    assert complete==expected_complete,dict(extra=sorted(complete-expected_complete),falta=sorted(expected_complete-complete))
    assert partial==expected_partial,dict(extra=sorted(partial-expected_partial),falta=sorted(expected_partial-partial))


A_TYPES = dict(fila_uid=pa.int64(),fuente_id=pa.int16(),linea=pa.int32(),byte_inicio=pa.int64(),
    longitud_bytes=pa.int32(),id=pa.int64(),marca_original=NAIVE,utc_candidata=UTC,utc_asignada=UTC,
    destino=pa.string(),representante_uid=pa.int64(),tipo_consolidacion=pa.string(),
    pm10_normalizado=pa.bool_(),bloque_compensatorio=pa.string(),utc_menos_reloj_min=pa.int16(),
    grupo_racha=pa.string(),mascara_disponibilidad=pa.uint8())
B_TYPES = dict(fila_uid=pa.int64(),estacion=pa.string(),anio_csv=pa.int16(),id=pa.int64(),
    marca_original=NAIVE,utc_candidata=UTC,utc_asignada=UTC,grupo_racha=pa.string(),
    pm10_normalizado=pa.bool_(),mascara_disponibilidad=pa.uint8(),**NUMERIC)
C_TYPES = dict(**B_TYPES,representante_uid=pa.int64(),tipo_consolidacion=pa.string(),
               utc_ancla_anterior=UTC,utc_ancla_posterior=UTC)
E_TYPES = dict(fila_uid=pa.int64(),decision=pa.string(),referencia=pa.string(),texto_anterior=pa.string(),
               texto_posterior=pa.string(),utc_revision=UTC,utc_candidata=UTC,utc_asignada=UTC,
               representante_uid=pa.int64())


def events_for_rows(f, edits):
    changed = []
    def record(row, action, ref, before=None, after=None):
        changed.append(dict(fila_uid=row.fila_uid,decision=action,referencia=ref,
            texto_anterior=before,texto_posterior=after,utc_revision=row.utc_revision,
            utc_candidata=row.utc_candidata,utc_asignada=row.utc_asignada,representante_uid=row.representante_uid))
    normalized = {r.fila:(r.token,r.token.replace(".","",1)) for r in edits.itertuples()}
    flags = (f.pm10_normalizado | f.bloque_compensatorio.notna() | f.grupo_racha.notna()
             | f.tipo_consolidacion.notna())
    for row in f[flags].itertuples():
        if row.pm10_normalizado:
            record(row,"normalizacion_pm10","VALORES_AMBIGUOS_PM10",*normalized[row.linea])
        if row.bloque_compensatorio is not None:
            record(row,"compensacion_horaria",row.bloque_compensatorio)
        if row.grupo_racha is not None:
            record(row,"racha_dos_anclas" if row.grupo_racha in ASSIGN else "racha_indeterminada",row.grupo_racha)
        if row.tipo_consolidacion is not None:
            record(row,"consolidacion_"+row.tipo_consolidacion,"igualdad_exacta")
    return changed


def process_file(src, tables, audit, reconstruct, numeric):
    station,year=src.identificador.split("_")
    year=int(year)
    path=Path(src.ruta)
    assert sha(path)==src.sha256 and path.stat().st_size==src.bytes
    lines,lengths,offsets=original_bytes(path)
    f=audit.raw(path,year)
    missing=sorted(set(range(1,len(lines)+1))-set(f.linea))
    blank=select(tables["vacios"],station,year)
    assert missing==blank.linea.tolist()
    assert all(lines[i-1].rstrip(b"\r\n")==b";;;;;;;;;" for i in missing)
    f["fila_uid"]=src.fuente_id*1_000_000+f.linea
    f["fuente_id"]=src.fuente_id
    f["estacion"],f["anio_csv"]=station,year
    f["byte_inicio"],f["longitud_bytes"]=offsets[f.linea-1],lengths[f.linea-1]
    f["mascara_disponibilidad"]=np.zeros(len(f),dtype=np.uint8)
    edits=select(tables["pm10"],station,year)
    f["pm10_normalizado"]=False
    indexed=f.set_index("linea")
    for e in edits.itertuples():
        assert indexed.at[e.fila,"pm10"]==e.token and indexed.at[e.fila,"id"]==e.id
        value=e.token.replace(".","",1)
        assert numeric(value)==numeric(e.candidato)
        mask=f.linea.eq(e.fila)
        f.loc[mask,"pm10"]=value
        f.loc[mask,"pm10_normalizado"]=True
    for bit, key in enumerate(FIELDS):
        f["mascara_disponibilidad"] |= f[key].notna().to_numpy(dtype=np.uint8) << bit
    add_clock(f,station,year,tables,audit,reconstruct)
    assert f.set_index("linea").loc[edits.fila,"utc_revision"].tolist()==pd.to_datetime(edits.utc).tolist()
    apply_runs(f,station,year,tables)
    consolidate(f,numeric,*archive_pairs(tables,station,year))
    f["marca_original"]=f.t
    regular=f.utc_asignada.notna()
    keep=f.representante_uid.eq(f.fila_uid)
    f["destino"]=np.select([~regular,keep],["C","B"],default="B_vinculada")
    b=f[regular&keep]
    c=f[~regular]
    # Toda fila con contenido tiene una salida o apunta a un representante verificable.
    assert b.utc_asignada.is_monotonic_increasing and b.utc_asignada.is_unique
    assert b.utc_asignada.astype("int64").mod(STEP.value).eq(0).all()
    assert c.utc_asignada.isna().all() and not c.grupo_racha.isna().any()
    assert set(f.loc[regular,"representante_uid"]).issubset(b.fila_uid)
    assert set(c.representante_uid).issubset(c.fila_uid)
    a=arrow(f,A_TYPES)
    if missing:
        void=pd.DataFrame([{k:None for k in A_TYPES} for _ in missing])
        void["fila_uid"]=src.fuente_id*1_000_000+np.asarray(missing)
        void["fuente_id"],void["linea"]=src.fuente_id,missing
        void["byte_inicio"],void["longitud_bytes"]=offsets[np.asarray(missing)-1],lengths[np.asarray(missing)-1]
        void["destino"],void["pm10_normalizado"]="vacia",False
        a=pa.concat_tables([a,arrow(void,A_TYPES)]).sort_by("linea")
    decision_rows=events_for_rows(f,edits)
    for i in missing:
        decision_rows.append(dict(fila_uid=src.fuente_id*1_000_000+i,decision="fila_vacia",
            referencia="FECHAS_AUSENTES"))
    counts=dict(estacion=station,anio_csv=year,fuente_id=src.fuente_id,filas_fisicas=len(lines),
        vacias=len(missing),filas_con_contenido=len(f),pm10_normalizados=int(f.pm10_normalizado.sum()),
        compensadas=int(f.bloque_compensatorio.notna().sum()),
        bloques=int(f.bloque_compensatorio.nunique()),
        rachas=int(f.grupo_racha.nunique()),filas_rachas_asignadas=int(f.grupo_racha.isin(ASSIGN).sum()),
        rachas_asignadas=int(f.loc[f.grupo_racha.isin(ASSIGN),"grupo_racha"].nunique()),
        B=len(b),B_vinculadas=int((regular&~keep).sum()),C_fisicas=len(c),
        C_representantes_numericos=int(c.representante_uid.eq(c.fila_uid).sum()),
        completas=int(f.tipo_consolidacion.eq("completa").sum()),
        parciales_B=int(f.loc[regular,"tipo_consolidacion"].eq("parcial").sum()),
        parciales_C=int(c.tipo_consolidacion.eq("parcial").sum()))
    assert counts["filas_fisicas"]==counts["vacias"]+counts["B"]+counts["B_vinculadas"]+counts["C_fisicas"]
    b_table=arrow(b,B_TYPES)
    c_table=arrow(c,C_TYPES)
    # Valida que la presencia de cada campo coincida con la máscara de la fuente.
    for bit,key in enumerate(FIELDS):
        for product in [b_table,c_table]:
            mask=product["mascara_disponibilidad"].to_numpy()
            assert np.array_equal((mask>>bit)&1,pc.is_valid(product[key]).to_numpy())
    return a,b_table,c_table,decision_rows,counts


def grid(b):
    observed=b["utc_asignada"].cast(pa.int64()).to_numpy()
    assert np.all(np.diff(observed)>0) and np.all(observed%STEP.value==0)
    marks=np.arange(observed[0],observed[-1]+STEP.value,STEP.value,dtype="int64")
    positions = np.searchsorted(marks,observed)
    assert np.array_equal(marks[positions],observed)
    ptr=np.full(len(marks),-1,dtype=np.int64)
    ptr[positions]=np.arange(len(observed),dtype=np.int64)
    take=pa.array(ptr,mask=ptr<0)
    fields=["fila_uid","mascara_disponibilidad",*FIELDS]
    result=pa.table({"utc":pa.array(marks,type=UTC),"hay_observacion":pa.array(ptr>=0),
                     **{k:pc.take(b[k],take) for k in fields}})
    observed_only=result.filter(result["hay_observacion"])
    assert all(observed_only[k].combine_chunks().equals(b[k].combine_chunks()) for k in fields)
    assert all(result[k].null_count>=len(marks)-len(observed) for k in fields)
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--codex",type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument("--salida",type=Path,required=True)
    args=parser.parse_args()
    out=args.salida
    out.mkdir(parents=True,exist_ok=False)
    tables,paths,audit,reconstruct,numeric=references(args.codex)
    assert len(tables["fuentes"])==32
    balance,limits,changes,c_tables=[],[],[],[]
    by_station=defaultdict(list)
    for src in tables["fuentes"].itertuples():
        a,b,c,event_rows,counts=process_file(src,tables,audit,reconstruct,numeric)
        write(out,f"A/filas_{src.fuente_id:02d}.parquet",a)
        by_station[counts["estacion"]].append((counts["anio_csv"],b))
        balance.append(counts)
        changes.extend(event_rows)
        if c.num_rows:
            c_tables.append(c)
        print(src.identificador, counts["filas_fisicas"],counts["B"], counts["C_fisicas"], flush=True)
    for station,parts in by_station.items():
        b=pa.concat_tables([p for _,p in sorted(parts)])
        # Las partes se unen en orden físico anual, antes de cualquier ordenación.
        d=grid(b)
        write(out,f"B/{station}.parquet",b)
        write(out,f"D/{station}.parquet",d)
        limits.append(dict(estacion=station,utc_desde=d["utc"][0].as_py(),utc_hasta=d["utc"][-1].as_py(),
            posiciones=d.num_rows,observadas=b.num_rows,vacias=d.num_rows-b.num_rows,
            observadas_con_algun_campo_nulo=int(pc.sum(pc.less(b["mascara_disponibilidad"],127)).as_py())))
    write(out,"A/fuentes.parquet",pa.Table.from_pandas(tables["fuentes"],preserve_index=False))
    write(out,"C/indeterminadas.parquet",pa.concat_tables(c_tables))
    changes=pd.DataFrame(changes,columns=list(E_TYPES)).sort_values(["fila_uid","decision"])
    write(out,"E/operaciones.parquet",arrow(changes,E_TYPES))
    for k in ["bloques","eventos","e052","rachas","m032"]:
        write(out,f"E/{k}.parquet",pa.Table.from_pandas(tables[k],preserve_index=False))
    balance=pd.DataFrame(balance)
    limits=pd.DataFrame(limits)
    balance.to_csv(out/"BALANCE_REGISTROS.tsv",sep="\t",index=False)
    limits.to_csv(out/"LIMITES_RETICULA.tsv",sep="\t",index=False)
    sums={k:int(v) for k,v in balance.select_dtypes("number").sum().items()
          if k not in {"anio_csv","fuente_id"}}
    expected=dict(filas_fisicas=2901003,vacias=72,filas_con_contenido=2900931,pm10_normalizados=94,
        compensadas=534,bloques=23,rachas=40,filas_rachas_asignadas=33,rachas_asignadas=4,
        completas=1432,parciales_B=188,parciales_C=3)
    manifest=dict(version="fiuna_intermedio_propio_v1",python=platform.python_version(),
        pandas=pd.__version__,numpy=np.__version__,pyarrow=pa.__version__,totales=sums,
        reticula={k:int(v) for k,v in limits.select_dtypes("number").sum().items()},
        diferencias_expectativas={k:dict(esperado=v,observado=sums[k]) for k,v in expected.items() if sums[k]!=v},
        insumos={k:dict(ruta=str(p),sha256=sha(p)) for k,p in paths.items()})
    (out/"MANIFIESTO_PRODUCTO.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n")
    if manifest["diferencias_expectativas"]:
        raise ValueError(manifest["diferencias_expectativas"])


if __name__=="__main__":
    main()
