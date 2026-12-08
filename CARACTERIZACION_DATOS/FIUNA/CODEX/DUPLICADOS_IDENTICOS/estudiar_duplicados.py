"""Identifica coincidencias completas dentro de cada CSV FIUNA, en orden físico."""
import argparse
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from itertools import combinations, groupby
from pathlib import Path
import sys

sys.dont_write_bytecode = True

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator, ScalarFormatter
import numpy as np
import pandas as pd

FIELDS = "pm1 pm25 pm10 temp hum pres bat".split()


def read_tsv(path):
    return pd.read_csv(path, sep="\t")


def numeric(text):
    try:
        value = Decimal(str(text))
    except InvalidOperation:
        return None
    return value if value.is_finite() else None


def reconstruct(f, station, year, blocks, events, audit):
    """Mismos desplazamientos y controles de anclaje que REVISION_CODEX."""
    adjusted = f.t.copy()
    dt = f.t.diff().dt.total_seconds() / 60
    di = f.id.diff()
    for b in blocks[(blocks.estacion == station) & (blocks.anio == year)].itertuples():
        i = f.index[f.linea.eq(b.csv_line_inicio)][0]
        j = f.index[f.linea.eq(b.csv_line_fin)][0]
        assert j - i + 1 == 24 and (di.iloc[i:j + 2] == 1).all()
        assert dt.at[i] == 65 and dt.at[j + 1] == -55 and (dt.iloc[i + 1:j + 1] == 5).all()
        adjusted.iloc[i:j + 1] -= audit.HOUR
    offset = np.full(len(f), 4 if year == 2019 else 3)
    for name, start, end, delta_t, delta_id, change in audit.SPECS[year]:
        ref = events[(events.estacion == station) & (events.evento == name)]
        assert len(ref) == 1
        i = f.index[f.linea.eq(ref.iloc[0].csv_line_nueva)][0]
        assert start <= str(f.t.at[i]) < end and dt.at[i] == delta_t and di.at[i] == delta_id
        assert int(f.id.at[i]) == ref.iloc[0].id_nuevo
        offset[i:] += change
    return adjusted + pd.to_timedelta(offset, unit="h")


def repetitions(group_rows):
    """Pares de ID distintos a desplazamiento fijo en filas físicas."""
    pairs = defaultdict(list)
    for rows in group_rows:
        for a, b in combinations(rows, 2):
            if a.id != b.id:
                pairs[b.linea - a.linea].append((a.linea, b.linea, a.grupo, int(b.id - a.id)))
    runs = []
    for offset, rows in sorted(pairs.items()):
        for _, segment in groupby(enumerate(sorted(rows)), key=lambda x: x[1][0] - x[0]):
            run = [pair for _, pair in segment]
            runs.append(dict(n=len(run), separacion_filas=offset, primera_A=run[0][0],
                             ultima_A=run[-1][0], primera_B=run[0][1], ultima_B=run[-1][1],
                             diferencias_id=",".join(map(str, sorted({r[3] for r in run}))),
                             grupos=",".join(r[2] for r in run),
                             bloque_completo=(1 < len(run) <= offset
                                              and len({r[2] for r in run}) == len(run))))
    return runs


def save(out, name, rows):
    pd.DataFrame(rows).to_csv(out / (name + ".tsv"), sep="\t", index=False)


def analyze(codex, out):
    clocks = codex / "REFERENCIA_TEMPORAL"
    sys.path.insert(0, str(clocks / "REVISION_CODEX"))
    import auditar_estructura as audit

    tables = clocks / "tablas"
    raw_files = read_tsv(tables / "insumos_fuentes.tsv").query("grupo == 'fiuna_raw_csv'")
    blocks = read_tsv(tables / "bloques_compensatorios_22.tsv")
    events = read_tsv(tables / "ajustes_estacionales_red.tsv")
    ambiguous = pd.read_csv(codex / "VALORES_AMBIGUOS_PM10/REGISTROS_AMBIGUOS.tsv", sep="\t",
                            dtype={"token": str, "candidato": str})
    assert len(raw_files) == 32 and len(ambiguous) == 94
    assert not ambiguous.duplicated(["estacion", "anio", "fila"]).any()
    sources, modified = {}, 0
    summaries, details, groups, runs = [], [], [], []
    bounds = {}
    for src in raw_files.itertuples():
        station, year = src.identificador.split("_")
        year = int(year)
        path = Path(src.ruta)
        assert audit.hashfile(path) == src.sha256, path
        f = audit.raw(path, year)
        f["utc"] = reconstruct(f, station, year, blocks, events, audit)
        lo, hi = f.utc.min(), f.utc.max()
        for previous_lo, previous_hi in bounds.setdefault(station, []):
            assert hi < previous_lo or lo > previous_hi, (station, year)
        bounds[station].append((lo, hi))
        f["pm10_texto"] = f.pm10
        for r in ambiguous[(ambiguous.estacion == station) & (ambiguous.anio == year)].itertuples():
            i = f.index[f.linea.eq(r.fila)][0]
            assert f.pm10.at[i] == r.token and f.id.at[i] == r.id
            assert f.utc.at[i] == pd.Timestamp(r.utc) and f.t.at[i] == pd.Timestamp(r.fecha)
            candidate = r.token.replace(".", "", 1)
            assert Decimal(candidate) == Decimal(r.candidato)
            f.at[i, "pm10"] = candidate
            modified += 1
        candidates = defaultdict(list)
        for row in f[f.utc.duplicated(keep=False) & f.id.notna()].itertuples():
            measurements = tuple(numeric(getattr(row, field)) for field in FIELDS)
            if None not in measurements:
                candidates[(row.utc, measurements)].append(row)
        matches = []
        for (utc, measurements), rows in candidates.items():
            if len({r.id for r in rows}) < 2:
                continue
            key = f"G{len(groups) + 1:04d}"
            qualified = []
            groups.append(dict(grupo=key, estacion=station, anio=year, utc=utc,
                               registros=len(rows), ids_distintos=len({r.id for r in rows})))
            for index, row in enumerate(rows):
                d = dict(grupo=key, estacion=station, anio=year, linea=row.linea, id=int(row.id),
                         fecha_original=row.t, utc=row.utc)
                d.update({k: getattr(row, k) for k in FIELDS})
                d["pm10_texto"] = row.pm10_texto
                d["delta_id_anterior"] = int(row.id - rows[index - 1].id) if index else None
                d["delta_linea_anterior"] = row.linea - rows[index - 1].linea if index else None
                details.append(d)
                qualified.append(pd.Series(d))
            matches.append(qualified)
        runs.extend(dict(estacion=station, anio=year, **r) for r in repetitions(matches))
        summaries.append(dict(estacion=station, anio=year, grupos=len(matches),
                              registros=sum(map(len, matches)),
                              marcas=len({r[0].utc for r in matches})))
        if matches:
            sources[station, year] = path
    assert modified == len(ambiguous)
    detail = pd.DataFrame(details)
    for col in ["delta_id_anterior", "delta_linea_anterior"]:
        detail[col] = detail[col].astype("Int64")
    for filename, data in [("RESUMEN_ESTACION_ANIO", summaries), ("GRUPOS", groups),
                           ("FILAS_COINCIDENTES", detail), ("SECUENCIAS", runs)]:
        save(out, filename, data)
    gf = pd.DataFrame(groups)
    gf["fecha_utc_candidata"] = gf.utc.dt.date
    daily = (gf.groupby(["fecha_utc_candidata", "estacion", "anio"], as_index=False, sort=True)
             .agg(grupos=("grupo", "size"), registros=("registros", "sum"), marcas=("utc", "nunique")))
    save(out, "RESUMEN_FECHAS", daily)
    simultaneous = []
    for stamp, g in gf.groupby("utc"):
        if g.estacion.nunique() > 1:
            simultaneous.append(dict(utc=stamp, estaciones=",".join(sorted(g.estacion.unique())),
                                     n_estaciones=g.estacion.nunique(), grupos=",".join(g.grupo),
                                     registros=g.registros.sum()))
    save(out, "SIMULTANEOS", pd.DataFrame(simultaneous, columns=[
        "utc", "estaciones", "n_estaciones", "grupos", "registros"]))
    def read_for_plot(path, year):
        station = path.stem
        f = audit.raw(path, year)
        f["utc"] = reconstruct(f, station, year, blocks, events, audit)
        for r in ambiguous[(ambiguous.estacion == station) & (ambiguous.anio == year)].itertuples():
            f.loc[f.linea.eq(r.fila), "pm10"] = r.token.replace(".", "", 1)
        return f

    return sources, detail, pd.DataFrame(runs), read_for_plot


def plot_case(path, raw, station, year, run, title, out):
    f = raw(path, year)
    count = int(run.n)
    pad = max(3, min(12, count // 10))
    start, finish = int(run.primera_A), int(run.ultima_B)
    # Dos paneles laterales preservan la escala de filas para repeticiones muy separadas.
    divided = int(run.primera_B) - int(run.ultima_A) > 2 * pad + 1
    ranges = [(start - pad, int(run.ultima_A) + pad),
              (int(run.primera_B) - pad, finish + pad)] if divided else [(start - pad, finish + pad)]
    panels = [
        ("utc", "UTC candidata\n(min desde origen)"),
        ("id", "ID registrado"),
        (FIELDS[:3], "Concentración\n(µg/m³)"),
        ("temp", "Temperatura (°C)"),
        ("hum", "Humedad relativa (%)"),
        ("pres", "Presión (hPa)"),
        ("bat", "Batería\n(lectura original)"),
    ]
    pm_labels = ["PM₁", "PM₂,₅", "PM₁₀"]
    pm_colors = ["#0072B2", "#009E73", "#9C3F19"]
    origin = f.utc[f.linea.eq(start)].iloc[0]
    f["utc"] = (f.utc - origin).dt.total_seconds() / 60
    for key in FIELDS:
        f[key] = pd.to_numeric(f[key], errors="coerce")

    fig, axes = plt.subplots(len(panels), len(ranges), sharex="col", sharey="row",
                             squeeze=False, figsize=(10.6, 9.5), layout="constrained")
    fig.suptitle(f"{station} · {year} | {title}\nOrigen del eje temporal: {origin:%Y-%m-%d %H:%M} UTC candidata",
                 fontsize=13)
    for j, (lo, hi) in enumerate(ranges):
        view = f[f.linea.between(lo, hi)]
        for i, (keys, label) in enumerate(panels):
            ax = axes[i, j]
            ax.grid(alpha=.23)
            if j == 0:
                ax.set_ylabel(label, fontsize=9)
            ax.tick_params(labelsize=8)
            ax.yaxis.set_major_locator(MaxNLocator(4, integer=keys == "id"))
            ax.yaxis.set_major_formatter(ScalarFormatter(useOffset=False))
            ax.xaxis.set_major_locator(MaxNLocator(8, integer=True))
            if keys == "id":
                ax.ticklabel_format(style="plain", axis="y", useOffset=False)
            for low, high, color in [(run.primera_A, run.ultima_A, "#18729C"),
                                     (run.primera_B, run.ultima_B, "#AD4C28")]:
                if low <= hi and high >= lo:
                    ax.axvspan(low - .43, high + .43, color=color, alpha=.14, lw=0)
            for k, color, legend in (zip(keys, pm_colors, pm_labels) if isinstance(keys, list)
                                     else [(keys, "#37475A", None)]):
                ax.plot(view.linea, view[k], ".", ms=4, color=color, label=legend)
            ax.set_xlim(lo - .5, hi + .5)
            if isinstance(keys, list) and j == 0:
                ax.legend(loc="best", fontsize=8, ncol=3)
        axes[-1, j].set_xlabel("Fila original del CSV, en orden de adquisición")
        if divided:
            axes[0, j].set_title(["Primera aparición", "Repetición"][j], fontsize=10)
    fig.savefig(out)
    plt.close(fig)


def figures(out, sources, detail, runs, raw):
    singleton = runs[(runs.n == 1) & (runs.separacion_filas == 1) & (runs.diferencias_id == "1")]
    simple_groups = detail.groupby("grupo").size().loc[lambda counts: counts.eq(2)].index
    # Usa un grupo de dos filas en una marca que también se repite en otras estaciones.
    simultaneous = read_tsv(out / "SIMULTANEOS.tsv")
    simultaneous_groups = simultaneous.sort_values("n_estaciones", ascending=False).iloc[0].grupos.split(",")
    single = singleton[singleton.grupos.isin(simple_groups.intersection(simultaneous_groups))].iloc[0]
    blocks = runs[runs.bloque_completo]
    longest = blocks.loc[blocks.n.idxmax()]
    offset = blocks[blocks.diferencias_id.astype(str).eq((blocks.separacion_filas + 1).astype(str))]
    shifted = offset.loc[offset.n.idxmax()]
    specs = [(single, "Repetición de una fila · marca compartida entre estaciones", "01_fila_repetida"),
             (longest, "Dos bloques de 13 filas idénticas", "02_secuencia_de_13"),
             (shifted, "Dos bloques de 9 filas · diferencia de ID de 10", "03_secuencia_de_9")]
    folder = out / "figuras"
    folder.mkdir(exist_ok=True)
    rows = []
    for run, title, name in specs:
        station, year = run.estacion, run.anio
        filename = f"figuras/{name}.pdf"
        plot_case(sources[station, year], raw, station, year, run, title, out / filename)
        rows.append(dict(figura=filename, estacion=station, anio=year, n=run.n,
                         utc_inicial=detail[detail.grupo.eq(run.grupos.split(",")[0])].utc.iloc[0],
                         diferencia_id=run.diferencias_id, primera_A=run.primera_A,
                         ultima_A=run.ultima_A, primera_B=run.primera_B, ultima_B=run.ultima_B))
    save(out, "FIGURAS", rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--codex", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--salida", type=Path, default=Path(__file__).resolve().parent)
    a = parser.parse_args()
    a.salida.mkdir(parents=True, exist_ok=True)
    figures(a.salida, *analyze(a.codex, a.salida))


if __name__ == "__main__":
    main()
