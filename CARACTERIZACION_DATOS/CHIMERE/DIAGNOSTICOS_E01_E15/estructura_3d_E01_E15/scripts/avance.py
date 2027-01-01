#!/usr/bin/env python3
"""Agrupa las llegadas de frente contiguas (hasta 2 celdas y 1 h) en el dominio.

uso: avance.py EPISODIO
"""
import csv
import datetime as dt
import sys
from scipy.ndimage import binary_dilation, label
import numpy as np
from eventos import cargar, frentes, D, a_local


def procesar_avance(ep):
    d = cargar(ep, ["t", "u10", "v10", "t2", "psfc"])
    f0 = np.load(sorted((D / "datos").glob(ep + "_*.npz"))[0])
    lat, lon, hgt = f0["lat"], f0["lon"], f0["hgt"]
    F, c, _ = frentes(d["v10"], d["psfc"], d["t2"])
    loc = [a_local(dt.datetime.strptime(x, "%Y%m%d%H")).strftime("%d/%m %H:%M") for x in d["t"]]

    filas = []
    if F.any():
        g = np.zeros((3, 5, 5), bool)
        g[1] = True
        g[0, 1:4, 1:4] = g[2, 1:4, 1:4] = True
        L, _ = label(binary_dilation(F, g), np.ones((3, 3, 3)))
        ids, m = np.unique(L[F], return_counts=True)
        for i, cnt in sorted(zip(ids, m), key=lambda x: -x[1])[:12]:
            h, j, x = np.where(F & (L == i))
            filas.append([
                loc[h.min()], loc[h.max()], int(cnt),
                *(round(float(v), 1) for v in (lat[j, x].min(), lat[j, x].max(), lon[j, x].min(), lon[j, x].max())),
                round(float(np.median(hgt[j, x])))
            ])

    sal = D / "salidas" / ep
    sal.mkdir(parents=True, exist_ok=True)
    with open(sal / "grupos_frente.tsv", "w") as o:
        W = csv.writer(o, delimiter="\t")
        W.writerow("inicio_local fin_local celdas lat_min lat_max lon_min lon_max terreno_mediano_m".split())
        W.writerows(filas)
    print(f"  -> {ep} grupos_frente: {len(filas)} grupos principales (total celdas-hora frente={int(F.sum())})")


if __name__ == "__main__":
    for ep in sys.argv[1:]:
        procesar_avance(ep)
