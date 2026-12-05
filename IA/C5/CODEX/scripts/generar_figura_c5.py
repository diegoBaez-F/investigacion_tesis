import argparse
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap

def draw(path):
    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9,"pdf.fonttype":42})
    fig, axes = plt.subplots(1,2,figsize=(6.4,2.9),gridspec_kw={"width_ratios":[1.25,1]})
    fig.subplots_adjust(left=.17,right=.98,bottom=.19,top=.83,wspace=.48)
    ax=axes[0]
    offsets = np.arange(-6,1)
    mask = np.array([[0,0,0,0,1,0,1],[1,0,1,0,1,0,1]])
    assert np.where(mask[1])[0].tolist()==[0,2,4,6]
    ax.pcolormesh(np.arange(8)-.5,np.arange(3)-.5,mask,cmap=ListedColormap(["#ececec","#234e63"]),vmin=0,vmax=1)
    ax.invert_yaxis()
    ax.set(xticks=range(7),xticklabels=offsets,yticks=range(2),yticklabels=["Una capa","Dos capas"],
           xlabel="Índice relativo al presente",title="(a) Soporte convolucional")
    ax.set_xticks(np.arange(-.5,7,1),minor=True)
    ax.set_yticks(np.arange(-.5,2,1),minor=True)
    ax.grid(which="minor",color="white")
    ax.tick_params(which="minor",bottom=False,left=False)

    ax=axes[1]
    ax.pcolormesh(np.arange(5)-.5,np.arange(5)-.5,np.tri(4),cmap=ListedColormap(["#ececec","#234e63"]),vmin=0,vmax=1)
    ax.set_aspect("equal")
    ax.invert_yaxis()
    ax.set(xticks=range(4),xticklabels=["Inicio","$y_1$","$y_2$","$y_3$"],
           yticks=range(4),yticklabels=["$y_1$","$y_2$","$y_3$","$y_4$"],
           xlabel="Entrada de cada clave",ylabel="Objetivo de la consulta",title="(b) Máscara autorregresiva")
    ax.set_xticks(np.arange(-.5,4,1),minor=True)
    ax.set_yticks(np.arange(-.5,4,1),minor=True)
    ax.grid(which="minor",color="white")
    ax.tick_params(which="minor",bottom=False,left=False)
    path.parent.mkdir(parents=True,exist_ok=True)
    fig.savefig(path,metadata={"CreationDate":None,"ModDate":None,"Creator":"C5 · soportes y máscaras"})
    plt.close(fig)

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,default=Path(__file__).resolve().parents[1]/"figuras"/"fig_c5_soporte_mascara.pdf")
    draw(parser.parse_args().output)
