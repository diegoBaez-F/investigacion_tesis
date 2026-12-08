"""Diagnóstico local de rachas de una misma marca, con valores numéricos distintos."""
import argparse
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import sys

sys.dont_write_bytecode = True

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
import pandas as pd

STEP = pd.Timedelta(minutes=5)
LABELS = {"pm1":"PM₁", "pm25":"PM₂,₅", "pm10":"PM₁₀", "temp":"Temperatura (°C)",
          "hum":"Humedad relativa (%)", "pres":"Presión (hPa)", "bat":"Batería (lectura original)"}


def load(codex):
    sys.path.insert(0, str(codex / "DUPLICADOS_IDENTICOS"))
    sys.path.insert(0, str(codex / "REFERENCIA_TEMPORAL/REVISION_CODEX"))
    import estudiar_duplicados as previous
    import auditar_estructura as audit

    tables = codex / "REFERENCIA_TEMPORAL/tablas"
    read = previous.read_tsv
    files = read(tables / "insumos_fuentes.tsv").query("grupo == 'fiuna_raw_csv'")
    blocks = read(tables / "bloques_compensatorios_22.tsv")
    events = read(tables / "ajustes_estacionales_red.tsv")
    ambiguity = pd.read_csv(codex / "VALORES_AMBIGUOS_PM10/REGISTROS_AMBIGUOS.tsv", sep="\t",
                            dtype={"token": str, "candidato": str})
    identical = read(codex / "DUPLICADOS_IDENTICOS/FILAS_COINCIDENTES.tsv")
    assert len(files) == 32 and len(ambiguity) == 94 and len(identical) == 2814
    n_norm, n_collapsed = 0, 0
    for x in files.itertuples():
        station, year = x.identificador.split("_")
        year = int(year)
        path = Path(x.ruta)
        assert audit.hashfile(path) == x.sha256
        raw = audit.raw(path, year)
        raw["utc"] = previous.reconstruct(raw, station, year, blocks, events, audit)
        raw["pm10_texto"] = raw.pm10
        for a in ambiguity[(ambiguity.estacion == station) & (ambiguity.anio == year)].itertuples():
            i = raw.index[raw.linea.eq(a.fila)][0]
            assert raw.pm10.at[i] == a.token and raw.id.at[i] == a.id
            assert raw.utc.at[i] == pd.Timestamp(a.utc) and raw.t.at[i] == pd.Timestamp(a.fecha)
            assert previous.numeric(a.token.replace(".", "", 1)) == previous.numeric(a.candidato)
            raw.at[i, "pm10"] = a.token.replace(".", "", 1)
            n_norm += 1

        copies = identical[(identical.estacion == station) & (identical.anio == year)]
        origins, drop = {}, []
        indexed = raw.set_index("linea")
        for _, g in copies.groupby("grupo", sort=False):
            trace = g.sort_values("linea")
            sample = indexed.loc[trace.linea]
            assert sample.id.astype(int).tolist() == trace.id.tolist()
            assert sample.utc.nunique() == 1 and str(sample.utc.iloc[0]) == trace.utc.iloc[0]
            assert all(sample[k].map(previous.numeric).nunique(dropna=False) == 1
                       and previous.numeric(sample[k].iloc[0]) is not None for k in previous.FIELDS)
            first, *others = trace.linea.tolist()
            origins[first] = list(zip(trace.linea, trace.id))
            drop.extend(others)
        n_collapsed += len(drop)
        kept = raw.loc[~raw.linea.isin(drop), ["linea", "id", "t", "utc", *previous.FIELDS]]
        yield (station, year), raw, kept, origins, previous
    assert n_norm == 94 and n_collapsed == 1432


def timing(block, before, after, occupied):
    ids = block.id
    inside = ids.diff().iloc[1:]
    valid = ids.notna().all() and (inside > 0).all()
    t0, t1 = before.utc if before is not None else pd.NaT, after.utc if after is not None else pd.NaT
    i0, i1 = before.id if before is not None else np.nan, after.id if after is not None else np.nan
    left = t0 + STEP * (ids - i0) if valid and pd.notna(i0) else pd.Series(pd.NaT, index=ids.index)
    right = t1 + STEP * (ids - i1) if valid and pd.notna(i1) else pd.Series(pd.NaT, index=ids.index)
    # Una coincidencia con otra fila retenida se cuenta incluso si corresponde a la marca original.
    own = Counter(block.utc)
    collisions_left = sum(occupied[t] > own[t] for t in left.dropna())
    collisions_right = sum(occupied[t] > own[t] for t in right.dropna())
    delta = ((t1 - t0) / STEP - (i1 - i0)) if pd.notna(t0) and pd.notna(t1) and pd.notna(i0) and pd.notna(i1) else np.nan
    increasing = bool(valid and pd.notna(i0) and pd.notna(i1) and i0 < ids.iloc[0] and ids.iloc[-1] < i1)
    strict = bool(increasing and (inside == 1).all() and ids.iloc[0] - i0 == 1 and i1 - ids.iloc[-1] == 1)
    both = bool(increasing and delta == 0 and collisions_left == 0)
    flags = dict(id_consecutivo_interior=bool((inside == 1).all()), id_creciente_con_anclas=increasing,
                 id_consecutivo_con_anclas=strict, marca_previa=t0, id_previo=i0,
                 marca_posterior=t1, id_posterior=i1,
                 desfase_anclas_min=5 * delta, colisiones_izquierda=collisions_left,
                 colisiones_derecha=collisions_right,
                 inicio_izquierda=left.iloc[0], fin_izquierda=left.iloc[-1],
                 inicio_derecha=right.iloc[0], fin_derecha=right.iloc[-1],
                 compatible_dos_anclas_sin_colision=both)
    return flags, left, right


def differing(vectors):
    """Exige desacuerdo numérico observable en al menos una columna."""
    return len(set(vectors)) > 1 and any(len({v for v in field if v is not None}) > 1
                                         for field in zip(*vectors))


def inspect(key, kept, origins, occupied, previous, start_count):
    station, year = key
    candidates = kept.utc.eq(kept.utc.shift()) | kept.utc.eq(kept.utc.shift(-1))
    starts = kept.utc.ne(kept.utc.shift()).cumsum()
    positions = {index: i for i, index in enumerate(kept.index)}
    summaries, rows, cases = [], [], {}
    for _, block in kept[candidates].groupby(starts[candidates], sort=False):
        vectors = [tuple(map(previous.numeric, row)) for row in
                   block[previous.FIELDS].itertuples(index=False, name=None)]
        if block.id.nunique() < 2 or not differing(vectors):
            continue
        if not any(i != j and pd.notna(i) and pd.notna(j)
                   and any(a is not None and b is not None and a != b for a, b in zip(x, y))
                   for (i, x), (j, y) in combinations(zip(block.id, vectors), 2)):
            continue
        i, j = positions[block.index[0]], positions[block.index[-1]]
        before = kept.iloc[i-1] if i else None
        after = kept.iloc[j+1] if j+1 < len(kept) else None
        flags, left, right = timing(block, before, after, occupied)
        name = f"M{start_count + len(summaries) + 1:03d}"
        trace = [origins.get(int(row.linea), [(int(row.linea), int(row.id) if pd.notna(row.id) else "")])
                 for row in block.itertuples()]
        summaries.append(dict(grupo=name, estacion=station, anio=year, utc=block.utc.iloc[0],
                              fecha_original=block.t.iloc[0], n=len(block),
                              filas_origen=sum(len(x) for x in trace), id_inicial=block.id.iloc[0],
                              id_final=block.id.iloc[-1], linea_inicial=block.linea.iloc[0],
                              linea_final=block.linea.iloc[-1], **flags))
        for (index, r), source in zip(block.iterrows(), trace):
            rows.append(dict(grupo=name, **r.to_dict(), pm10_original=kept.attrs["tokens"].get(int(r.linea),r.pm10),
                             origen_linea_id=",".join(f"{a}:{b}" for a,b in source),
                             utc_izquierda=left.at[index], utc_derecha=right.at[index]))
        cases[name] = (i, j)
    return summaries, rows, cases


def numeric_view(g, fields):
    view = g.copy()
    view[fields] = view[fields].apply(pd.to_numeric, errors="coerce")
    return view


def slice_sorted(frame, start, end):
    column = frame.utc
    i, j = column.searchsorted([start, end], side="left")
    end_index = j
    while end_index < len(column) and column.iloc[end_index] == end:
        end_index += 1
    return frame.iloc[i:end_index]


def jumps(frame, fields):
    return frame[fields].diff().abs().where(frame.id.diff().eq(1), axis=0)


def checks(groups, rows, series, indices, fields):
    chronology = {key:f.sort_values("utc", kind="stable") for key,f in series.items()}
    jump_stats, correlations = [], []
    for g in groups.itertuples():
        key, i, j = indices[g.grupo]
        frame = series[key]
        left_ref = numeric_view(frame.iloc[max(0, i-12):i], fields)
        right_ref = numeric_view(frame.iloc[j+1:j+13], fields)
        event = numeric_view(rows[rows.grupo.eq(g.grupo)], fields)
        transitions = jumps(event, fields).iloc[1:]
        boundary = jumps(pd.concat([left_ref.tail(1), event, right_ref.head(1)]), fields)
        ref = pd.concat([jumps(left_ref, fields).where(left_ref.utc.diff().eq(STEP), axis=0),
                         jumps(right_ref, fields).where(right_ref.utc.diff().eq(STEP), axis=0)])
        for field in fields:
            jump_stats.append(dict(grupo=g.grupo, variable=field, n_num=event[field].count(),
                minimo=event[field].min(), maximo=event[field].max(), n_saltos_id1=transitions[field].count(),
                mediana_abs_salto=transitions[field].median(), max_abs_salto=transitions[field].max(),
                salto_entrada=boundary[field].iloc[1] if len(left_ref) else np.nan,
                salto_salida=boundary[field].iloc[-1] if len(right_ref) else np.nan,
                n_vecinos_5min=ref[field].count(), mediana_abs_salto_vecinos=ref[field].median(),
                max_abs_salto_vecinos=ref[field].max()))
        for side in ["izquierda", "derecha"]:
            if side == "derecha" and g.inicio_izquierda == g.inicio_derecha:
                continue
            axis = f"utc_{side}"
            if event[axis].isna().all():
                continue
            base = event.set_index(axis)[["temp", "hum", "pres"]]
            lo, hi = base.index.min(), base.index.max()
            for (station, year), other in chronology.items():
                if station == g.estacion or str(year) not in {str(lo.year-1), str(lo.year), str(hi.year)}:
                    continue
                match = slice_sorted(other, lo, hi)
                if match.empty:
                    continue
                # Las marcas ambiguas de hermanas quedan fuera del emparejamiento numérico.
                exact = numeric_view(match[~match.utc.duplicated(keep=False)], fields).set_index("utc")
                for field in base:
                    joined = pd.concat([base[field], exact[field]], axis=1, keys=["propia", "hermana"]).sort_index()
                    n = len(joined.dropna())
                    diffs = joined.diff().where(joined.index.to_series().diff().eq(STEP), axis=0).dropna()
                    # La comparación de incrementos exige la presencia de ambos extremos.
                    rho = diffs.corr().iloc[0,1] if len(diffs) >= 3 else np.nan
                    correlations.append(dict(grupo=g.grupo, ancla=side, hermana=station,
                        anio_hermana=year, variable=field, n_contexto=exact[field].count(),
                        n_niveles_pareados=n, n_incrementos_pareados=len(diffs),
                        rango_hermana=exact[field].max()-exact[field].min(), r_incrementos=rho))
    return pd.DataFrame(jump_stats), pd.DataFrame(correlations), chronology


def utc_ticks(ax):
    locator = mdates.AutoDateLocator(minticks=3, maxticks=7)
    ax.xaxis.set_major_locator(locator)
    ax.xaxis.set_major_formatter(mdates.ConciseDateFormatter(locator))


def plot_fields(ax, f, x, keys):
    colors = ["#005F91", "#008759", "#B44622"]
    for key, color in zip(keys, colors):
        ax.plot(f[x], f[key], ".", color=color, ms=4, label=LABELS[key])
    if len(keys) > 1:
        ax.legend(ncol=3, loc="best", fontsize=8)
    ax.set_ylabel("PM (µg/m³)" if len(keys)>1 else LABELS[keys[0]], fontsize=9)


def comparison_figures(out, methods, groups, rows, series, indices, fields, chronology):
    from matplotlib.backends.backend_pdf import PdfPages
    folder = out / "figuras"
    folder.mkdir(exist_ok=True)
    files = []
    panels = [fields[:3], *[[key] for key in fields[3:]]]
    for name, g in methods:
        key, i, j = indices[g.grupo]
        frame = series[key]
        event = numeric_view(rows[rows.grupo.eq(g.grupo)], fields)
        view = numeric_view(frame.iloc[max(0, i-2):j+3], fields)
        direct = frame.iloc[max(0, i-1):j+2]
        origin = g.utc
        with PdfPages(folder / f"{name}.pdf") as pdf:
            fig, ax = plt.subplots(6, 1, sharex=True, figsize=(10.6, 10.4), layout="constrained")
            fig.suptitle(f"{g.grupo} · {g.estacion} · {g.n} registros · candidata {g.utc:%Y-%m-%d %H:%M} UTC\n"
                         f"Marca original: {g.fecha_original:%Y-%m-%d %H:%M}", fontsize=12)
            for label, col, color, marker in [
                ("Reloj original", "t", "#828896", "s"),
                ("Candidata (incluye anclas)", "utc", "#242C3B", "o"),
                ("Hipótesis desde ancla anterior", "utc_izquierda", "#0072B2", "."),
                ("Hipótesis desde ancla posterior", "utc_derecha", "#C24D20", "x"),
            ]:
                ff = direct if col in ["utc", "t"] else event
                zero = g.fecha_original if col == "t" else origin
                ax[0].plot(ff.id, (ff[col]-zero).dt.total_seconds()/60, marker=marker, ls="none",
                           ms=6 if marker in [".","s"] else 4, label=label, color=color,
                           mfc="none" if marker == "s" else color)
            ax[0].set_ylabel("Minutos desde\nla marca candidata", fontsize=9)
            ax[0].legend(fontsize=7.5, ncol=2)
            for axes, keys in zip(ax[1:], panels):
                plot_fields(axes, view, "id", keys)
                if not view[keys].notna().any().any():
                    axes.text(.5,.5,"Sin valores numéricos en el CSV",transform=axes.transAxes,
                              ha="center",va="center",fontsize=9)
            for axes in ax:
                axes.axvspan(g.id_inicial-.25, g.id_final+.25, alpha=.1,color="#5785AA")
                axes.grid(alpha=.22)
                axes.tick_params(labelsize=8)
            ax[-1].ticklabel_format(style="plain", axis="x", useOffset=False)
            ax[-1].set_xlabel("ID registrado")
            pdf.savefig(fig)
            plt.close(fig)

            sides = [side for side in ["izquierda","derecha"] if event[f"utc_{side}"].notna().any()]
            if len(sides) == 2 and g.inicio_izquierda == g.inicio_derecha:
                sides = ["izquierda"]
            if not sides:
                continue
            context = ["pm25", "pm10", "temp","hum","pres"]
            fig, ax = plt.subplots(len(context), len(sides), sharex="col", sharey="row", squeeze=False,
                                   figsize=(12, 8.8), layout="constrained")
            fig.suptitle(f"{g.grupo} · {g.estacion} y estaciones hermanas · UTC candidata e hipótesis por ID", fontsize=13)
            palette = plt.get_cmap("tab10").colors
            leg = {}
            for k,side in enumerate(sides):
                col = f"utc_{side}"
                start, end = event[col].min(), event[col].max()
                pad = max(pd.Timedelta(minutes=35), min(pd.Timedelta(hours=2), (end-start)/8))
                lo,hi = start-pad,end+pad
                for h, field in enumerate(context):
                    axes=ax[h,k]
                    axes.axvspan(start, end, color="#82A9BE", alpha=.13)
                    axes.axvline(g.utc, ls=":", lw=.8, color="#3E4652")
                    for (sid,yr), sister in chronology.items():
                        if sid == g.estacion:
                            continue
                        trace = slice_sorted(sister,lo,hi)
                        if trace.empty:
                            continue
                        y = pd.to_numeric(trace[field],errors="coerce")
                        if y.notna().any():
                            color=palette[(int(sid.removeprefix("Estacion"))-1) % len(palette)]
                            line,=axes.plot(trace.utc,y,".",color=color,ms=2.4,alpha=.65,label=sid)
                            leg[sid]=line
                    axes.plot(event[col],event[field],"o",mfc="none",mec="#181818",mew=.8,ms=4.2,
                              label=g.estacion,zorder=5)
                    if not event[field].notna().any():
                        axes.text(.985,.95,f"{g.estacion} sin datos",transform=axes.transAxes,
                                  ha="right",va="top",fontsize=8)
                    axes.grid(alpha=.18)
                    axes.set_xlim(lo,hi)
                    axes.tick_params(labelsize=8)
                    if k == 0:
                        axes.set_ylabel(LABELS[field]+(" (µg/m³)" if field.startswith("pm") else ""),fontsize=9)
                title = ("Ambas anclas coinciden" if len(sides)==1 and g.inicio_izquierda == g.inicio_derecha
                         else f"Ancla {'anterior' if side == 'izquierda' else 'posterior'}")
                ax[0,k].set_title(title,fontsize=10)
                utc_ticks(ax[-1,k])
            handles = [Line2D([],[],marker="o",mfc="none",mec="#181818",ls="none",label=f"{g.estacion} (hipótesis)")]
            handles.extend(leg[k] for k in sorted(leg,key=lambda s:int(s.removeprefix("Estacion"))))
            ax[-1,0].legend(handles=handles, loc="upper center", bbox_to_anchor=(.5,-.29),
                            ncol=min(6,len(handles)),fontsize=7)
            pdf.savefig(fig)
            plt.close(fig)
        files.append(dict(grupo=g.grupo, estacion=g.estacion, n=g.n, utc=g.utc, archivo=f"figuras/{name}.pdf"))
    pd.DataFrame(files).to_csv(out / "FIGURAS.tsv", sep="\t", index=False)


def diagnostics(out, groups, rows, series, indices, fields):
    from estudiar_duplicados import numeric

    partial = []
    for name, group in rows.groupby("grupo", sort=False):
        vectors = defaultdict(list)
        for rec in group.itertuples():
            values = tuple(numeric(getattr(rec, k)) for k in fields)
            if any(v is None for v in values) and any(v is not None for v in values):
                vectors[values].append(rec)
        for values, reps in vectors.items():
            if len(reps) > 1:
                partial.append(dict(grupo=name, n_filas=len(reps),
                    lineas=",".join(str(r.linea) for r in reps),
                    ids=",".join(str(int(r.id)) for r in reps),
                    campos_ausentes=",".join(k for k,v in zip(fields,values) if v is None)))
    pd.DataFrame(partial).to_csv(out / "IGUALDADES_PARCIALES.tsv", sep="\t",index=False)
    metrics, meteorology, chronology = checks(groups, rows, series, indices, fields)
    metrics.to_csv(out / "CONTINUIDAD_MEDICIONES.tsv", sep="\t", index=False)
    meteorology.to_csv(out / "CONTRASTE_METEOROLOGICO.tsv", sep="\t", index=False)
    good = groups[groups.compatible_dos_anclas_sin_colision]
    proposed = rows[rows.grupo.isin(good.grupo)].merge(good[["grupo","estacion"]],on="grupo")
    simultaneous_collision = proposed[proposed.duplicated(["estacion","utc_izquierda"],keep=False)]
    simultaneous_collision[["estacion","grupo","linea","id","utc_izquierda"]].to_csv(
        out / "COLISIONES_ENTRE_PROPUESTAS.tsv",sep="\t",index=False)
    est11 = groups[groups.estacion.eq("Estacion11")].nlargest(1,"n")
    methods = [("01_estacion11",next(est11.itertuples()))]
    if not good.empty:
        methods.append(("02_dos_anclas",next(good.nlargest(1,"n").itertuples())))
    another = groups[~groups.grupo.isin([g.grupo for _,g in methods])]
    conflict = another[another.desfase_anclas_min.ne(0) & another.desfase_anclas_min.notna()
                       & another.colisiones_izquierda.eq(0) & another.colisiones_derecha.eq(0)]
    if not conflict.empty:
        methods.append(("03_anclas_discrepantes",next(conflict.nlargest(1,"n").itertuples())))
    comparison_figures(out, methods, groups, rows, series, indices, fields, chronology)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--codex", type=Path, default=Path(__file__).resolve().parents[1])
    p.add_argument("--salida", type=Path, default=Path(__file__).resolve().parent)
    a = p.parse_args()
    a.salida.mkdir(parents=True, exist_ok=True)
    all_groups, all_rows, case_indices = [], [], {}
    series, provenance = {}, {}
    for key, raw, kept, origins, previous in load(a.codex):
        kept.attrs["tokens"] = raw.loc[raw.pm10.ne(raw.pm10_texto) & raw.pm10.notna(),
                                       ["linea", "pm10_texto"]].set_index("linea").pm10_texto.to_dict()
        series[key], provenance[key] = kept, origins
    all_utc = defaultdict(Counter)
    for (station, _), kept in series.items():
        all_utc[station].update(kept.utc)
    for key, kept in series.items():
        groups, rows, cases = inspect(key, kept, provenance[key], all_utc[key[0]], previous, len(all_groups))
        all_groups.extend(groups)
        all_rows.extend(rows)
        case_indices.update({name:(key, i, j) for name,(i,j) in cases.items()})
    groups, rows = pd.DataFrame(all_groups), pd.DataFrame(all_rows)
    groups["fecha_utc_candidata"] = groups.utc.dt.date
    for name, frame in [("GRUPOS", groups), ("REGISTROS", rows)]:
        frame.to_csv(a.salida / f"{name}.tsv", sep="\t", index=False)
    for name, dimensions in [
        ("RESUMEN_ESTACION_ANIO", ["estacion", "anio"]),
        ("RESUMEN_FECHAS", ["estacion", "anio", "fecha_utc_candidata"]),
        ("RESUMEN_LONGITUD", ["estacion", "anio", "n"]),
    ]:
        table = groups.groupby(dimensions).agg(grupos=("grupo", "size"), registros=("n", "sum"),
                                               filas_origen=("filas_origen", "sum")).reset_index()
        if name == "RESUMEN_ESTACION_ANIO":
            table = pd.DataFrame(series.keys(), columns=dimensions).merge(table, how="left")
            table = table.fillna(0).astype({k:int for k in ["grupos","registros","filas_origen"]})
        table.to_csv(a.salida / f"{name}.tsv", sep="\t", index=False)
    diagnostics(a.salida, groups, rows, series, case_indices, previous.FIELDS)


if __name__ == "__main__":
    main()
