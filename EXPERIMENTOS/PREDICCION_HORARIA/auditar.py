#!/usr/bin/env python3
"""Audita el origen, la partición y la persistencia en el horizonte de una hora."""

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from ajustar import Development
from evaluar import collect, regions
from preparar import config_guard


def check_fold(data, fold, config):
    c = data.case(fold,1)
    cutoff,end = data.dates(fold)
    values = data.pm.to_numpy()
    rng = np.random.default_rng(config["semillas"]["control_futuro"])
    for ids in c.train.values():
        stamp = data.grid[ids//11]
        assert (stamp+data.var.HOUR < cutoff).all()
        assert not np.intersect1d(ids,c.eval).size
        np.testing.assert_array_equal(c.y[ids], values[ids//11,ids%11])
    sample = np.unique(np.r_[c.eval[0],c.eval[-1],rng.choice(c.eval,min(250,len(c.eval)),replace=False)])
    for row in sample:
        t,s = divmod(row,11)
        known = np.flatnonzero(np.isfinite(values[:t,s]))
        assert len(known) and known[-1] < t
        np.testing.assert_equal(data.last[t,s],values[known[-1],s])
        np.testing.assert_equal(c.y[row],values[t,s])
        for w in config["ventanas_h"]:
            expected = np.r_[values[:t,s][::-1][:w],np.full(max(w-t,0),np.nan)].astype(np.float32)
            np.testing.assert_array_equal(data.history[w][row,:w],expected)
    # Alterar todos los registros de PM desde el inicio de la validación
    # permite cotejar la independencia de las columnas de entrenamiento.
    import entradas
    modified = data.pm.copy()
    original = data.pm.loc[data.grid >= cutoff]
    modified.loc[data.grid >= cutoff] = rng.normal(10000,1000,original.shape)
    for w,ids in c.train.items():
        rebuilt = entradas.local_inputs(modified,w)[0].astype(np.float32).reshape(len(data.grid)*11,-1)
        np.testing.assert_array_equal(data.history[w][ids],rebuilt[ids])
    return {"division":fold,"casos_de_validacion":len(c.eval),"casos_reconstruidos_independientemente":len(sample),
            "max_cierre_del_objetivo_de_entrenamiento":max(
                (data.grid[ids[-1]//11]+data.var.HOUR).isoformat() for ids in c.train.values()),
            "inicio_de_validacion":cutoff.isoformat(),"fin_exclusivo":end.isoformat(),
            "prueba_invariancia_entrenamiento":True}



def large_gain_diagnostics(data, alerts):
    selected = alerts[alerts["activa_revision"]]
    cached = {}
    details = []
    for row in selected.itertuples(index=False):
        folds = ([f for f in data.config["divisiones"] if f!="complementaria"]
                 if row.division=="desarrollo_validado" else [row.division])
        errors,baselines,present = [],[],[]
        key = (row.familia,row.nivel,row.retraso_h)
        for fold in folds:
            if fold not in cached:
                event_info,_=regions(data,fold)
                cached[fold]=collect(data,fold,1,event_info)
            rec=cached[fold]
            use=rec["common"]
            errors.extend(np.abs(rec["err"][key][use]))
            baselines.extend(np.abs(rec["err"][("referencia","persistencia",0)][use]))
            present.extend(rec["immediate"][use])
        pred,base,immediate=np.asarray(errors),np.asarray(baselines),np.asarray(present)
        np.testing.assert_allclose(row.reduccion_mae,1-pred.mean()/base.mean(),atol=1e-9)
        p99=np.quantile(base,.99)
        bulk=base<=p99
        details.append({"division":row.division,"familia":row.familia,"nivel":row.nivel,
                        "retraso_h":int(row.retraso_h),"p99_del_error_absoluto_de_persistencia":float(p99),
                        "n_sin_cola_superior":int(bulk.sum()),
                        "reduccion_mae_sin_cola_superior":float(1-pred[bulk].mean()/base[bulk].mean()),
                        "n_con_ultima_hora":int(immediate.sum()),
                        "reduccion_mae_con_ultima_hora":float(1-pred[immediate].mean()/base[immediate].mean())})
    return details


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo",type=Path,default=Path(__file__).resolve().parents[2])
    p.add_argument("--temporal",type=Path,required=True)
    p.add_argument("--salida",type=Path,required=True)
    args=p.parse_args()
    config,digest=config_guard(Path(__file__).with_name("configuracion.json"))
    data=Development(args.repo,args.temporal,config,digest)
    alerts=pd.read_csv(args.salida/"tablas/alertas_h1.tsv",sep="\t")
    alerts["activa_revision"]=alerts["activa_revision"].astype(bool)
    checks=[check_fold(data,fold,config) for fold in config["divisiones"]]
    proof={"sha256_configuracion":digest,"limite_relativo":config["alerta_ganancia_relativa_h1"],
           "n_alertas":int(alerts["activa_revision"].sum()),"controles_h1":checks,
           "sensibilidades_de_alertas":large_gain_diagnostics(data,alerts),
           "resultado_controles_temporales":"sin entradas posteriores al corte en los controles ejecutados"}
    (args.salida/"AUDITORIA_1H.json").write_text(json.dumps(proof,indent=2,ensure_ascii=False)+"\n")


if __name__=="__main__":
    main()
