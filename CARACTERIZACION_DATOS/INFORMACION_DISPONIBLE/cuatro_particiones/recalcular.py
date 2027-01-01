#!/usr/bin/env python3
"""Tamaño efectivo y grados de libertad con las cuatro particiones y el índice de humo en N4.

Reutiliza sin cambios las funciones del diagnóstico anterior (directorio superior) y exige
que reproduzcan sus tablas en los bloques que se conservan. Solo desarrollo, solo CPU.

  recalcular.py casos    casos y tamaño efectivo
  recalcular.py grados --curados DIR    grados de libertad (requiere el índice de humo)
"""
import argparse
import multiprocessing as mp
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.dont_write_bytecode = True
AQUI = Path(__file__).resolve().parent
PREVIO = AQUI.parent
REPO = AQUI.parents[2]
sys.path.insert(0, str(PREVIO))
import entradas as ent  # noqa: E402
import insumos as ins  # noqa: E402
import referencias as ref  # noqa: E402
from analizar import COLUMNS, Fold, ts  # noqa: E402

PARTICIONES = (
    Fold("particion_1", ts("2019-09-01"), ts("2019-10-29")),
    Fold("particion_2", ts("2019-10-29"), ts("2020-01-01")),
    Fold("particion_3", ts("2020-01-01"), ts("2020-03-01")),
    Fold("particion_4", ts("2020-03-01"), ins.STOP),
    Fold("desarrollo", ins.STOP, None),
)
# Bloques idénticos en el diagnóstico anterior.
ANTES = {"particion_2": "division_1", "particion_3": "division_2",
         "particion_4": "division_3", "desarrollo": "desarrollo"}
D = {}


def cotejar(nuevo, tabla, claves, valor, margen=0):
    viejo = pd.read_csv(PREVIO / "tablas" / tabla, sep="\t")
    n = nuevo[nuevo["division"].isin(ANTES)].assign(division=lambda x: x["division"].map(ANTES))
    j = n.merge(viejo, on=claves, suffixes=("", "_previo"), validate="one_to_one")
    assert len(j) == len(n) > 0, (len(j), len(n))
    np.testing.assert_allclose(j[valor], j[valor + "_previo"], rtol=1e-6, atol=margen)
    iguales = np.isclose(j[valor], j[valor + "_previo"], rtol=1e-6, atol=0).sum()
    print(f"{tabla}: {iguales} de {len(j)} valores reproducidos")


def casos():
    pm, _ = ins.load_fiuna(REPO)
    persistencia = pm.ffill().shift(1).to_numpy()
    filas, efectivos = [], []
    for p in PARTICIONES:
        ciclo, sin_bloque, _ = ref.cycle_profile(pm, p.train_hours())
        for h in ref.HORIZONS:
            y = pm.shift(1 - h).to_numpy()
            dia = pm.shift(25 - h).to_numpy()
            c = pd.DataFrame(ciclo).shift(1 - h).to_numpy()
            s = pd.DataFrame(sin_bloque).shift(1 - h).to_numpy()
            for rol in p.roles():
                t = p.geometry(rol, h)
                e = (persistencia - y)[t]
                ok = np.isfinite(e) & np.isfinite(dia[t])
                filas.append((p.name, rol, h, np.isfinite(y[t]).sum(), np.isfinite(e).sum(),
                              (ok & np.isfinite(c[t])).sum(), (ok & np.isfinite(s[t])).sum()))
                # Mismo estimador; el cuadrático se agrega porque la métrica principal es la RMSE.
                for tipo, v in (("absoluto", np.abs(e)), ("cuadratico", e ** 2)):
                    ref.effective_sizes(v, (p.name, rol), h, tipo, efectivos)
    n = pd.DataFrame(filas, columns="division fase horizonte n_con_objetivo n_persistencia "
                     "n_comunes n_comunes_ciclo_sin_bloque".split())
    ef = pd.DataFrame(efectivos, columns=COLUMNS["casos_efectivos"].split())
    cotejar(ef[ef["error"].eq("absoluto")], "casos_efectivos.tsv",
            ["division", "fase", "horizonte", "error", "metodo", "truncamiento_h"], "n_efectivo")
    previo = pd.read_csv(PREVIO / "tablas/casos.tsv", sep="\t").query("grupo == 'todas'")
    m = n.assign(division=n["division"].map(ANTES)).dropna().merge(
        previo, on=["division", "fase", "horizonte"], suffixes=("", "_previo"))
    assert len(m) == 35 and (m["n_comunes"] == m["n_comunes_previo"]).all()
    escribir(n, "casos.tsv")
    escribir(ef, "casos_efectivos.tsv")
    print(n[n["horizonte"].eq(1)].to_string(index=False))
    for tipo in ("absoluto", "cuadratico"):
        r = ef.query("error == @tipo and metodo == 'espaciotemporal_bartlett' and truncamiento_h == 168")
        print(tipo, r.pivot(index=["division", "fase"], columns="horizonte", values="n_efectivo").round(0).to_string(), sep="\n")


def grado(arg):
    w, cob, p, h = arg
    local, completa, opcional = D[w]
    fuego, clima, humo = D["fuego"], D["clima"], D["humo"]
    niveles = []
    for r in ins.DELAYS:
        n2, n3, n4v = ent.level_inputs(local, clima, fuego, r)
        if r == 3:
            niveles += [("N1", 0, local), ("N2", 0, n2), ("N4_exposicion_previa", r, n4v)]
        niveles += [("N3", r, n3), ("N4", r, np.concatenate((n3, ent.broadcast(humo)), axis=-1))]
    filas = []
    for nombre, r, x in niveles:
        cobertura = completa & np.isfinite(x).all(axis=-1) if cob == "completa" else opcional
        n, dim, eig = ent.effective_df(x, p.geometry("entrenamiento", h), cobertura)
        # La tolerancia previa (precisión de máquina) a veces cuenta como rango un autovalor
        # nulo con ruido de redondeo; aquí se exige 1e-10 del máximo y se guarda la separación.
        firmes = eig[eig > 1e-10 * eig[-1]]
        ruido = eig[len(eig) - len(firmes) - 1] / eig[-1] if len(firmes) < len(eig) else 0.0
        filas += [(p.name, h, w, nombre, r, cob, n, x.shape[-1], dim, len(firmes), lam,
                   1 + np.sum(firmes / (firmes + lam)), firmes[0] / eig[-1], ruido)
                  for lam in ent.PENALTIES]
    return filas


def grados(curados, procesos):
    pm, humedad = ins.load_fiuna(REPO)
    D["clima"] = ins.load_weather(REPO, humedad)
    D["fuego"] = ins.build_fire_inputs(curados)
    s = pd.read_csv(AQUI / "tablas/indice_humo_prediccion.csv", parse_dates=["origen_utc"])
    s = s.set_index(s["origen_utc"].dt.tz_localize("UTC"))["indice_prediccion"]
    assert s.index.equals(ins.GRID) or (s.index == ins.GRID).all()
    assert np.isfinite(s).all() and s.ge(0).all()
    D["humo"] = s.to_numpy()[:, None]
    for w in ent.WINDOWS:
        D[w] = ent.local_inputs(pm, w)
    tareas = [(w, c, p, h) for w in ent.WINDOWS for c in ("completa", "75pct_mediana")
              for p in PARTICIONES for h in ref.HORIZONS]
    with mp.get_context("fork").Pool(procesos) as pool:
        filas = sum(pool.map(grado, tareas, chunksize=1), [])
    g = pd.DataFrame(filas, columns=COLUMNS["grados_libertad"].split()
                     + ["menor_autovalor_rel", "mayor_descartado_rel"])
    escribir(g, "grados_libertad.tsv")
    print(f"autovalores relativos: menor conservado {g['menor_autovalor_rel'].min():.1e}, "
          f"mayor descartado {g['mayor_descartado_rel'].max():.1e}")
    prueba = g[g["nivel"].ne("N4")].replace({"nivel": {"N4_exposicion_previa": "N4"}})
    claves = ["division", "horizonte", "ventana_h", "nivel", "retraso_h", "cobertura", "lambda"]
    cotejar(prueba[prueba["lambda"].gt(0)], "grados_libertad.tsv", claves, "grados_libertad")
    cotejar(prueba[prueba["lambda"].eq(0)], "grados_libertad.tsv", claves, "grados_libertad", margen=1)
    r = g[g["horizonte"].eq(1) & g["retraso_h"].isin([0, 3]) & g["lambda"].isin([0, .01, .1, 1, 10, 100])]
    for p in ("desarrollo", "particion_1"):
        print(p, r[r["division"].eq(p)].pivot(index=["cobertura", "ventana_h", "nivel", "n_entradas"],
              columns="lambda", values="grados_libertad").round(2).to_string(), sep="\n")


def escribir(t, nombre):
    t.to_csv(AQUI / "tablas" / nombre, sep="\t", index=False, float_format="%.9g", na_rep="NA")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("modo", choices=("casos", "grados"))
    ap.add_argument("--curados", type=Path)
    ap.add_argument("--procesos", type=int, default=16)
    a = ap.parse_args()
    casos() if a.modo == "casos" else grados(a.curados, a.procesos)
