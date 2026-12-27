#!/usr/bin/env python3
"""Evalúa sobre pares comunes, fases de episodios y bloques de siete días."""

import argparse
from itertools import product
import json
from pathlib import Path

import numpy as np
import pandas as pd

from ajustar import Development, FAMILIES, family_criterion, schedule_error
from preparar import config_guard

GROUPS = ("once", "desde_2019", "cerrito")
PANELS = ("tres_referencias", "modelos_y_persistencia")
REFERENCES = (("referencia", "persistencia", 0), ("referencia", "dia_anterior", 0),
              ("referencia", "ciclo_media", 0), ("referencia", "ciclo_mediana", 0))


def model_keys(config):
    return [*REFERENCES, *((fam,level,delay) for fam,level in product(FAMILIES,config["niveles"])
                          for delay in ((0,) if level in ("N1","N2") else config["latencia_focos_h"]))]


def regions(data, fold):
    cutoff, end = data.dates(fold)
    grid = data.grid
    dates = (grid >= cutoff) & (grid < end)
    threshold = data.pm.loc[grid < cutoff].quantile(data.config["episodios"]["percentil"]/100)
    spells = data.episodes.spells(data.pm,threshold,dates)
    events = data.episodes.regional_events(spells)
    phase = np.full((len(grid),11), "",dtype="U12")
    kind = np.full((len(grid),11), "",dtype="U12")
    event_id = np.full((len(grid),11), "",dtype="U28")
    stages = data.config["episodios"]
    high = data.pm.gt(threshold).to_numpy()
    entries = []
    for k,members in enumerate(events,1):
        first,last = members[0].start,max(s.end for s in members)
        active = np.zeros((last-first,11),dtype=bool)
        for spell in members:
            active[spell.start-first:spell.end-first,spell.station-1] = True
        peak = int(high[first:last].sum(axis=1).max())
        peak_spells = int(active.sum(axis=1).max())
        scope = "regional" if peak >= stages["regional_estaciones_simultaneas"] else "menor"
        ident = f"{fold}_{k:03d}"
        entries.append((fold,ident,grid[first].isoformat(),(grid[0]+last*data.var.HOUR).isoformat(),
                        last-first,scope,peak,peak_spells,",".join(str(s) for s in sorted({s.station for s in members})),
                        len(members),int(active.sum())))
        for spell in members:
            station = spell.station-1
            onset_end = spell.start+stages["duracion_min_h"]
            phase[spell.start:onset_end,station] = "inicio"
            phase[onset_end:spell.end,station] = "permanencia"
            kind[spell.start:spell.end,station] = scope
            event_id[spell.start:spell.end,station] = ident
    end_pos = np.searchsorted(grid,end)
    for row,members in zip(entries,events):
        for spell in members:
            ix = np.arange(spell.end,min(end_pos,spell.end+stages["disipacion_h"]))
            ok = phase[ix,spell.station-1] == ""
            ix = ix[ok]
            phase[ix,spell.station-1] = "disipacion"
            kind[ix,spell.station-1] = row[5]
            event_id[ix,spell.station-1] = row[1]
    return (threshold.to_numpy(),phase,kind,event_id),entries


def collect(data, fold, h, event_info):
    case = data.case(fold,h)
    rows = case.eval
    origin,station = rows//11,rows%11
    target = origin+h-1
    threshold,phase,kind,event_id = event_info
    truth = case.y[rows]
    outcome = {"y": truth, "origin": origin, "time": target, "station": station,
               "common": case.common, "p90": threshold[station], "phase": phase[target,station],
               "kind": kind[target,station], "event": event_id[target,station],
               "burn": data.grid[target].month.isin(data.config["temporada_quemas_meses"])}
    models = {("referencia",name,0): values for name,values in case.refs.items()}
    for level in data.config["niveles"]:
        for delay in ((0,) if level in ("N1","N2") else data.config["latencia_focos_h"]):
            with np.load(data.directory/"pronosticos"/f"{fold}_{h}_{level}_{delay}.npz") as values:
                assert np.array_equal(values["ids"],rows)
                for fam in FAMILIES:
                    models[(fam,level,delay)] = values[fam]
    outcome["pred"] = models
    outcome["err"] = {key:pred-truth for key,pred in models.items()}
    cutoff,end = data.dates(fold)
    outcome["n_days"] = (end-cutoff).days
    outcome["days"] = np.asarray((data.grid[target].normalize()-cutoff).days)
    outcome["immediate"] = np.isfinite(data.pm.to_numpy()[np.maximum(origin-1,0),station]) & (origin>0)
    return outcome


def subset(records, group, panel, season, scope="todas", phase="todas"):
    flags = records["common"].copy() if panel == "tres_referencias" else np.ones(len(records["y"]),bool)
    if group == "desde_2019":
        flags &= records["station"] > 0
    elif group == "cerrito":
        flags &= records["station"] == 10
    if season != "todas":
        flags &= records["burn"] == (season == "quemas")
    if scope != "todas":
        flags &= records["kind"] == scope
    if phase == "episodio":
        flags &= np.isin(records["phase"],["inicio","permanencia"])
    elif phase != "todas":
        flags &= records["phase"] == phase
    return flags


def metrics(chunks, key, label, h, group, panel, season, scope, phase, output):
    errors,pairs,bases,events = [],[],[],[]
    evaluated,tp,fn,fp,tn = 0,0,0,0,0
    for _,rec in chunks:
        flags = subset(rec,group,panel,season,scope,phase)
        current = rec["err"][key]
        finite = np.isfinite(current)
        covered = flags & finite
        errors.append(current[covered])
        base = rec["err"][("referencia","persistencia",0)]
        paired = covered & np.isfinite(base)
        pairs.append(current[paired])
        bases.append(base[paired])
        check = covered & np.isfinite(rec["p90"])
        obs = rec["y"][check] > rec["p90"][check]
        pred = rec["pred"][key][check] > rec["p90"][check]
        evaluated += check.sum()
        tp += (obs & pred).sum()
        fn += (obs & ~pred).sum()
        fp += (~obs & pred).sum()
        tn += (~obs & ~pred).sum()
        events.extend(rec["event"][covered & (rec["event"] != "")])
    error = np.concatenate(errors)
    ycomp,base = np.concatenate(pairs),np.concatenate(bases)
    n = len(error)
    mae = np.abs(error).mean() if n else np.nan
    rmse = np.sqrt(np.square(error).mean()) if n else np.nan
    denom = np.abs(base).mean() if len(base) else np.nan
    gain = 1 - np.abs(ycomp).mean()/denom if denom > 0 else np.nan
    output.append((label,h,group,panel,season,scope,phase,*key,n,mae,rmse,gain,len(set(events)),
                   evaluated,tp,fn,fp,tn))


def block_weights(config, durations):
    rng = np.random.default_rng(config["semillas"]["remuestreo"])
    span = config["remuestreo"]["longitud_dias"]
    reps = config["remuestreo"]["replicas"]
    per_fold = {}
    for fold, days in durations.items():
        starts = rng.integers(days,size=(reps,int(np.ceil(days/span)),1))
        choices = ((starts+np.arange(span))%days).reshape(reps,-1)[:,:days]
        per_fold[fold] = np.stack([np.bincount(row,minlength=days) for row in choices]).astype(float)
    return per_fold


def contrast(chunks, key, base, h, group, season, scope, phase, state, weights, config):
    metric = family_criterion(config, key[0])["error"]
    means,numbers = {},{}
    boot_a,boot_b,boot_count = 0.,0.,0.
    total_a,total_b,n = 0.,0.,0
    for fold,rec in chunks:
        use = subset(rec,group,"tres_referencias",season,scope,phase)
        use &= np.isfinite(rec["err"][key]) & np.isfinite(rec["err"][base])
        new,old = rec["err"][key][use],rec["err"][base][use]
        loss_a,loss_b = (np.square(new),np.square(old)) if metric=="rmse" else (np.abs(new),np.abs(old))
        days = rec["days"][use]
        count = np.bincount(days,minlength=rec["n_days"])
        numbers[fold],means[fold] = len(new), (
            schedule_error(new,metric)-schedule_error(old,metric) if len(new) else np.nan
        )
        if len(new):
            daily_a = np.bincount(days,weights=loss_a,minlength=rec["n_days"])
            daily_b = np.bincount(days,weights=loss_b,minlength=rec["n_days"])
            boot_a += weights[fold]@daily_a
            boot_b += weights[fold]@daily_b
            boot_count += weights[fold]@count
            total_a += loss_a.sum()
            total_b += loss_b.sum()
            n += len(new)
    observed,low,high = np.nan,np.nan,np.nan
    if n:
        valid = boot_count>0
        draw_a,draw_b = boot_a[valid]/boot_count[valid],boot_b[valid]/boot_count[valid]
        if metric=="rmse":
            fraction = np.sqrt(draw_a)-np.sqrt(draw_b)
            observed = np.sqrt(total_a/n)-np.sqrt(total_b/n)
        else:
            fraction = draw_a-draw_b
            observed = (total_a-total_b)/n
        alpha = (1-config["remuestreo"]["nivel"])/2
        if len(fraction):
            low,high = np.quantile(fraction,[alpha,1-alpha])
    rule = "no_aplica"
    if state == "tres_validaciones":
        rule = "no_evaluable" if not all(numbers.values()) else (
            "si" if all(v<0 for v in means.values()) and high<0 else "no")
    divs = ("division_1","division_2","division_3","complementaria")
    return (state,h,group,season,scope,phase,metric,*key,*base,n,observed,
            low,high,rule,*[numbers.get(f,np.nan) for f in divs],*[means.get(f,np.nan) for f in divs])


def best_references(chunks,h,config):
    choices,details = {},[]
    for name,criterion in config["criterios"].items():
        metric=criterion["error"]
        options=(*REFERENCES[:2],("referencia","ciclo_"+criterion["ciclo"],0))
        scores=[]
        counts=[int(rec["common"].sum()) for _,rec in chunks]
        assert min(counts)>0
        for option in options:
            values=[schedule_error(rec["err"][option][rec["common"]],metric) for _,rec in chunks]
            scores.append((float(np.mean(values)),values,option))
        choice=min(scores,key=lambda item:item[0])[2]
        choices[name]=choice
        details.extend((h,name,metric,option[1],avg,*values,*counts,option==choice)
                       for avg,values,option in scores)
    return choices,details


def sequences(fam, reference):
    zero = [((fam,"N1",0),reference),((fam,"N2",0),(fam,"N1",0))]
    lags = [pair for l in (3,6) for pair in (
        ((fam,"N3",l),(fam,"N2",0)),((fam,"N4",l),(fam,"N3",l)),((fam,"N4",l),(fam,"N2",0)))]
    return zero+lags


def h1_audit(records, config):
    alerts = []
    for label,chunks in records:
        for key in model_keys(config)[len(REFERENCES):]:
            common_err,common_ref,immediate_err,immediate_ref = [],[],[],[]
            for _,rec in chunks:
                masks = subset(rec,"once","tres_referencias","todas")
                model = np.abs(rec["err"][key])
                naive = np.abs(rec["err"][("referencia","persistencia",0)])
                common_err.extend(model[masks])
                common_ref.extend(naive[masks])
                use = masks & rec["immediate"]
                immediate_err.extend(model[use])
                immediate_ref.extend(naive[use])
            gain = 1-np.mean(common_err)/np.mean(common_ref)
            now = 1-np.mean(immediate_err)/np.mean(immediate_ref)
            alerts.append((label,*key,len(common_err),gain,len(immediate_err),now,
                           bool(gain>=config["alerta_ganancia_relativa_h1"])))
    return alerts


def write(directory, name, rows, columns):
    pd.DataFrame(rows,columns=columns.split()).to_csv(directory/f"{name}.tsv",sep="\t",
                                                      index=False,float_format="%.9g",na_rep="NA")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo",type=Path,default=Path(__file__).resolve().parents[2])
    p.add_argument("--temporal",type=Path,required=True)
    p.add_argument("--salida",type=Path,required=True)
    args = p.parse_args()
    config,digest = config_guard(Path(__file__).with_name("configuracion.json"))
    data = Development(args.repo,args.temporal,config,digest)
    table,event_table,criteria,alerts,reference_table = [],[],[],[],[]
    info = {}
    for fold in config["divisiones"]:
        info[fold],rows = regions(data,fold)
        event_table.extend(rows)

    for h in config["horizontes_h"]:
        cases = {fold:collect(data,fold,h,info[fold]) for fold in config["divisiones"]}
        others = [(f,cases[f]) for f in cases if f!="complementaria"]
        individual = [(fold,[(fold,record)]) for fold,record in cases.items()]
        combined = [*individual,("desarrollo_validado",others)]
        additional = individual[-1][1]
        references,ref_rows = best_references(others,h,config)
        reference_table.extend(ref_rows)
        weights = block_weights(config,{f:r["n_days"] for f,r in cases.items()})
        if h == 1:
            alerts = h1_audit(combined,config)
        keys = model_keys(config)
        for label,chunks in combined:
            for key,group,season in product(keys,GROUPS,("todas","quemas","fuera")):
                metrics(chunks,key,label,h,group,"tres_referencias",season,"todas","todas",table)
            if label != "desarrollo_validado":
                for key,group in product(keys,GROUPS):
                    metrics(chunks,key,label,h,group,"modelos_y_persistencia","todas","todas","todas",table)
            if label in ("desarrollo_validado","complementaria"):
                for key,group,season,scope,phase in product(
                    keys,GROUPS,("todas","quemas","fuera"),("regional","menor"),
                    ("episodio","inicio","permanencia","disipacion")
                ):
                    metrics(chunks,key,label,h,group,"tres_referencias",season,scope,phase,table)
        for state,chunks in (("tres_validaciones",others),("complementaria",additional)):
            for fam in FAMILIES:
                criterion_name = "complementario" if fam == "arboles_absolutos" else "principal"
                for key,base in sequences(fam,references[criterion_name]):
                    for group in GROUPS:
                        criteria.append(contrast(chunks,key,base,h,group,"todas","todas","todas",state,weights,config))
                    if key[1]=="N4" and base[1]=="N2":
                        for season,scope,phase in (
                            ("quemas","regional","episodio"),("fuera","todas","todas"),
                            ("quemas","todas","todas"),("fuera","regional","episodio"),
                        ):
                            criteria.append(contrast(chunks,key,base,h,"once",season,scope,phase,state,weights,config))
        print(f"Evaluación · horizonte {h} h",flush=True)

    args.salida.mkdir(parents=True,exist_ok=True)
    write(args.salida,"metricas",table,
          "division horizonte grupo panel temporada tipo_evento fase familia nivel retraso_h n mae rmse reduccion_mae_persistencia n_eventos n_con_umbral anticipadas omitidas falsas_alarmas negativos_correctos")
    write(args.salida,"eventos_evaluacion",event_table,
          "division evento inicio_utc fin_exclusivo_utc duracion_h tipo max_simultaneas_sobre_p90 max_episodios_simultaneos estaciones_con_episodio n_episodios estaciones_hora_episodio")
    write(args.salida,"ganancias",criteria,
          "evaluacion horizonte grupo temporada tipo_evento fase metrica familia nivel retraso_h familia_base nivel_base retraso_base_h n delta_error ic95_inf ic95_sup cumple n_v1 n_v2 n_v3 n_complementaria delta_v1 delta_v2 delta_v3 delta_complementaria")
    write(args.salida,"alertas_h1",alerts,
          "division familia nivel retraso_h n reduccion_mae n_ultima_hora reduccion_mae_ultima_hora activa_revision")
    write(args.salida,"referencias_n1",reference_table,
          "horizonte analisis metrica referencia error_promedio error_v1 error_v2 error_v3 n_v1 n_v2 n_v3 elegida")
    proof = json.loads((args.temporal/"control_temporal.json").read_text())
    (args.salida.parent/"CONTROL_TEMPORAL.json").write_text(json.dumps(proof,indent=2)+"\n")


if __name__ == "__main__":
    main()
