#!/usr/bin/env python3
"""Figuras vectoriales de C3 a partir de ejemplos analíticos propios."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
import numpy as np

DEFAULT_DIR = Path(__file__).resolve().parents[1] / "figuras"
METADATA = {"Creator": "C3 · Ejemplos analíticos", "CreationDate": None, "ModDate": None}
NAVY, OCHRE, GREEN, GREY, RED = "#203950", "#a8550d", "#167666", "#5c6370", "#96385b"


def setup():
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "pdf.fonttype": 42,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "axes.labelsize": 9, "xtick.labelsize": 8, "ytick.labelsize": 8,
                         "legend.fontsize": 7.4, "lines.linewidth": 1.55})


def save(fig, folder, name):
    fig.savefig(folder / name, metadata=METADATA)
    plt.close(fig)


def risk_and_dependence(folder):
    phi = np.linspace(-.975, .99, 430)
    variance = (1 + phi) / 2
    same_path = 1 + variance - phi - phi**2
    fig, axes = plt.subplots(1, 2, figsize=(6.45, 3.50))
    fig.subplots_adjust(left=.09, bottom=.17, right=.985, top=.73, wspace=.38)
    risk, sizes = axes
    risk.set_title("(a) Riesgo de la media ajustada", loc="left")
    risk.plot(phi, 1-variance, color=GREY, linestyle=":", label="Ajuste (esperanza)")
    risk.plot(phi, 1+variance, color=RED, linestyle="--", label="Copia independiente")
    risk.plot(phi, same_path, color=NAVY, label="Siguiente origen")
    risk.plot(phi, np.ones_like(phi), color=GREEN, linestyle="-.", label="Óptimo constante marginal")
    handles, labels = risk.get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(.51,.99), ncol=2, frameon=False)
    risk.set(xlabel=r"Coeficiente AR(1), $\phi$", ylabel="Pérdida cuadrática esperada",
             xlim=(-1,1), ylim=(0,2.16))
    sizes.set_title("(b) Tamaño efectivo de la media", loc="left")
    n = 24
    ell = np.arange(1,n)
    kappa = 1 + 2*np.sum((1-ell/n) * phi[:,None]**ell, axis=1)
    sizes.plot(phi, 1/kappa, color=NAVY, label=r"Exacto, $N=24$")
    sizes.plot(phi, (1-phi)/(1+phi), color=OCHRE, linestyle="--", label="Límite con coeficiente fijo")
    sizes.axhline(1, color=GREY, linestyle=":", linewidth=.9)
    sizes.legend(loc="upper right", frameon=False)
    sizes.set(xlabel=r"Coeficiente AR(1), $\phi$", ylabel=r"$N_{\rm ef}/N$",
              yscale="log", xlim=(-1,1), ylim=(.004,135))
    for ax in axes:
        ax.grid(axis="y", color="#dddddd", linewidth=.52)
        ax.set_axisbelow(True)
    assert np.all(kappa > 0)
    assert np.all(same_path >= 0)
    save(fig, folder, "fig_c3_riesgo_dependencia.pdf")


def box_observation(folder):
    initial, equilibrium, rate = 60.,20.,1.
    grid = np.linspace(0,3,400)
    state = lambda t: equilibrium+(initial-equilibrium)*np.exp(-rate*t)
    fig, ax = plt.subplots(figsize=(6.33,2.80))
    fig.subplots_adjust(left=.115,bottom=.21,right=.97,top=.92)
    ax.plot(grid,state(grid),color=NAVY,label=r"Estado físico $C_m(t)$")
    for left in range(3):
        average = equilibrium+(state(left)-equilibrium)*(-np.expm1(-rate))/rate
        ax.fill_between([left,left+1],equilibrium,average,color="#e9e3d7",alpha=.65)
        ax.hlines(average,left,left+1,color=OCHRE,linestyle="--",
                  label="Media durante el intervalo" if left==0 else None)
        ax.plot(left+1,state(left+1),marker="o",mfc="white",mec=GREEN,ls="none",
                label="Estado al cierre" if left==0 else None)
        ax.axvline(left+1,ymin=0,ymax=.72,color="#c9c9c9",lw=.66,zorder=0)
    ax.axhline(equilibrium,color=GREY,linestyle=":",linewidth=.9)
    ax.legend(loc="upper right",frameon=False)
    ax.set(xlabel="Tiempo (h)",ylabel=r"Concentración ($\mu$g m$^{-3}$)",
           xlim=(0,3.06),ylim=(18,65),xticks=[0,1,2,3])
    save(fig, folder, "fig_c3_caja_observacion.pdf")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir",type=Path,default=DEFAULT_DIR)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True,exist_ok=True)
    setup()
    risk_and_dependence(args.output_dir)
    box_observation(args.output_dir)
