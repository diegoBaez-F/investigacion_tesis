#!/usr/bin/env python3
"""Figura C4. Umbrales interpolados y predicciones aditivas, en casos sintéticos."""
import argparse
from math import exp, log
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.ticker import FuncFormatter

DEFAULT = Path(__file__).resolve().parents[1] / "figuras" / "fig_c4_arbol_potenciacion.pdf"
NAVY, GREEN, OCHRE, GREY = "#203950", "#176d63", "#a6520e", "#65686d"


def generate(path):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                         "font.weight": "regular", "pdf.fonttype": 42,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "legend.fontsize": 7.5, "axes.labelsize": 9,
                         "xtick.labelsize": 8, "ytick.labelsize": 8})
    fig, (left, right) = plt.subplots(1, 2, figsize=(6.62, 3.12))
    fig.subplots_adjust(left=.095, bottom=.22, right=.98, top=.86, wspace=.37)
    direct = 1.
    mapped = log((1+exp(2))/2)
    test = 1.2
    assert direct < test < mapped
    left.set_title("(a) Un corte y su transformación", loc="left", fontsize=9)
    left.axvspan(direct,mapped,alpha=.16,color=OCHRE,linewidth=0)
    left.step([-.12,direct,2.12],[0,1,1],where="post",color=NAVY,lw=1.7,
              label="En escala $x$")
    left.step([-.12,mapped,2.12],[0,1,1],where="post",color=OCHRE,ls="--",lw=1.6,
              label=r"En escala $e^x$")
    left.scatter([0,2],[0,1],s=25,color=NAVY,edgecolor="white",linewidth=.5,
                 zorder=4,label="Datos de ajuste")
    left.axvline(test,color=GREY,ls=":",lw=1.1)
    left.legend(loc="center left", bbox_to_anchor=(-.015,.48), frameon=True,
                framealpha=1, edgecolor="none", borderpad=.25, handlelength=1.55)
    left.annotate(r"$x=1{,}2$", xy=(test,.13), xytext=(1.52,.20), fontsize=7.6, color=GREY,
                  arrowprops={"arrowstyle": "-", "color": GREY, "lw": .7})
    left.set(xlabel="Predictor en escala original",ylabel="Predicción",
             xlim=(-.14,2.14), ylim=(-.12,1.11), xticks=[0,.5,1,1.5,2], yticks=[0,.5,1])

    x=np.arange(4)
    y=np.array([0,1,1,1])
    f0=np.full(4,np.mean(y))
    f1=f0+np.array([-.25,-.25,.25,.25])
    f2=f1+np.array([-.25,.25,-.25,.25])
    assert f2.tolist()==[.25,.75,.75,1.25]
    right.set_title("(b) Suma de dos correcciones",loc="left",fontsize=9)
    right.axhspan(0,1,color="#f0f0f0",linewidth=0)
    right.plot(x,f0,color=GREY,lw=.95,ls=":", label=r"$F_0$")
    right.plot(x,f1,marker="s",color=GREEN,lw=1.15,ls="--",markersize=4,label=r"$F_1$")
    right.plot(x,f2, marker="o",color=OCHRE,lw=1.35,markersize=4,label=r"$F_2$")
    right.scatter(x,y,s=24,color=NAVY,marker="x",label="Respuesta",zorder=5)
    right.legend(loc="lower right",frameon=False,ncol=2,borderpad=.25,
                 columnspacing=.65,handlelength=1.35)
    right.set_xticks(x,["(0, 0)","(0, 1)","(1, 0)","(1, 1)"])
    right.set(xlabel=r"Par de predictores $(x_1,x_2)$",ylabel="Respuesta / predicción",
              xlim=(-.25,3.23),ylim=(-.07,1.34),yticks=[0,.5,1,1.25])
    decimal = FuncFormatter(lambda value, _: f"{value:g}".replace(".", ","))
    left.xaxis.set_major_formatter(decimal)
    left.yaxis.set_major_formatter(decimal)
    right.yaxis.set_major_formatter(decimal)
    path.parent.mkdir(parents=True,exist_ok=True)
    fig.savefig(path,metadata={"Creator":"C4 · Ejemplos analíticos", "CreationDate":None,"ModDate":None})
    plt.close(fig)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=DEFAULT)
    generate(parser.parse_args().output)
