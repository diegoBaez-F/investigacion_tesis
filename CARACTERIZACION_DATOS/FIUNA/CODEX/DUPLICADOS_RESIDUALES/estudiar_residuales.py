"""Duplicados por marca candidata fuera de las 40 rachas consecutivas estudiadas."""
import argparse
from collections import Counter, defaultdict
from itertools import combinations, groupby
from pathlib import Path
import sys

sys.dont_write_bytecode = True

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

STEP = pd.Timedelta(minutes=5)
FIELDS = "pm1 pm25 pm10 temp hum pres bat".split()
LABELS = dict(zip(FIELDS, ["PM₁", "PM₂,₅", "PM₁₀", "Temperatura (°C)", "Humedad relativa (%)",
                            "Presión (hPa)", "Batería (lectura original)"]))


def count(frame):
    repeated = frame.utc.duplicated(keep=False)
    return (int(frame.utc.duplicated().sum()), int(frame.loc[repeated,"utc"].nunique()), int(repeated.sum()))


def attach_events(groups):
    """Componentes de intervalos [primera fila, última fila] que se solapan."""
    events = []
    for (station, year), daily in groups.groupby(["estacion","anio"], sort=False):
        ordered = daily.sort_values(["linea_a","linea_b"])
        current, end = [], -1
        for row in ordered.itertuples():
            if current and row.linea_a > end:
                events.append((station,year,current))
                current, end = [], -1
            current.append(row)
            end = max(end,row.linea_b)
        if current:
            events.append((station,year,current))
    event_ids = {r.grupo:f"E{i:03d}" for i,(_,_,rr) in enumerate(events,1) for r in rr}
    return event_ids, events


def pairs_and_sequences(group_frames, rows, groups, series, numeric):
    pairs, steps, cuts = [], [], {}
    event_map, events = attach_events(groups)
    for name, matches in group_frames.items():
        event = event_map[name]
        station, year = matches.estacion.iloc[0], matches.anio.iloc[0]
        for a,b in combinations(matches.itertuples(),2):
            data = dict(evento=event, grupo=name, estacion=station, anio=year, utc=a.utc,
                        fila_a=a.linea, fila_b=b.linea, id_a=a.id, id_b=b.id,
                        delta_id=b.id-a.id, delta_fila=b.linea-a.linea,
                        delta_reloj_original_min=(b.t-a.t)/STEP*5)
            changes, absent = [], []
            for key in FIELDS:
                before, after = numeric(getattr(a,key)), numeric(getattr(b,key))
                if (before is None) != (after is None):
                    absent.append(key)
                data[f"delta_{key}"] = after-before if before is not None and after is not None else None
                if data[f"delta_{key}"]:
                    changes.append(key)
            data.update(variables_distintas=",".join(changes), n_variables_distintas=len(changes),
                        ausencia_asimetrica=",".join(absent))
            pairs.append(data)
    pd_pairs = pd.DataFrame(pairs)
    event_summary = []
    for i,(station,year,members) in enumerate(events,1):
        eid = f"E{i:03d}"
        lo = min(r.linea_a for r in members)
        hi = max(r.linea_b for r in members)
        trace = series[station,year].loc[lambda v:v.linea.between(lo,hi)]
        ds = trace.utc.diff()
        for pos in np.flatnonzero(ds.lt(pd.Timedelta(0)).to_numpy()):
            prev, after = trace.iloc[pos-1], trace.iloc[pos]
            # El retroceso se cuenta solo dentro del intervalo de una colisión residual.
            covering = [r.grupo for r in members if r.linea_a <= prev.linea and after.linea <= r.linea_b]
            assert covering
            cuts[(station,year,int(after.linea))] = dict(evento=eid, estacion=station, anio=year,
                fila_anterior=prev.linea, fila_nueva=after.linea, id_anterior=prev.id, id_nuevo=after.id,
                utc_anterior=prev.utc, utc_nueva=after.utc, original_anterior=prev.t, original_nueva=after.t, retroceso_min=(after.utc-prev.utc)/STEP*5,
                grupos=",".join(covering))
        subset = pd_pairs[pd_pairs.evento.eq(eid)]
        paired_sequences = []
        for offset, pairset in subset.groupby("delta_fila"):
            ordered = pairset.sort_values("fila_a")
            for _, block in groupby(enumerate(ordered.itertuples()),key=lambda item:item[1].fila_a-item[0]):
                run = [r for _,r in block]
                if len(run)<2:
                    continue
                seq = dict(evento=eid, estacion=station, anio=year, n=len(run), separacion_filas=offset,
                           inicio_filas_a=run[0].fila_a, fin_filas_a=run[-1].fila_a,
                           inicio_filas_b=run[0].fila_b, fin_filas_b=run[-1].fila_b,
                           primera_utc=run[0].utc, ultima_utc=run[-1].utc,
                           a_cinco_min=all(b.utc-a.utc==STEP for a,b in zip(run,run[1:])),
                           bloques_disjuntos=len(run)<=offset, grupos=",".join(r.grupo for r in run))
                paired_sequences.append(seq)
        steps.extend(paired_sequences)
        event_summary.append(dict(evento=eid,estacion=station,anio=year,
            utc_min=min(r.utc for r in members),utc_max=max(r.utc for r in members),
            cambios_en_algun_campo=int(subset.n_variables_distintas.gt(0).sum()),
            diferencias_reloj_original=int(subset.delta_reloj_original_min.ne(0).sum()),
            linea_inicial=lo,linea_final=hi,grupos=len(members),filas=sum(r.filas for r in members),
            excedentes=sum(r.excedentes for r in members),
            retrocesos=int(ds.lt(pd.Timedelta(0)).sum()), mayores_secuencias=max([0,*[s["n"] for s in paired_sequences]]),
            delta_fila_min=subset.delta_fila.min(),delta_fila_max=subset.delta_fila.max(),
            delta_id_min=subset.delta_id.min(),delta_id_max=subset.delta_id.max()))
    groups["evento"] = groups.grupo.map(event_map)
    rows["evento"] = rows.grupo.map(event_map)
    for column in ["id_a", "id_b", "delta_id"]:
        pd_pairs[column] = pd_pairs[column].astype("Int64")
    return pd_pairs,pd.DataFrame(steps),pd.DataFrame(cuts.values()),pd.DataFrame(event_summary)


def collect(codex):
    dossier = codex / "MARCAS_TEMPORALES_REPETIDAS"
    sys.path.insert(0,str(dossier))
    from estudiar_marcas import load
    rachas = pd.read_csv(dossier/"GRUPOS.tsv",sep="\t",parse_dates=["utc"])
    rachas_rows = pd.read_csv(dossier/"REGISTROS.tsv",sep="\t",parse_dates=["utc"])
    rachas_rows = rachas_rows.merge(rachas[["grupo","estacion","anio","utc"]],on=["grupo","utc"],validate="many_to_one")
    assert len(rachas)==40 and len(rachas_rows)==2280
    counts, overlaps, groups, rows = [], [], [], []
    group_frames, series, bounds = {}, {}, defaultdict(list)
    for key, raw, kept, origins, previous in load(codex):
        station, year = key
        names = rachas_rows[(rachas_rows.estacion==station)&(rachas_rows.anio==year)]
        kept = kept.copy()
        sample = kept.set_index("linea").loc[names.linea]
        assert sample.id.tolist() == names.id.tolist() and sample.utc.tolist() == names.utc.tolist()
        lo,hi = kept.utc.min(),kept.utc.max()
        assert all(hi<a or lo>b for a,b in bounds[station]), key
        bounds[station].append((lo,hi))
        # Se contabiliza cada racha por sus filas, conservando cualquier fila externa en su marca.
        flags = kept.linea.isin(names.linea)
        external = kept[~flags]
        internal = kept[flags]
        for utc, x in internal.groupby("utc",sort=False):
            n_out = int(external.utc.eq(utc).sum())
            n_runs = names.loc[names.utc.eq(utc),"grupo"].nunique()
            if n_out or n_runs>1:
                overlaps.append(dict(estacion=station,anio=year,utc=utc,rachas=n_runs,
                                     filas_rachas=len(x),filas_externas=n_out))
        # Una sola presencia conocida sirve de contraparte si una colisión realmente es mixta.
        references = internal[internal.utc.isin(external.utc)].drop_duplicates("utc",keep="first")
        remaining = pd.concat([external,references]).sort_index()
        original, consolidated, outside, final = map(count,[raw,kept,external,remaining])
        assert original[0] - consolidated[0] == sum(len(v)-1 for v in origins.values())
        assert consolidated[0] - count(internal)[0] == final[0]
        counts.append(dict(estacion=station,anio=year,excedentes_raw=original[0],
                           excedentes_tras_consolidar=consolidated[0],excedentes_igualdad=original[0]-consolidated[0],
                           filas_rachas=len(internal),excedentes_internos_rachas=count(internal)[0],
                           excedentes_solo_externas=outside[0],marcas_mixtas=len(references),
                           excedentes_residuales=final[0],grupos_residuales=final[1],filas_residuales=final[2]))
        residual = remaining[remaining.utc.duplicated(keep=False)].copy()
        if residual.empty:
            continue
        residual["estacion"],residual["anio"] = station,year
        tokens = raw.set_index("linea").pm10_texto
        series[key] = kept
        for utc, group in residual.groupby("utc",sort=False):
            name = f"D{len(groups)+1:03d}"
            groups.append(dict(grupo=name,estacion=station,anio=year,utc=utc,fecha_utc=utc.date(),
                               filas=len(group),excedentes=len(group)-1,
                               linea_a=group.linea.iloc[0],linea_b=group.linea.iloc[-1],
                               id_a=group.id.iloc[0],id_b=group.id.iloc[-1],
                               ids_distintos=group.id.nunique()))
            group_frames[name] = group
            for r in group.itertuples():
                provenance = origins.get(r.linea,[(r.linea,int(r.id) if pd.notna(r.id) else "")])
                value = {k:getattr(r,k) for k in FIELDS}
                rows.append(dict(grupo=name,estacion=station,anio=year,linea=r.linea,id=r.id,
                                 fecha_original=r.t,utc=r.utc,**value,pm10_original=tokens.at[r.linea],
                                 origen_linea_id=",".join(f"{line}:{rid}" for line,rid in provenance),
                                 representante_racha_archivada=r.linea in set(references.linea)))
    return (pd.DataFrame(counts),pd.DataFrame(overlaps,columns=["estacion","anio","utc","rachas",
            "filas_rachas","filas_externas"]),pd.DataFrame(groups),pd.DataFrame(rows),
            group_frames,series,previous.numeric)


def magnitudes_and_simultaneity(out, pairs, events):
    data = []
    for event, subset in [("todos",pairs),*pairs.groupby("evento",sort=False)]:
        for field in FIELDS:
            delta = pd.to_numeric(subset[f"delta_{field}"],errors="coerce").dropna()
            absolute = delta.abs()
            data.append(dict(evento=event,variable=field,pares=len(subset),comparables=len(delta),
                iguales=int(delta.eq(0).sum()),aumentos=int(delta.gt(0).sum()),
                descensos=int(delta.lt(0).sum()),mediana_abs=absolute.median(),
                mediana_abs_si_cambia=absolute[absolute.gt(0)].median(),
                p90_abs=absolute.quantile(.90),max_abs=absolute.max()))
    pd.DataFrame(data).to_csv(out/"MAGNITUD_DIFERENCIAS.tsv",sep="\t",index=False)
    overlaps = []
    for a,b in combinations(events.itertuples(),2):
        if a.estacion == b.estacion:
            continue
        lower,upper = max(a.utc_min,b.utc_min),min(a.utc_max,b.utc_max)
        if lower <= upper:
            overlaps.append(dict(evento_a=a.evento,estacion_a=a.estacion,evento_b=b.evento,
                                 estacion_b=b.estacion,inicio_utc=lower,fin_utc=upper))
    pd.DataFrame(overlaps,columns=["evento_a","estacion_a","evento_b","estacion_b",
                                  "inicio_utc","fin_utc"]).to_csv(
        out/"SOLAPAMIENTOS_ENTRE_ESTACIONES.tsv",sep="\t",index=False)


def occurrences(pairs):
    aliases = defaultdict(set)
    for row in pairs.itertuples():
        aliases[row.fila_a].add("A")
        aliases[row.fila_b].add("B")
    return aliases


def plot_event(out, event, pairs, trace):
    start,end = event.linea_inicial,event.linea_final
    subset = pairs[pairs.evento.eq(event.evento)]
    roles = occurrences(subset)
    # Para intervalos largos se preserva el detalle de las apariciones y su vecindad inmediata.
    if end-start > 150:
        windows = []
        for line in sorted(roles):
            if windows and line-3 <= windows[-1][1]:
                windows[-1][1] = line+3
            else:
                windows.append([line-3,line+3])
    else:
        windows = [[start-4,end+4]]
    if len(windows)>4:
        windows = [windows[0],windows[-1]]
    cols = len(windows)
    origin = event.utc_min
    first = trace.loc[trace.linea.eq(start)].iloc[0]
    offset = first.utc-first.t
    fig, axes = plt.subplots(7,cols,sharex="col",sharey="row",squeeze=False,
                             figsize=(11,9.7),layout="constrained")
    fig.suptitle(f"{event.evento} · {event.estacion} · {event.grupos} marcas repetidas\n"
                 f"Referencia temporal: {origin:%Y-%m-%d %H:%M} UTC candidata")
    for col,(lo,hi) in enumerate(windows):
        view = trace[trace.linea.between(lo,hi)].copy()
        view["marca"] = (view.utc-origin)/STEP*5
        view["miembro"] = ["/".join(sorted(roles.get(i,[]))) for i in view.linea]
        keys = [("marca","Marca candidata\n(min desde referencia)"),("id","ID original"),
                (FIELDS[:3],"Concentración (µg/m³)"),*[(k,LABELS[k]) for k in FIELDS[3:]]]
        pm_colors = ["#0072B2","#00804B","#A34225"]
        for i,(key,label) in enumerate(keys):
            ax = axes[i,col]
            ax.grid(alpha=.22)
            if col == 0:
                ax.set_ylabel(label,fontsize=9)
            if key == "marca":
                for role,marker,color,name in [("","o","#B8BDC5","Vecinas"),("A","o","#006C9F","Primera aparición"),
                     ("B","s","#C14C23","Aparición posterior"),("A/B","D","#6D2F7A","Aparición intermedia")]:
                    pos = view[view.miembro.eq(role)]
                    if len(pos):
                        ax.plot(pos.linea,pos.marca,marker=marker,ls="none",ms=4,color=color,label=name)
                shifted = (view.t+offset-origin)/STEP*5
                if shifted.ne(view.marca).any():
                    ax.plot(view.linea,shifted,marker="D",ls="none",mfc="none",mec="#3D4552",
                            ms=4,label="Reloj original alineado en la primera fila afectada")
                ax.legend(fontsize=7,ncol=2,loc="best")
            else:
                curves = list(zip(key,pm_colors,[LABELS[k] for k in key])) if isinstance(key,list) else [(key,"#33465A",None)]
                for k,c,title in curves:
                    value = pd.to_numeric(view[k],errors="coerce")
                    ax.plot(view.linea,value,".",ls="none",ms=4,color=c,label=title)
                if isinstance(key,list) and col == 0:
                    ax.legend(fontsize=7,ncol=3,loc="best")
                if key == "id":
                    ax.ticklabel_format(style="plain",axis="y",useOffset=False)
                if all(pd.to_numeric(view[k],errors="coerce").isna().all() for k,_,_ in curves):
                    ax.set_yticks([])
                    ax.text(.5,.50,"Sin lecturas en este tramo",ha="center",va="center",transform=ax.transAxes,
                            fontsize=8)
                for role,color in [("A","#0072B2"),("B","#C14C23"),("A/B","#6D2F7A")]:
                    for x in view.loc[view.miembro.eq(role),"linea"]:
                        ax.axvspan(x-.45,x+.45,color=color,alpha=.10,lw=0)
            ax.set_xlim(lo-.5,hi+.5)
            ax.tick_params(labelsize=8)
        axes[-1,col].set_xlabel("Fila en el orden original del CSV")
    fig.savefig(out)
    plt.close(fig)


def figures(out, groups, rows, pairs, sequences, cuts, events, series):
    magnitudes_and_simultaneity(out,pairs,events)
    selected = []
    specifications = [
       ("01_secuencia_superpuesta",events.sort_values(["mayores_secuencias","grupos"],ascending=False)),
       ("02_ajuste_horario",events.sort_values(["diferencias_reloj_original","grupos"],ascending=False)),
       ("03_caso_aislado",events[events.grupos.eq(1)].sort_values(["excedentes","delta_fila_max"],ascending=False)),
    ]
    folder=out/"figuras"
    folder.mkdir(exist_ok=True)
    for prefix, choice in specifications:
        candidates = choice[~choice.evento.isin({r["evento"] for r in selected})]
        if candidates.empty:
            continue
        event = next(candidates.itertuples())
        filename=f"figuras/{prefix}.pdf"
        plot_event(out/filename,event,pairs,series[event.estacion,event.anio])
        selected.append(dict(evento=event.evento,estacion=event.estacion,
                             utc_min=event.utc_min,utc_max=event.utc_max,grupos=event.grupos,archivo=filename))
    pd.DataFrame(selected).to_csv(out/"FIGURAS.tsv",sep="\t",index=False)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--codex",type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument("--salida",type=Path,default=Path(__file__).resolve().parent)
    a = p.parse_args()
    a.salida.mkdir(parents=True,exist_ok=True)
    counts, overlaps, groups, rows, frames, series, numeric = collect(a.codex)
    pairs, sequences, cuts, events = pairs_and_sequences(frames,rows,groups,series,numeric)
    cross = groups.groupby("utc").filter(lambda g:g.estacion.nunique()>1)
    prior = pd.read_csv(a.codex/"DUPLICADOS_IDENTICOS/GRUPOS.tsv",sep="\t",parse_dates=["utc"])
    linked = groups[["evento","grupo","estacion","utc"]].merge(
        prior[["grupo","estacion","utc"]],on="utc",suffixes=("_residual","_ya_estudiado"))
    linked = linked[linked.estacion_residual.ne(linked.estacion_ya_estudiado)]
    summary = groups.groupby(["estacion","anio","fecha_utc","filas"]).agg(
        grupos=("grupo","count"),registros=("filas","sum"),excedentes=("excedentes","sum")).reset_index()
    for name, f in [("BALANCE",counts),("MARCAS_COMPARTIDAS_CON_RACHAS",overlaps),
        ("GRUPOS",groups),("REGISTROS",rows),("PARES",pairs),("SECUENCIAS",sequences),
        ("RETROCESOS_VINCULADOS",cuts),("ACONTECIMIENTOS",events),
        ("SIMULTANEOS",cross),("COINCIDENCIAS_CON_DUPLICADOS_IDENTICOS",linked),("RESUMEN",summary)]:
        f.to_csv(a.salida/f"{name}.tsv",sep="\t",index=False)
    figures(a.salida,groups,rows,pairs,sequences,cuts,events,series)


if __name__=="__main__":
    main()
