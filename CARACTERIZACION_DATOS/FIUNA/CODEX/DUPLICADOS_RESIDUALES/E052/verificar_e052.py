"""Cotejo local de las dos reconstrucciones temporales de E052."""
import argparse
from pathlib import Path
import sys

sys.dont_write_bytecode = True

import pandas as pd

START, END = 51206, 51211
RETURN, TRANSITION = 51212, 51213


def diff_minutes(stamps, step):
    return (5 * stamps.diff() / step).astype("Int64")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--codex", type=Path, default=Path(__file__).resolve().parents[2])
    p.add_argument("--salida", type=Path, default=Path(__file__).resolve().parent)
    args = p.parse_args()
    codex = args.codex
    temporal = codex / "REFERENCIA_TEMPORAL"
    sys.path.insert(0, str(temporal / "REVISION_CODEX"))
    sys.path.insert(0, str(codex / "DUPLICADOS_IDENTICOS"))
    import auditar_estructura as audit
    from estudiar_duplicados import read_tsv, reconstruct

    tables = temporal / "tablas"
    source = read_tsv(tables / "insumos_fuentes.tsv").query("identificador == 'Estacion11_2019'")
    assert len(source) == 1
    path = Path(source.iloc[0].ruta)
    assert audit.hashfile(path) == source.iloc[0].sha256
    events = read_tsv(tables / "ajustes_estacionales_red.tsv")
    anchor = events.query("estacion == 'Estacion11' and evento == 'primavera_2019'")
    assert len(anchor) == 1 and anchor.iloc[0].csv_line_nueva == TRANSITION
    raw = audit.raw(path, 2019)
    previous = reconstruct(raw, "Estacion11", 2019, read_tsv(tables / "bloques_compensatorios_22.tsv"),
                           events, audit)
    frame = raw.set_index("linea", drop=False)
    previous.index = frame.index
    alternative = previous.copy()
    alternative.loc[START:END] -= audit.HOUR

    frame["utc_vigente"], frame["utc_alternativa"] = previous, alternative
    frame["delta_id"] = frame.id.diff().astype("Int64")
    for label, values in [("original", frame.t), ("vigente", previous), ("alternativa", alternative)]:
        frame[f"delta_{label}_min"] = diff_minutes(values, audit.STEP)

    assert frame.loc[[START, RETURN, TRANSITION], "delta_original_min"].tolist() == [65, -55, 65]
    assert frame.loc[START:TRANSITION, "delta_id"].eq(1).all()
    assert frame.loc[START:END, "delta_original_min"].iloc[1:].eq(5).all()
    assert frame.loc[START:TRANSITION, "delta_alternativa_min"].eq(5).all()
    change = previous.ne(alternative)
    assert frame.index[change].tolist() == list(range(START, END + 1))
    assert frame.index[frame.delta_vigente_min.ne(frame.delta_alternativa_min).fillna(False)].tolist() == [START, RETURN]
    assert frame.loc[START - 1:51224, "delta_alternativa_min"].eq(5).all()

    # Las marcas fuera del bloque son idénticas. La prueba de colisiones consulta
    # toda la columna de fechas de Estacion11 2019, sin estudiar otros casos.
    c0, c1 = previous.value_counts(), alternative.value_counts()
    old = pd.DatetimeIndex(previous[change])
    new = pd.DatetimeIndex(alternative[change])
    assert old.is_unique and new.is_unique and old.intersection(new).empty
    assert c0.reindex(old).eq(2).all() and c1.reindex(old).eq(1).all()
    assert c0.reindex(new, fill_value=0).eq(0).all() and c1.reindex(new).eq(1).all()
    assert previous.min() == alternative.min() and previous.max() == alternative.max()
    expected = pd.date_range(previous.min(), previous.max(), freq=audit.STEP)
    gaps0, gaps1 = expected.difference(c0.index), expected.difference(c1.index)
    assert gaps1.difference(gaps0).empty and gaps0.difference(gaps1).equals(new)
    lost = set(old)
    archive = read_tsv(codex / "DUPLICADOS_RESIDUALES/PARES.tsv").query("evento == 'E052'")
    assert len(archive) == 6 and set(pd.to_datetime(archive.utc)) == lost
    group_at = {pd.Timestamp(r.utc):r.grupo for r in archive.itertuples()}
    peers = {int(r.fila_a):int(r.fila_b) for r in archive.itertuples()}
    for a, b in peers.items():
        assert previous.at[a] == previous.at[b] and alternative.at[b] == previous.at[b]

    args.salida.mkdir(parents=True, exist_ok=True)
    view = frame.loc[51201:51225].copy()
    lines = path.read_text(encoding="utf-8").splitlines()
    view["texto_csv_original"] = [lines[n - 1] for n in view.linea]
    view["id"] = view.id.astype("Int64")
    view[["linea","id","t","utc_vigente","utc_alternativa","delta_id","delta_original_min",
          "delta_vigente_min","delta_alternativa_min","pm1","pm25","pm10","temp","hum","pres","bat",
          "texto_csv_original"]].rename(columns={"t":"marca_original"}).to_csv(
              args.salida/"FILAS_E052.tsv", sep="\t", index=False)
    checks = []
    for a,b in peers.items():
        checks.append(dict(grupo_previo=group_at[previous.at[a]],fila_movida=a,fila_que_permanece=b,
            id_movido=int(frame.at[a,"id"]),id_que_permanece=int(frame.at[b,"id"]),
            marca_antes_duplicada=previous.at[a],marca_recuperada=alternative.at[a],
            multiplicidad_antes=int(c0.at[previous.at[a]]),multiplicidad_despues=int(c1.at[previous.at[a]])))
    pd.DataFrame(checks).to_csv(args.salida/"COLISIONES_Y_HUECOS_E052.tsv",sep="\t",index=False)
    print("SHA-256 CSV:", source.iloc[0].sha256)
    print(f"Filas con marca modificada: {change.sum()}")
    print(f"Excedentes en el CSV anual: {previous.duplicated().sum()} → {alternative.duplicated().sum()}")
    print(f"Huecos de la retícula recuperados: {len(gaps0.difference(gaps1))}")
    print(f"Huecos nuevos: {len(gaps1.difference(gaps0))}")
    print(f"Pasos negativos en la ventana local: {frame.loc[51202:51224,'delta_vigente_min'].lt(0).sum()} → "
          f"{frame.loc[51202:51224,'delta_alternativa_min'].lt(0).sum()}")
    print("Ancla estacional conservada:", TRANSITION)
    print("Control satisfactorio.")


if __name__ == "__main__":
    main()
