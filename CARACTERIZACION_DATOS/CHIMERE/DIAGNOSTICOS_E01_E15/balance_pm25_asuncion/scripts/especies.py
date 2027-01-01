"""Recorta las 12 especies del PM2,5 (tamaños 1-7) en el recuadro de Asunción. Solo lee.

uso: especies.py DESTINO   (procesa los días cuyos archivos estén en este nodo)
"""
import multiprocessing as mp
import os
import sys

import netCDF4 as nc
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extraer import CH, ESP_DEP, EPISODIOS, MM, NA, caja, dias  # noqa: E402

EMITIDAS = ["BCAR", "OCAR", "PPM", "H2SO4"]


def horas(d):
    x = d["Times"][:]
    if d["Times"].dtype.kind == "f":
        x = x.astype("int64")
    return np.array(["".join(c for c in str(v) if c.isdigit())[:10] for v in x])


def tarea(a):
    ep, dia, destino = a
    s = dia.strftime("%Y%m%d")
    try:
        o = nc.Dataset(CH.format(s, "out"))
        out = {"t": horas(o), "especies": np.array(ESP_DEP),
               "conc": np.stack([caja(o["b" + e])[:, :7].sum(axis=1) for e in ESP_DEP])}   # [esp, t, z, y, x] ug/m3
        dif = np.abs(out["conc"].sum(axis=0) - caja(o["PM25"])) / np.maximum(caja(o["PM25"]), 1e-3)
        out["control_suma"] = np.float32(dif.max())
        for nombre, tipo in (("e_antr", "aem"), ("e_inc", "fem")):
            d = nc.Dataset(CH.format(s, tipo))
            out[nombre] = np.stack([caja(d[e + "_fin"]).sum(axis=1) * (MM[e + "_fin"] / NA * 1e4) for e in EMITIDAS])  # g/m2/s
        d = nc.Dataset(CH.format(s, "dep"))
        out["t_dep"] = horas(d)
        out["dep"] = np.stack([sum(caja(d[f"{e}_aerbin{c}"])[:, :7].sum(axis=1) for c in ("DRY", "WET")) * 1e4
                               for e in ESP_DEP])                                           # g/m2 en 6 h
        np.savez_compressed(f"{destino}/esp_{ep}_{s}.npz", **out)
        return ep, s, float(out["control_suma"]), ""
    except Exception as e:
        return ep, s, 0.0, f"{type(e).__name__}: {e}"[:200]


if __name__ == "__main__":
    destino = sys.argv[1]
    trabajos = [(ep, d, destino) for ep in EPISODIOS for d in dias(ep)
                if os.path.exists(CH.format(d.strftime("%Y%m%d"), "out"))
                and not os.path.exists(f"{destino}/esp_{ep}_{d:%Y%m%d}.npz")]
    with mp.Pool(int(os.environ.get("PROCESOS", "8"))) as p:
        res = p.map(tarea, trabajos, chunksize=1)
    mal = [r for r in res if r[3]]
    print(f"tareas {len(res)} | con error {len(mal)} | máx. diferencia suma de especies - PM25 {max((r[2] for r in res), default=0):.1e}")
    for r in mal[:20]:
        print("  ", r)
