"""Abre PM2.5 LME-FIUNA (solo 1-21/09/2019 UTC) después de verificar el hash del humo, y compara."""
import hashlib
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy.stats import spearmanr  # noqa: E402

N = Path(__file__).resolve().parents[1]
D = Path("/home/dbaez/pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_intermedio_propio_v1/D")
A, Z = pd.Timestamp("2019-09-01", tz="UTC"), pd.Timestamp("2019-09-22", tz="UTC")

# 1. el humo ya está guardado y no cambió
esperado = (N / "salidas" / "humo_horario.sha256").read_text().split()[0]
assert hashlib.sha256((N / "salidas" / "humo_horario.csv").read_bytes()).hexdigest() == esperado

# 2. observaciones: filtro de fechas aplicado en la lectura
partes, resumen = [], []
for k in range(1, 12):
    f = D / f"Estacion{k}.parquet"
    if not f.exists():
        continue
    d = pd.read_parquet(f, columns=["utc", "pm25"], filters=[("utc", ">=", A), ("utc", "<", Z)])
    d["utc"] = pd.to_datetime(d["utc"], utc=True)
    d["pm25"] = pd.to_numeric(d["pm25"], errors="coerce")
    d = d[np.isfinite(d["pm25"])]
    if d.empty:
        resumen.append((k, 0))
        continue
    assert d["utc"].min() >= A and d["utc"].max() < Z
    g = d.groupby(d["utc"].dt.floor("h"))["pm25"].agg(["count", "mean"])
    g = g[g["count"] >= 6]
    resumen.append((k, len(g)))
    partes.append(g["mean"].rename(k))
T = pd.concat(partes, axis=1).sort_index()
med = T.median(axis=1)
obs = pd.DataFrame({"pm25_mediana": med, "n_estaciones": T.notna().sum(axis=1)})
obs.index.name = "inicio_utc"
obs.to_csv(N / "salidas" / "pm25_mediana_horaria.csv", float_format="%.3f")

# 3. humo: la llegada t corresponde a la hora que empieza en t-1
h = pd.read_csv(N / "salidas" / "humo_horario.csv", parse_dates=["llegada_utc"])
h.index = h["llegada_utc"].dt.tz_localize("UTC") - pd.Timedelta(hours=1)
h = h[h.index >= A]["humo_ugm3"]

dia_o = med.groupby(med.index.floor("D")).agg(["count", "mean"])
dia_h = h.groupby(h.index.floor("D")).agg(["count", "mean"])
j = pd.DataFrame({"horas_pm25": dia_o["count"], "pm25": dia_o["mean"], "horas_humo": dia_h["count"], "humo": dia_h["mean"]})
j.index.name = "dia_utc"
j.to_csv(N / "salidas" / "diario.csv", float_format="%.4f")
v = j[(j["horas_pm25"] >= 18) & j["humo"].notna()]
rho = spearmanr(v["humo"], v["pm25"]).statistic
txt = (f"Spearman diario = {rho:.3f} (n = {len(v)} días) | criterio 0.4: {'SE DETIENE' if rho < 0.4 else 'pasa'}\n"
       f"estaciones con dato por hora: mediana {int(obs['n_estaciones'].median())}, min {obs['n_estaciones'].min()}, max {obs['n_estaciones'].max()}\n"
       f"horas-estación válidas: {dict(resumen)}\n")
(N / "salidas" / "spearman.txt").write_text(txt)
print(txt)
print(j.round(2).to_string())

# 4. gráfico (mismas unidades; un panel por serie si las escalas difieren mucho)
x = j.index.tz_localize(None)
dos = max(j["pm25"].max(), j["humo"].max()) > 4 * min(j["pm25"].max(), j["humo"].max())
series = [("PM2.5 observado (mediana de estaciones)", j["pm25"].where(j["horas_pm25"] >= 18), "#257de0"),
          ("Humo estimado (GFAS × HYSPLIT)", j["humo"], "#f47230")]
plt.rcParams.update({"font.size": 9, "text.color": "#191919", "axes.labelcolor": "#666666",
                     "xtick.color": "#666666", "ytick.color": "#666666", "axes.edgecolor": "#bbbbbb"})
fig, ejes = plt.subplots(2 if dos else 1, 1, figsize=(7.2, 4.4 if dos else 3.2), sharex=True, squeeze=False)
ejes = ejes[:, 0]
for i, (nombre, y, color) in enumerate(series):
    e = ejes[i if dos else 0]
    e.plot(x, y, color=color, lw=2, marker="o", ms=5, mec="white", mew=1, label=nombre)
    if dos:
        e.set_title(nombre, loc="left", fontsize=9)
for e in ejes:
    e.set_ylim(bottom=0)
    e.set_ylabel("µg/m³ (media diaria)")
    e.grid(axis="y", color="#e6e6e6", lw=0.8)
    e.spines[["top", "right"]].set_visible(False)
if not dos:
    ejes[0].legend(frameon=False, loc="lower left", bbox_to_anchor=(-0.01, 1.0), ncol=2)
ejes[-1].xaxis.set_major_locator(mdates.DayLocator(bymonthday=[1, 4, 7, 10, 13, 16, 19]))
ejes[-1].xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))
ejes[-1].set_xlabel("Septiembre de 2019 (día UTC)")
fig.suptitle(f"Spearman = {rho:.2f} (n = {len(v)} días)", x=0.01, ha="left", fontsize=10)
fig.tight_layout()
fig.savefig(N / "salidas" / "humo_vs_pm25.png", dpi=170)
