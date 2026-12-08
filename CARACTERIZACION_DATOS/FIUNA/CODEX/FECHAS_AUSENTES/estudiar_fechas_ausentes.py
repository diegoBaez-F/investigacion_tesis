"""Inventaría exclusivamente las filas físicas sin fecha u hora de FIUNA."""
import argparse
import csv
from collections import Counter
from pathlib import Path
import sys

sys.dont_write_bytecode = True

import pandas as pd

FIELDS = "id fecha hora pm1 pm25 pm10 temp hum pres bat".split()
MEASUREMENTS = FIELDS[3:]


def tokens(line, sep):
    fields = next(csv.reader([line], delimiter=sep))
    assert len(fields) == len(FIELDS), (line, fields)
    return dict(zip(FIELDS, fields))


def anchor(record, labels, lines, sep):
    number = int(record.linea)
    text = lines[number - 1]
    values = tokens(text, sep)
    return dict(linea=number, reloj=record.t, utc=record.utc, id=int(record.id),
                texto_csv=text, campos=values, **labels)


def read_deposit(codex):
    temporal = codex / "REFERENCIA_TEMPORAL"
    sys.path.insert(0, str(temporal / "REVISION_CODEX"))
    sys.path.insert(0, str(codex / "DUPLICADOS_IDENTICOS"))
    import auditar_estructura as audit
    from estudiar_duplicados import reconstruct, read_tsv

    files = read_tsv(temporal / "tablas/insumos_fuentes.tsv").query("grupo == 'fiuna_raw_csv'")
    tables = temporal / "tablas"
    blocks = read_tsv(tables / "bloques_compensatorios_22.tsv")
    events = read_tsv(tables / "ajustes_estacionales_red.tsv")
    absent, ends = {}, {}
    for src in files.itertuples():
        station, year = src.identificador.split("_")
        year = int(year)
        labels = dict(estacion=station, anio=year, archivo=src.ruta)
        path = Path(src.ruta)
        assert audit.hashfile(path) == src.sha256
        with path.open(encoding="utf-8") as f:
            lines = f.read().splitlines()
        f = audit.raw(path, year)
        assert f.linea.is_unique and f.linea.between(1, len(lines)).all()
        missing = sorted(set(range(1, len(lines) + 1)) - set(f.linea))
        if year in {2020, 2021}:
            f["utc"] = reconstruct(f, station, year, blocks, events, audit)
            sep = ";" if ";" in lines[0] else ","
            ends[station, year] = tuple(anchor(row, labels, lines, sep)
                                       for row in (f.iloc[0], f.iloc[-1]))
        else:
            assert not missing
        for line in missing:
            text = lines[line - 1]
            fields = tokens(text, sep)
            assert not fields["fecha"] and not fields["hora"]
            assert text == ";" * 9 and all(not value for value in fields.values())
            assert line > f.linea.iloc[-1]
            absent.setdefault((station, year), []).append(dict(**labels, linea=line,
                **{f"{key}_original": value for key, value in fields.items()},
                texto_csv_original=text, id_disponible=False, mediciones_numericas=0,
                **{f"{key}_disponible": False for key in MEASUREMENTS},
                linea_anterior_fisica=line-1, texto_anterior_fisico=lines[line-2],
                linea_posterior_fisica=line+1 if line<len(lines) else None,
                texto_posterior_fisico=lines[line] if line<len(lines) else None))
    assert len(files) == 32 and len(absent) == 22
    assert Counter({y:sum(len(v) for (s, yy), v in absent.items() if yy == y)
                    for y in [2020, 2021]}) == {2020:34, 2021:38}
    return absent, ends, audit.STEP


def compact(a, suffix):
    cols = ["anio", "archivo", "linea", "id", "reloj", "utc", "texto_csv"]
    return {f"ancla_{suffix}_{k}": a[k] if a is not None else None for k in cols}


def compile_tables(absent, ends, step):
    rows, blocks, anchors = [], [], []
    for (station,year), group in absent.items():
        left = ends[station,year][1]
        right = ends.get((station,year+1), (None,None))[0]
        assert group[0]["linea"]==left["linea"]+1
        assert [r["linea"] for r in group]==list(range(group[0]["linea"],group[-1]["linea"]+1))
        delta_id = right["id"]-left["id"] if right else None
        delta_min = (right["utc"]-left["utc"])/pd.Timedelta(minutes=1) if right else None
        slots = None
        if right:
            n_steps = (right["utc"]-left["utc"])/step
            assert delta_id == n_steps == 1
            slots = int(n_steps)-1
            outcome = "sin_id_y_sin_posicion_entre_anclas"
        else:
            outcome = "sin_id_y_sin_ancla_posterior"
        info = dict(**compact(left,"anterior"), **compact(right,"posterior"),
                    ancla_posterior_en_otro_csv=right is not None, delta_anclas_id=delta_id,
                    delta_anclas_min=delta_min, posiciones_libres_nominales_entre_anclas=slots,
                    estado=outcome)
        for label, a in [("anterior",left),("posterior_interanual",right)]:
            if a:
                anchors.append(dict(estacion=station,anio_del_bloque=year,lado=label,
                    anio_archivo=a["anio"],archivo=a["archivo"],linea=a["linea"],utc_candidata=a["utc"],
                    **a["campos"],texto_csv_original=a["texto_csv"]))
        blocks.append(dict(estacion=station,anio=year,archivo=group[0]["archivo"],
                           linea_inicio=group[0]["linea"],linea_fin=group[-1]["linea"],n=len(group),**info))
        for r in group:
            rows.append(dict(**r, **info,
                utc_hipotetica_ancla_anterior=None, utc_hipotetica_ancla_posterior=None,
                compatible_dos_anclas=False if right else None,
                colision_propuesta="no_evaluable_sin_marca_candidata"))
    return pd.DataFrame(rows), pd.DataFrame(blocks), pd.DataFrame(anchors)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--codex", type=Path, default=Path(__file__).resolve().parents[1])
    p.add_argument("--salida", type=Path, default=Path(__file__).resolve().parent)
    a = p.parse_args()
    rows, blocks, anchors = compile_tables(*read_deposit(a.codex))
    assert len(rows) == 72 and len(blocks) == 22
    a.salida.mkdir(parents=True, exist_ok=True)
    for name,f in [("FILAS_SIN_FECHA",rows),("BLOQUES_TERMINALES",blocks),("ANCLAS",anchors)]:
        integer_cols = [k for k in f if k.startswith("linea") or k.endswith("_linea")
                        or k in {"delta_anclas_id", "posiciones_libres_nominales_entre_anclas"}]
        if integer_cols:
            f[integer_cols] = f[integer_cols].astype("Int64")
        f.to_csv(a.salida / f"{name}.tsv", sep="\t",index=False)


if __name__ == "__main__":
    main()
