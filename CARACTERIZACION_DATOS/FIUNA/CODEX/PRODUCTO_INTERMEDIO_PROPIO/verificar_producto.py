"""Verifica los Parquet contra los bytes de sus CSV y, opcionalmente, otra ejecución."""
import argparse
import hashlib
import io
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

FIELDS="pm1 pm25 pm10 temp hum pres bat".split()


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream,"sha256").hexdigest()


def load(root, relative):
    return pq.ParquetFile(root/relative).read()


def verify(root):
    manifest=json.loads((root/"MANIFIESTO_PRODUCTO.json").read_text())
    counts=manifest["totales"]
    sources=load(root,"A/fuentes.parquet").to_pylist()
    events=load(root,"E/operaciones.parquet")
    decisions=pd.Series(events["decision"].to_pylist()).value_counts().to_dict()
    assert decisions=={"racha_indeterminada":2247,"consolidacion_completa":1432,"compensacion_horaria":534,
        "consolidacion_parcial":191,"normalizacion_pm10":94,"fila_vacia":72,"racha_dos_anclas":33}
    norm=events.filter(pc.equal(events["decision"],"normalizacion_pm10")).to_pandas().set_index("fila_uid")
    c=load(root,"C/indeterminadas.parquet")
    assert c.num_rows==counts["C_fisicas"] and c["utc_asignada"].null_count==c.num_rows
    assert len(c["fila_uid"].unique())==c.num_rows
    observed_counts, absent_cells = 0,0
    for station in sorted({s["identificador"].split("_")[0] for s in sources}):
        b=load(root,f"B/{station}.parquet")
        d=load(root,f"D/{station}.parquet")
        assert b["utc_asignada"].type.tz=="UTC" and d["utc"].type.tz=="UTC"
        empty=d.filter(pc.invert(d["hay_observacion"]))
        observed=d.filter(d["hay_observacion"])
        assert len(observed)==len(b) and set(d["hay_observacion"].unique().to_pylist())=={True,False}
        assert observed["utc"].combine_chunks().equals(b["utc_asignada"].combine_chunks())
        assert np.all(np.diff(d["utc"].cast(pa.int64()).to_numpy())==300_000_000_000)
        for field in ["fila_uid","mascara_disponibilidad",*FIELDS]:
            assert empty[field].null_count==len(empty)
            assert observed[field].combine_chunks().equals(b[field].combine_chunks())
        observed_counts+=len(b)
        absent_cells+=sum(b[k].null_count for k in FIELDS)
        assigned_uid=b["fila_uid"].to_numpy()
        c_uid=c["fila_uid"].to_numpy()
        for source in [s for s in sources if s["identificador"].rsplit("_",1)[0]==station]:
            sid=source["fuente_id"]
            a=load(root,f"A/filas_{sid:02d}.parquet").to_pandas()
            file=Path(source["ruta"])
            original=file.read_bytes()
            assert hashlib.sha256(original).hexdigest()==source["sha256"]
            lines=original.splitlines(keepends=True)
            n=len(lines)
            assert len(a)==n and np.array_equal(a.linea,np.arange(1,n+1))
            widths=np.fromiter((len(x) for x in lines),dtype=np.int64,count=n)
            assert np.array_equal(a.longitud_bytes,widths) and np.array_equal(a.byte_inicio,np.cumsum(widths)-widths)
            assert (a.fila_uid==sid*1_000_000+a.linea).all()
            source_data=pd.read_csv(io.BytesIO(original),sep=";",header=None,dtype=str,keep_default_na=False)
            assert len(source_data)==n
            source_data.columns=["id","fecha","hora",*FIELDS]
            assert source_data.id.replace("",None).map(lambda x:int(x) if x is not None else None).fillna(-1).eq(a.id.fillna(-1)).all()
            blanks=a.destino.eq("vacia")
            assert not source_data[blanks].ne("").any().any()
            data=a[~blanks]
            assert data.representante_uid.notna().all()
            for uid in data.loc[data.pm10_normalizado,"fila_uid"]:
                i=int(uid-sid*1_000_000-1)
                before=source_data.at[i,"pm10"]
                e=norm.loc[uid]
                assert before==e.texto_anterior and e.texto_posterior==before.replace(".","",1)
                source_data.at[i,"pm10"]=e.texto_posterior
            for mask,table,keys,is_c in [(data.destino.ne("C"),b,assigned_uid,False),
                                         (data.destino.eq("C"),c,c_uid,True)]:
                refs=data[mask]
                if refs.empty:
                    continue
                ids=refs.fila_uid if is_c else refs.representante_uid
                lookup={int(uid):i for i,uid in enumerate(keys) if uid//1_000_000==sid}
                take=table.take(pa.array([lookup[int(uid)] for uid in ids],type=pa.int64()))
                assert take["fila_uid"].to_pylist()==ids.astype("int64").tolist()
                if is_c:
                    assert take["representante_uid"].to_pylist()==refs.representante_uid.astype("int64").tolist()
                else:
                    times=pd.Series(take["utc_asignada"].to_pandas()).reset_index(drop=True)
                    assert times.equals(refs.utc_asignada.reset_index(drop=True))
                for field in FIELDS:
                    text=source_data.loc[refs.index,field].replace({"":None,"N/A":None})
                    original_exact=pc.cast(pa.array(text,type=pa.string(),from_pandas=True),table[field].type)
                    assert original_exact.equals(take[field].combine_chunks()),(station,sid,field)
    assert observed_counts==counts["B"]
    return dict(fuentes=len(sources),filas_fisicas=counts["filas_fisicas"],
                observaciones_cotejadas=counts["filas_con_contenido"],nulos_en_campos_B=absent_cells,
                decisiones=decisions,reticula=manifest["reticula"])


def compare(first,second):
    originals={p.relative_to(first) for p in first.rglob("*") if p.is_file()}
    copies={p.relative_to(second) for p in second.rglob("*") if p.is_file()}
    assert originals==copies,(originals-copies,copies-originals)
    for rel in sorted(originals):
        assert digest(first/rel)==digest(second/rel),rel
    return len(originals)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("producto",type=Path)
    parser.add_argument("--segunda-ejecucion",type=Path)
    args=parser.parse_args()
    result=verify(args.producto)
    if args.segunda_ejecucion:
        result["archivos_identicos_sha256"]=compare(args.producto,args.segunda_ejecucion)
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__=="__main__":
    main()
