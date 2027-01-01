"""Controles: reloj de las estaciones (temperatura frente a DINAC) y regla de extensión de 30 min en E10."""
import runpy, contextlib, io
from pathlib import Path
import numpy as np, pandas as pd

H = Path("/home/dbaez"); OUT = Path(__file__).resolve().parents[1]
FI = H / "pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_intermedio_propio_v1/D"
din = pd.read_parquet(H / "pm25_ml_experiment/03_data_curated/dinac_meteostat_asu_hourly.parquet")
din = din[din.station_id == "DINAC_ASU"].set_index("datetime_utc").temperature_c.astype(float)
din5 = din.resample("5min").interpolate("time")
filas = []
for s in range(1, 11):
    d = pd.read_parquet(FI / f"Estacion{s}.parquet", columns=["utc", "temp"]).set_index("utc")
    t = pd.to_numeric(d.temp, errors="coerce").astype(float)
    for ventana, a, b in [("antes_10sep_01oct", "2020-09-10", "2020-10-01 23:55"),
                          ("transicion_02_06oct", "2020-10-02", "2020-10-06 23:55"),
                          ("despues_07_25oct", "2020-10-07", "2020-10-25 23:55")]:
        q = t.loc[a:b].dropna()
        r = {L: np.corrcoef(q, din5.reindex(q.index + pd.Timedelta(minutes=L)))[0, 1] for L in range(-150, 155, 5)}
        L = max(r, key=r.get)
        filas.append(dict(estacion=s, ventana=ventana, desfase_min=L, r=r[L], r_sin_desfase=r[0], n=len(q)))
f = pd.DataFrame(filas)
f.to_csv(OUT / "salidas/control_reloj_temperatura.tsv", sep="\t", index=False, float_format="%.3f")
print(f.pivot(index="estacion", columns="ventana", values="desfase_min").to_string())

with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(str(OUT / "scripts/02_cotejar.py"), run_name="x")
for ext in (0, 30):
    o = g["observaciones"](g["UTC"]("2020-03-02"), g["UTC"]("2020-03-19"), ext)
    p = g["modelo"](OUT / "datos/chimere_E10_celdas_control.csv").merge(o, on=["utc_h", "station_id"])
    print("E10 extensión", ext, {k: round(float(v), 4) for k, v in g["metricas"](g["nucleo"](p[p.utc_h >= g["UTC"]("2020-03-03")])).items()})
