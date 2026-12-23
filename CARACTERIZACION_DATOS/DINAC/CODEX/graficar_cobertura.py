"""Figura de disponibilidad derivada exclusivamente de las tablas del inventario."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as md
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

VARIABLES={"temp":"Temperatura", "pres":"Presión", "rhum":"Humedad relativa",
           "wspd":"Velocidad del viento", "wdir":"Dirección del viento", "prcp":"Precipitación"}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("expediente",type=Path)
    a=p.parse_args()
    monthly=pd.read_csv(a.expediente/"DISPONIBILIDAD_MENSUAL.tsv",sep="\t",dtype={"producto":str})
    fig,axes=plt.subplots(3,2,figsize=(10.9,8.1),sharex=True,layout="constrained")
    reg=monthly[monthly.metodo.eq("id_estacion")]
    for ax,(key,title) in zip(axes.flat,VARIABLES.items()):
        counts=reg[key]/reg.esperadas*100
        pct=counts.groupby(reg.mes).quantile([.1,.5,.9]).unstack()
        x=pd.to_datetime(pct.index)
        ax.fill_between(x,pct[.1],pct[.9],alpha=.22,color="#197498",label="Estaciones regionales, P10–P90")
        ax.plot(x,pct[.5],color="#197498",lw=1.5,label="Mediana regional")
        site=reg[reg.producto.eq("86218")]
        ax.plot(pd.to_datetime(site.mes),100*site[key]/site.esperadas,color="#A13F21",
                lw=1.5,label="86218 por ID")
        pt=monthly[monthly.producto.eq("point_2019_2025") & monthly.mes.le("2020-12")]
        if pt[key].notna().any():
            ax.plot(pd.to_datetime(pt.mes),100*pt[key]/pt.esperadas,ls="--",color="#6B448A",
                    lw=1.6,label="Point 2019–2025")
        ax.set_title(title,loc="left",fontsize=11)
        ax.set_ylim(-3,103)
        ax.set_yticks([0,25,50,75,100])
        ax.grid(alpha=.22)
        ax.xaxis.set_major_locator(md.MonthLocator(interval=4))
        ax.xaxis.set_major_formatter(md.DateFormatter("%Y-%m"))
    for ax in axes[:,0]:
        ax.set_ylabel("Horas con valor (%)")
    axes[0,0].legend(loc="lower left",fontsize=7.5)
    fig.suptitle("Disponibilidad mensual de variables · enero 2019–diciembre 2020",fontsize=13)
    fig.savefig(a.expediente/"COBERTURA_MENSUAL.pdf")
    plt.close(fig)


if __name__=="__main__":
    main()
