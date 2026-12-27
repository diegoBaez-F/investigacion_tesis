#!/usr/bin/env python3
"""Compara el criterio publicado de la corrida 1 con los dos de la corrida 2."""

import argparse
from pathlib import Path

import pandas as pd


def overview(frame, family, metric, edition):
    frame = frame.query("evaluacion == 'tres_validaciones' and grupo == 'once'").copy()
    frame = frame.loc[frame["familia"].eq(family)]
    frame["contraste"] = frame["nivel"] + "_frente_a_" + frame["nivel_base"]
    frame.loc[frame["nivel"].eq("N1"), "contraste"] = "N1_frente_a_referencia"
    keep = ["horizonte","temporada","tipo_evento","fase","nivel","retraso_h","contraste"]
    frame["error"] = metric
    fields = ["nivel_base","n","error","delta_error","ic95_inf","ic95_sup","cumple"]
    return frame[keep+fields].rename(columns={field: f"{field}_{edition}" for field in fields})


def compare(first, second, dest):
    old = pd.read_csv(first,sep="\t").rename(columns={"delta_mae":"delta_error"})
    new = pd.read_csv(second,sep="\t")
    variants = [("cresta","cresta","rmse"),("arboles","arboles","rmse"),
                ("arboles","arboles_absolutos","mae")]
    results=[]
    for old_family,new_family,error in variants:
        prior=overview(old,old_family,"mae","corrida1")
        current=overview(new,new_family,error,"corrida2")
        shared=prior.columns.intersection(current.columns).tolist()
        diff=prior.merge(current,on=shared,how="outer",validate="one_to_one")
        diff.insert(0,"familia_corrida2",new_family)
        diff.insert(0,"familia_corrida1",old_family)
        diff["cambio_criterio"] = diff["cumple_corrida1"] + "_a_" + diff["cumple_corrida2"]
        results.append(diff)
    pd.concat(results,ignore_index=True).to_csv(dest,sep="\t",index=False,float_format="%.9g",na_rep="NA")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primera",type=Path,default=Path(__file__).parent/"corrida_1/tablas/ganancias.tsv")
    parser.add_argument("--segunda",type=Path,default=Path(__file__).parent/"tablas/ganancias.tsv")
    parser.add_argument("--salida",type=Path,default=Path(__file__).parent/"tablas/comparacion_corridas.tsv")
    args=parser.parse_args()
    compare(args.primera,args.segunda,args.salida)
