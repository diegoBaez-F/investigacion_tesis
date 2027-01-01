"""Humo HYSPLIT por episodio y su cambio frente al flujo neto del balance. Sin observaciones.

Reglas fijadas antes de mirar los valores por episodio:
- expectativa: E03, E06, E10 y E12 superan a E05, E07, E08, E14 y E15 (cada uno a cada uno), en mediana y en P90;
- mediana y P90 sobre todas las horas de la ventana del episodio (se comprueba aparte sin el primer día);
- cambio de humo = humo(t0+6 h) - humo(t0); correlación de Spearman (y Pearson) con el flujo neto del intervalo,
  recinto de 45 x 45 km, sin el primer día.
"""
import datetime as dt
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import pearsonr, spearmanr

sys.dont_write_bytecode = True
N = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(N / "scripts"))
from extraer import EPISODIOS, dias  # noqa: E402

ALTOS, BAJOS = ["E03", "E06", "E10", "E12"], ["E05", "E07", "E08", "E14", "E15"]
h = pd.read_csv("/home/dbaez/paso4_humo_serie_20261227/salidas/humo_horario.csv", parse_dates=["llegada_utc"]).set_index("llegada_utc").humo_ugm3
b = pd.read_csv(N / "salidas/intervalos_gran_asuncion.csv", parse_dates=["t0"])
filas, pares = [], []
for ep in EPISODIOS:
    D = dias(ep)
    a = pd.Timestamp(D[0])
    v = h[a:pd.Timestamp(D[-1]) + pd.Timedelta(hours=23)]
    assert len(v) == 24 * len(D), (ep, len(v))
    s = v[a + pd.Timedelta(hours=24):]
    u = b[(b.ep == ep) & (b.arranque == 0)]
    dh = np.array([h[t + pd.Timedelta(hours=6)] - h[t] for t in u.t0])
    pares.append(pd.DataFrame({"ep": ep, "dh": dh, "neto": u.neto.values}))
    filas.append({"ep": ep, "horas": len(v), "mediana": v.median(), "p90": v.quantile(0.9), "mediana_sin_d1": s.median(),
                  "p90_sin_d1": s.quantile(0.9), "n": len(u), "spearman": spearmanr(dh, u.neto).statistic,
                  "pearson": pearsonr(dh, u.neto).statistic})
r = pd.DataFrame(filas).set_index("ep")
r.to_csv(N / "salidas/humo_episodios.tsv", sep="\t", float_format="%.3f")
print(r.round(2).to_string())
for c in ("mediana", "p90", "mediana_sin_d1", "p90_sin_d1"):
    ok = sum(r.loc[x, c] > r.loc[y, c] for x in ALTOS for y in BAJOS)
    falla = [f"{x}<={y}" for x in ALTOS for y in BAJOS if not r.loc[x, c] > r.loc[y, c]]
    print(f"{c:15s} pares cumplidos {ok}/20 | altos {r.loc[ALTOS, c].min():.2f}-{r.loc[ALTOS, c].max():.2f} | bajos {r.loc[BAJOS, c].min():.2f}-{r.loc[BAJOS, c].max():.2f} | fallan {falla}")
t = pd.concat(pares)
print(f"todos: n={len(t)} spearman {spearmanr(t.dh, t.neto).statistic:.3f} pearson {pearsonr(t.dh, t.neto).statistic:.3f} | "
      f"mismo signo {100 * np.mean(np.sign(t.dh) == np.sign(t.neto)):.0f}%")
