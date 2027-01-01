#!/usr/bin/env python3
"""Índice de humo con la emisión disponible en el origen, desde las dispersiones archivadas.

La emisión del día D se usa desde las 07 UTC de D+1. El último día disponible en el origen t
es δ(t) = d(t)-1 desde las 07 UTC y d(t)-2 antes; las horas h posteriores a δ(t) usan la
emisión de ese día: W_{min(d(h), δ(t))}. También recalcula el índice retrospectivo, W_{d(h)}, y exige que
coincida con la serie archivada. Solo desarrollo; no ejecuta HYSPLIT ni lee PM2,5.

  indice_humo_prediccion.py --muestra 64   mide el costo sin escribir
  indice_humo_prediccion.py                produce la serie
"""
import argparse
import csv
import datetime as dt
import multiprocessing as mp
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
AQUI = Path(__file__).resolve().parent
ARCHIVO = AQUI.parents[1] / "HYSPLIT_PROCEDENCIA/paso4_serie_humo"
sys.path.insert(0, str(ARCHIVO / "scripts"))
import serie  # noqa: E402

CORRIDAS = Path("/home/dbaez/paso4_humo_serie_20261227/runs")
HORA_GFAS = 7
INICIO, FIN = dt.datetime(2019, 4, 1), dt.datetime(2020, 5, 1)


def indices(t):
    campos = serie.comprobar_cdump(CORRIDAS / t.strftime("%Y%m%d%H") / "cdump", t)
    ultimo = t.date() - dt.timedelta(days=1 if t.hour >= HORA_GFAS else 2)
    retro = pred = sustituido = 0.0
    for a, _, conc in campos:
        r = float((serie.W[a.date()] * conc).sum())
        p = r
        if a.date() > ultimo:
            p = float((serie.W[ultimo] * conc).sum())
            sustituido += p
        retro += r
        pred += p
    return t, 1e9 * pred, 1e9 * retro, 1e9 * sustituido


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--muestra", type=int)
    ap.add_argument("--procesos", type=int, default=32)
    args = ap.parse_args()
    ts = [INICIO + i * serie.H1 for i in range(int((FIN - INICIO) / serie.H1))]
    total = len(ts)
    if args.muestra:
        ts = ts[::total // args.muestra][:args.muestra]
    ini = time.time()
    dias = serie.dias_necesarios(ts)
    assert dias[-1] < FIN.date()
    assert not serie.cargar_emisiones(dias), "faltan días de GFAS"
    carga = time.time() - ini
    with mp.get_context("fork").Pool(args.procesos) as p:
        res = p.map(indices, ts, chunksize=1 if args.muestra else 8)
    calculo = time.time() - ini - carga
    with open(ARCHIVO / "salidas/humo_horario.csv") as f:
        ref = {r["llegada_utc"]: r["humo_ugm3"] for r in csv.DictReader(f)}
    iguales = sum(f"{r:.6f}" == ref[f"{t:%Y-%m-%d %H:%M}"] for t, _, r, _ in res)
    print(f"emisiones {carga:.0f} s | {len(ts)} orígenes en {calculo:.0f} s | "
          f"proyección para {total}: {calculo * total / len(ts) / 60:.1f} min")
    print(f"índice retrospectivo idéntico al archivado: {iguales}/{len(ts)}")
    assert iguales == len(ts)
    if args.muestra:
        return
    with open(AQUI / "tablas/indice_humo_prediccion.csv", "w") as f:
        f.write("origen_utc,indice_prediccion,indice_retrospectivo,aporte_sustituido\n")
        for t, p, r, e in res:
            f.write(f"{t:%Y-%m-%d %H:%M},{p:.6f},{r:.6f},{e:.6f}\n")


if __name__ == "__main__":
    main()
