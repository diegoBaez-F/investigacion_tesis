#!/usr/bin/env python3
"""Contraste analítico de riesgos con dos observaciones de ajuste."""
from datetime import datetime, timezone
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({"font.family": "serif", "font.serif": ["DejaVu Serif"],
                     "mathtext.fontset": "dejavuserif", "pdf.fonttype": 42,
                     "font.size": 9})
b = np.linspace(0, 1, 401)
fig, axes = plt.subplots(1, 2, figsize=(6.1, 2.4), constrained_layout=True)
for ax, title, base, full in zip(
    axes,
    ["(a) Riesgo óptimo", "(b) Riesgo medio tras el ajuste"],
    [1+b**2, 1.5+b**2], [1, 2],
):
    ax.plot(b, base, color="#225780", lw=1.65, label="Base")
    ax.axhline(full, color="#8a542e", lw=1.55, ls="--", label="Ampliada")
    ax.axvline(0.5, color="0.55", lw=0.8, ls=":")
    ax.plot([0.5], [np.interp(0.5,b,base)], marker="o", markersize=3, color="#225780")
    ax.plot([0.5], [full], marker="s", markersize=3, color="#8a542e")
    ax.set(xlim=(0,1), ylim=(0.85,2.58), xlabel=r"Pendiente poblacional $b$",
           ylabel="Riesgo cuadrático", title=title, xticks=[0,.5,1],
           xticklabels=["0","0,5","1"])
    ax.spines[["right", "top"]].set_visible(False)
    ax.legend(loc="upper left", frameon=False, fontsize=8)
# Both fitted risks equal two at the positive crossing.
crossing = 1 / np.sqrt(2)
ax = axes[1]
ax.plot(crossing, 2, marker="D", markersize=4, markerfacecolor="white",
        markeredgecolor="0.15", zorder=5)
ax.annotate(r"$1/\sqrt{2}$", xy=(crossing, 2), xytext=(0.76, 1.70),
            arrowprops={"arrowstyle": "-", "color": "0.3", "lw": 0.7},
            ha="center", va="center", fontsize=8)
stamp = datetime(2026, 12, 5, tzinfo=timezone.utc)
out = Path(__file__).resolve().parents[1]/"figuras"/"fig_c7_riesgos_informacion.pdf"
fig.savefig(out, metadata={"Title":"Riesgo óptimo y riesgo tras el ajuste",
                           "CreationDate":stamp, "ModDate":stamp})
