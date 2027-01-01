#!/usr/bin/env python3
"""¿Es un campo válido el registro escrito pero no declarado?

1. Disposición: los archivos completos comparten posiciones registro a registro.
2. Contenido: finito, no negativo, PM2,5 <= PM10.
3. Continuidad entre el último registro declarado y el primero de la continuación.
4. Contraprueba con solape: el 25/09 el registro no declarado de 2500_24 coincide
   en hora con un registro declarado de 2518_6.
"""
import sys

import h5py
import numpy as np

sys.dont_write_bytecode = True
from extraer import CORTADOS, PLANTILLA, chunks, leer_en, registro_no_declarado, ruta

PARES = dict(zip(CORTADOS, ["2024090404_20", "2024090502_22", "2024090612_12", "2024091906_18"]))


def campo(tag, var, k):
    with h5py.File(ruta(tag), "r") as f:
        return f[var][k]


def n_reg(tag, var="PM25"):
    with h5py.File(ruta(tag), "r") as f:
        return f[var].shape[0]


def dif(a, b):
    a, b = a[0].astype(float), b[0].astype(float)
    return np.mean(np.abs(a - b)), np.corrcoef(a.ravel(), b.ravel())[0, 1]


print("== 1. disposición")
ref = {v: chunks(ruta(PLANTILLA), v)[0] for v in ("PM25", "PM10")}
for tag in ["2024090100_24", "2024090700_24", "2024091800_24", "2024090320_4"]:
    ok = all(chunks(ruta(tag), v)[0][k] == ref[v][k] for v in ref for k in range(n_reg(tag, v)))
    print(tag, "mismas posiciones que la plantilla:", ok)

print("== 2. contenido y 3. continuidad (superficie; media |dif| en µg/m3, r espacial)")
for tag, cont in PARES.items():
    n, pm = registro_no_declarado(tag, "PM25")
    _, pm10 = registro_no_declarado(tag, "PM10")
    with h5py.File(ruta(tag), "r") as f:
        tam = f["PM25"].shape
    molde = chunks(ruta(PLANTILLA), "time_counter")[0]
    t_bruto = leer_en(ruta(tag), *molde[n], "<f8")[0]
    print(f"{tag}: registro {n + 1} | finito {np.isfinite(pm).all()} | min {pm.min():.4g} max {pm.max():.4g}"
          f" | PM25<=PM10 {bool((pm <= pm10 * (1 + 1e-5) + 1e-6).all())} | ceros {(pm == 0).mean():.4f}"
          f" | marca temporal en disco {t_bruto:.0f}")
    previo, siguiente = campo(tag, "PM25", n - 1), campo(cont, "PM25", 0)
    for nombre, a, b in [("anterior→recuperado (1 h)", previo, pm), ("recuperado→continuación (1 h)", pm, siguiente),
                         ("anterior→continuación (2 h)", previo, siguiente)]:
        d, r = dif(a, b)
        print(f"    {nombre}: {d:.3f}  r={r:.4f}")

print("== 4. solape del 25/09")
tag, cont = "2024092500_24", "2024092518_6"
n, pm = registro_no_declarado(tag, "PM25")
with h5py.File(ruta(tag), "r") as f:
    t1 = f["time_counter"][:]
with h5py.File(ruta(cont), "r") as f:
    t2 = f["time_counter"][:]
t_rec = t1[-1] + 3600
for k, t in enumerate(t2):
    if t in t1:
        d, r = dif(campo(tag, "PM25", int(np.where(t1 == t)[0][0])), campo(cont, "PM25", k))
        print(f"declarado vs continuación, hora {int((t % 86400) // 3600):02d}: {d:.4f}  r={r:.6f}")
j = int(np.where(t2 == t_rec)[0][0])
d, r = dif(pm, campo(cont, "PM25", j))
print(f"NO DECLARADO vs continuación, hora {int((t_rec % 86400) // 3600):02d} (registro {n + 1}): {d:.4f}  r={r:.6f}")
for vec in (j - 1, j + 1):
    if 0 <= vec < len(t2):
        d, r = dif(pm, campo(cont, "PM25", vec))
        print(f"    control, contra la hora {int((t2[vec] % 86400) // 3600):02d}: {d:.4f}  r={r:.6f}")
