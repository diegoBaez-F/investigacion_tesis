#!/usr/bin/env python3
"""Compara la extracción de prueba con los productos vigentes de septiembre."""
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.dont_write_bytecode = True
T = Path(__file__).resolve().parents[1]
OUT = T / "salidas"
EVAL = Path("/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/CHIMERE/EVALUACION_WRF_CHIMERE")


def modulo(nombre, archivo):
    spec = importlib.util.spec_from_file_location(nombre, EVAL / "scripts" / archivo)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


s05 = modulo("s05", "05_regenerar_pm25_mades_202409.py")
s02 = modulo("s02", "02_evaluar_chimere_E01_E10_y_202409.py")

REGIONES = {"Asunción y Central": [1, 2, 3, 4], "CDE y Hernandarias": [5, 6, 7]}
FIN16 = pd.Timestamp("2024-09-17 00:00Z")
# tramo: (reinicio desde el tramo anterior, término)
ESTADO = {
    "2024090320_4": ("sin confirmar", "normal"),
    "2024090404_20": ("confirmado", "anormal"),
    "2024090502_22": ("confirmado", "normal"),
    "2024090612_12": ("confirmado", "normal"),
    "2024091906_18": ("sin confirmar", "normal"),
    "2024090400_24": ("confirmado", "anormal"),
    "2024090500_24": ("confirmado", "anormal"),
    "2024090600_24": ("confirmado", "anormal"),
    "2024091900_24": ("confirmado", "anormal"),
}


def leer_pares(path):
    d = pd.read_csv(path)
    d.index = pd.to_datetime(d["time_utc"], utc=True)
    return d


def regional(pares, estaciones):
    c = pd.concat([pares[s][["observed", "modelled"]] for s in estaciones])
    return c.groupby(level=0).mean().sort_index()


def metricas(g):
    return s02.eval_metrics(g["modelled"].to_numpy(), g["observed"].to_numpy())


def main():
    m = pd.read_csv(OUT / "modelo_horario_estaciones.csv")
    m["time_utc"] = pd.to_datetime(m["time_utc"], utc=True)
    modelo = {s: g.set_index("time_utc") for s, g in m.groupby("station_code")}

    print("== 1. valores en las horas ya extraídas")
    vigentes, filas = {}, []
    for s in range(1, 8):
        nombre = f"mades_chimere_pm25_station_{s:02d}_202409.csv"
        vigentes[s] = leer_pares(EVAL / "productos/202409/pm25_pares" / nombre)
        for conjunto, ref in (("vigentes", vigentes[s]), ("archivados", leer_pares(s05.LEGACY / nombre))):
            faltan = ref.index.difference(modelo[s].index)
            x = modelo[s]["modelled"].reindex(ref.index)
            d = (x - ref["modelled"]).abs()
            filas.append((conjunto, s, len(ref), len(faltan), int((d == 0).sum()), int((d <= 1e-9).sum()), d.max(),
                          sorted(set(modelo[s]["registro"].reindex(ref.index).dropna()))))
    v = pd.DataFrame(filas, columns=["conjunto", "est", "horas", "ausentes", "idénticas", "dif<=1e-9", "dif_max", "registro"])
    print(v.to_string(index=False))
    v.to_csv(OUT / "verificacion_horas_existentes.csv", index=False)

    obs = {s: s05.declared_hourly(s) for s in range(1, 8)}
    escenarios = {}

    def armar(filtro):
        res = {}
        for s in range(1, 8):
            vigente = pd.Series(modelo[s].index.isin(vigentes[s].index), index=modelo[s].index)
            sel = modelo[s][vigente | filtro(modelo[s])]
            res[s] = obs[s].to_frame().join(sel[["modelled", "tramo", "registro"]], how="inner").dropna()
        return res

    nuevo_tramo = lambda d: d.tramo.isin([k for k in ESTADO if not k.endswith("_24")]) | (d.registro == "no declarado")
    confirmado = lambda d: d.tramo.map(lambda t: ESTADO.get(t, ("confirmado",))[0] == "confirmado")
    normal = lambda d: d.tramo.map(lambda t: ESTADO.get(t, ("", "normal"))[1] == "normal")

    escenarios["vigente"] = vigentes
    escenarios["+continuaciones"] = armar(lambda d: nuevo_tramo(d) & (d.registro == "indexado"))
    escenarios["+continuaciones+uniones"] = armar(nuevo_tramo)
    escenarios["solo reinicio confirmado"] = armar(lambda d: nuevo_tramo(d) & confirmado(d))
    escenarios["solo confirmado y término normal"] = armar(lambda d: nuevo_tramo(d) & confirmado(d) & normal(d))
    escenarios["todo lo extraíble (con 1 sep)"] = armar(lambda d: pd.Series(True, index=d.index))

    # control: sin añadir nada se reproducen los pares vigentes
    control = armar(lambda d: pd.Series(False, index=d.index))
    for s in range(1, 8):
        assert control[s].index.equals(vigentes[s].index), f"horas base distintas, est. {s}"
        assert np.allclose(control[s][["observed", "modelled"]], vigentes[s][["observed", "modelled"]], rtol=0, atol=1e-9)
    print("\ncontrol: sin tramos nuevos se reproducen exactamente los pares vigentes")

    res = []
    for nombre, pares in escenarios.items():
        for region, est in REGIONES.items():
            g = regional(pares, est)
            for ventana, gg in (("1–22", g), ("1–16", g[g.index < FIN16])):
                res.append({"escenario": nombre, "region": region, "dias": ventana, **metricas(gg)})
    r = pd.DataFrame(res)
    r.to_csv(OUT / "metricas_regionales.csv", index=False)
    print("\n== 2. métricas regionales")
    cols = ["escenario", "region", "dias", "n", "obs_mean", "mod_mean", "bias", "mae", "rmse", "r", "rho", "obs_p90", "mod_p90"]
    print(r[cols].sort_values(["dias", "region"], kind="stable").to_string(index=False))

    print("\n== 3. horas nuevas por tramo")
    todo = escenarios["+continuaciones+uniones"]
    filas = []
    for region, est in REGIONES.items():
        antes = regional(vigentes, est).index
        c = pd.concat([todo[s][["tramo"]] for s in est])
        tramo = c.groupby(level=0)["tramo"].agg(lambda x: "|".join(sorted(set(x))))
        assert not tramo.str.contains("|", regex=False).any()
        nuevas = tramo[tramo.index.difference(antes)]
        for t, grupo in nuevas.groupby(nuevas):
            filas.append({"region": region, "tramo": t, "reinicio": ESTADO[t][0], "termino": ESTADO[t][1],
                          "1–22": len(grupo), "1–16": int((grupo.index < FIN16).sum()),
                          "primera": grupo.index.min().strftime("%d %H:00"), "ultima": grupo.index.max().strftime("%d %H:00")})
    h = pd.DataFrame(filas)
    h.to_csv(OUT / "horas_nuevas_por_tramo.csv", index=False)
    print(h.to_string(index=False))

    print("\n== 4. horas vigentes posteriores a cada arranque sin confirmar (herencia)")
    for region, est in REGIONES.items():
        g = regional(vigentes, est).index
        print(region, "total", len(g), "| desde 03 20:00:", int((g >= pd.Timestamp('2024-09-03 20:00Z')).sum()),
              "| desde 19 06:00:", int((g >= pd.Timestamp('2024-09-19 06:00Z')).sum()))

    print("\n== 5. horas con observación y aún sin modelo (días 1–22)")
    for s in range(1, 8):
        falta = obs[s].index.difference(modelo[s].index)
        falta = falta[falta < pd.Timestamp("2024-09-23 00:00Z")]
        print("est", s, len(falta), {str(k): f"{v.min():%H}-{v.max():%H} ({len(v)})" for k, v in
                                      falta.to_series().groupby(falta.day)})

    for s, d in todo.items():
        d.to_csv(OUT / f"pares_prueba_estacion_{s:02d}.csv", index_label="time_utc")


if __name__ == "__main__":
    main()
