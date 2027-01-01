"""Síntesis de los intervalos de crecimiento (sin el primer día de cada episodio)."""
from pathlib import Path
import numpy as np
import pandas as pd

S = Path(__file__).resolve().parents[1] / "salidas"
for rec in ("ciudad", "gran_asuncion"):
    d = pd.read_csv(S / f"intervalos_{rec}.csv")
    u = d[(d.arranque == 0) & (d.crece == 1)].copy()
    n = len(u)
    u["neto"] = u.dM - u.emi + u.dep          # entrada - salida + química + error (no depende de los flujos)
    pct = lambda x: f"{100 * x.mean():.0f}%"
    print(f"== {rec}: {n} intervalos en que crece, de {int((d.arranque == 0).sum())}")
    print(f"  origen: llegada neta > emisión {int((u.neto > u.emi).sum())} | emisión >= llegada neta {int((u.neto <= u.emi).sum())} "
          f"(de ellos sin llegada neta: {int((u.neto <= 0).sum())}) | dM > emisión {int((u.dM > u.emi).sum())}")
    print(f"  totales t: dM {u.dM.sum():.0f} = emisión {u.emi.sum():.0f} - depósito {u.dep.sum():.0f} + neto horizontal calculado {(u.ent - u.sal).sum():.0f} + resto {u.resto.sum():.0f}")
    print(f"  emisión: antrópica {u.e_antr.sum():.0f} | incendios en el recinto {u.e_inc.sum():.0f} | polvo {u.e_polvo.sum():.1f} | resuspensión fina (cota) {u.resus.sum():.1f}")
    print(f"  frente al anterior: sube entrada {pct(u.d_ent > 0)} | sube emisión {pct(u.d_emi > 0)} | baja salida {pct(u.d_sal < 0)} | baja depósito {pct(u.d_dep < 0)}")
    print(f"  tamaño mediano del cambio (t): entrada {u.d_ent.abs().median():.2f} | salida {u.d_sal.abs().median():.2f} | emisión {u.d_emi.abs().median():.2f} | depósito {u.d_dep.abs().median():.2f}")
    for p in ("entrada", "salida"):
        v = u[u.principal == p]
        if p == "entrada":
            print(f"  principal entrada (n={len(v)}): entra aire más cargado {pct(v.d_c_ent > 0)} | entra más aire {pct(v.d_aire > 0)} | solo más viento (aire sí, carga no) {int(((v.d_aire > 0) & (v.d_c_ent <= 0)).sum())}")
        else:
            print(f"  principal salida (n={len(v)}): circula menos aire {pct(v.d_aire < 0)} | entra aire más cargado {pct(v.d_c_ent > 0)}")
    print(f"  aire entrante más cargado que en el anterior: {pct(u.d_c_ent > 0)} | menos aire: {pct(u.d_aire < 0)}")
    print(f"  la superficie también crece: {pct(u.sup1 > u.sup0)}")
    g = u.groupby("ep").apply(lambda x: f"{int((x.neto > x.emi).sum())}/{len(x)}", include_groups=False)
    print("  llegada neta > emisión por episodio:", dict(g))

for rec in ("ciudad", "gran_asuncion"):
    d = pd.read_csv(S / f"intervalos_{rec}.csv")
    u = d[(d.arranque == 0) & (d.crece == 1)].copy()
    u["neto"] = u.dM - u.emi + u.dep
    a = u.neto > u.emi
    print(f"== {rec}: masa ganada en intervalos con llegada neta > emisión: {u[a].dM.sum():.0f} t de {u.dM.sum():.0f} ({100 * u[a].dM.sum() / u.dM.sum():.0f}%) "
          f"| dM mediano {u[a].dM.median():.2f} t frente a {u[~a].dM.median():.2f} t en el resto")
    q = u.dM >= u.dM.quantile(0.75)
    print(f"  cuarto superior de crecimientos (dM >= {u.dM.quantile(0.75):.1f} t, n={int(q.sum())}): llegada neta > emisión {int(a[q].sum())}; principal {u[q].principal.value_counts().to_dict()}; emisión/dM mediana {(u[q].emi / u[q].dM).median():.2f}")
    h = pd.to_datetime(u.t0).dt.hour
    print("  por hora UTC de inicio (n, llegada neta > emisión):", {int(k): (int((h == k).sum()), int(a[h == k].sum())) for k in (0, 6, 12, 18)})
