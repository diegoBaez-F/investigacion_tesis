#!/usr/bin/env python3
"""Figura para revisión a partir de los resultados archivados del contraste de 2021."""
import argparse
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, Rectangle
import numpy as np
import pandas as pd

OUTPUT = Path(__file__).resolve().parent
SOURCE = OUTPUT.parents[1] / "CARACTERIZACION_DATOS/CONTRASTE_FIUNA_MADES/CODEX/EXPLORACION_2021/tablas"

VARIABLES = {"PM25": "PM₂,₅", "D10": "PM₁₀ − PM₂,₅"}
ANCHORS = {3: pd.Timestamp("2021-09-13"), 6: pd.Timestamp("2021-03-27")}
FIUNA, MADES = "#19597b", "#a54c23"
PALE = "#eff0f1"


def selected(name):
    data = pd.read_csv(SOURCE / name, sep="\t", parse_dates=["fecha"])
    return data.loc[data.cobertura.eq(.75) & data.variante.eq("no_negativos")].copy()


def episode_counts(dates, pairs):
    counts = {}
    for fraction in ("PM25", "PM10"):
        flags = dates.loc[dates.variable.eq(fraction) & dates.elevado_mades]
        common = pairs.loc[pairs.variable.eq(fraction)]
        assert flags.groupby("estacion").size().eq(30).all()
        assert flags.groupby("fecha").estacion.nunique().eq(11).all()
        assert common.groupby("fecha").estacion.nunique().eq(11).all()
        august = pd.date_range("2021-08-01", "2021-08-31")
        assert august.isin(common.fecha).all()
        assert common.groupby("estacion").size().eq({"PM25": 297, "PM10": 299}[fraction]).all()
        matches = flags.groupby("fecha").elevado_fiuna.sum()
        assert list(matches[matches.eq(11)].index.strftime("%Y-%m-%d")) == ["2021-08-20", "2021-08-21"]
        counts[fraction] = matches
    return counts


def episode_panel(fig, counts, thesis):
    ax = fig.add_axes([.16, .723, .82, .132])
    august = pd.date_range("2021-08-01", "2021-08-31", freq="D")
    for row, fraction in enumerate(("PM25", "PM10")):
        for col, day in enumerate(august, 1):
            elevated = day in counts[fraction].index
            value = counts[fraction].get(day, 0)
            both = value == 11
            shade = "#214e6b" if both else "#c7dbe7" if elevated else PALE
            ax.add_patch(Rectangle((col-.5, row-.5), 1, 1, facecolor=shade, edgecolor="white", lw=.7))
            if elevated:
                ax.text(col, row, str(value), ha="center", va="center", fontsize=7.7,
                        color="white" if both else "#153246", weight="bold" if both else "normal")
    ax.set(xlim=(.5,31.5), ylim=(1.5,-.5))
    ax.set_xticks([1,5,10,15,20,21,25,31])
    ax.set_yticks([0,1], ["PM₂,₅", "PM₁₀"])
    ax.tick_params(axis="both", length=0, pad=3)
    ax.set_xlabel("Día de agosto de 2021" if thesis else "Día de agosto de 2021 (fecha registrada)", labelpad=3)
    if thesis:
        for tick in ax.get_xticklabels():
            if tick.get_text() in ("20", "21"):
                tick.set_fontsize(7.5)
    for spine in ax.spines.values():
        spine.set_visible(False)
    title = ("(a) Coincidencia de extremos diarios" if thesis else
             "(a) Estaciones FIUNA con un día elevado cuando MADES supera su P90")
    ax.set_title(title, loc="left", pad=25, fontsize=9.4, weight="bold")
    ax.legend(handles=[Patch(facecolor=PALE, label="MADES sin excedencia"),
                       Patch(facecolor="#c7dbe7", label="MADES por encima del P90"),
                       Patch(facecolor="#214e6b", label="Coinciden 11 estaciones")],
              ncol=3, loc="lower left", bbox_to_anchor=(-.014,1.015), frameon=False,
              handlelength=1.2, columnspacing=1.25, borderaxespad=0)


def transition_panels(fig, pairs, thesis):
    grid = np.arange(-14, 15)
    support = {}
    for station, anchor in ANCHORS.items():
        for variable in VARIABLES:
            frame = pairs.loc[pairs.estacion.eq(station) & pairs.variable.eq(variable)].copy()
            frame["dia_relativo"] = (frame.fecha-anchor).dt.days
            data = frame.set_index("dia_relativo")[["fiuna", "mades"]].reindex(grid)
            data.loc[0] = np.nan
            assert data.dropna().shape[0] == 28
            support[station, variable] = data

    lower = min(0, min(frame.min().min() for frame in support.values()))
    upper = max(frame.max().max() for frame in support.values())
    ticks = [v for v in (0,1,2,5,10,20,50,100) if v <= upper * 1.1]
    for col, (station, day) in enumerate(ANCHORS.items()):
        for row, (variable, label) in enumerate(VARIABLES.items()):
            ax = fig.add_axes([.16 + .444*col, .332 - .226*row, .376, .175])
            data = support[station, variable]
            ax.axvline(0, color="#515860", lw=.85, ls=":", zorder=0)
            ax.plot(grid, data.fiuna, color=FIUNA, marker="o", lw=1.1, ms=2.7)
            ax.plot(grid, data.mades, color=MADES, marker="s", lw=1.05, ms=2.55)
            ax.set_yscale("symlog", linthresh=2)
            ax.set(xlim=(-14.7,14.7), ylim=(lower-.1,upper*1.12), yticks=ticks,
                   yticklabels=[str(t) for t in ticks], xticks=[-14,-7,0,7,14])
            ax.tick_params(axis="x", labelbottom=row == 1)
            ax.tick_params(axis="y", labelleft=col == 0)
            ax.grid(axis="y", lw=.55, color="#d7dadc")
            ax.set_axisbelow(True)
            if col == 0:
                ax.set_ylabel(label)
            if row == 0:
                ax.set_title(f"({'bc'[col]}) Estación {station} · {day:%d/%m/2021}",
                             loc="left", weight="bold", pad=6)
    xlabel = "Días respecto de la transición" if thesis else "Días respecto de la fecha de transición registrada (día 0)"
    ylabel = "Media diaria" if thesis else "Valores archivados"
    fig.text(.53, .037, xlabel, ha="center", fontsize=8.6)
    fig.text(.029, .295, ylabel, rotation=90, ha="center", va="center", fontsize=8.5)
    fig.legend(handles=[Line2D([],[],color=FIUNA,marker="o",ms=4,label="FIUNA"),
                        Line2D([],[],color=MADES,marker="s",ms=4,label="MADES")],
               loc="center left", bbox_to_anchor=(.15,.58), frameon=False, ncol=2)
    if not thesis:
        fig.text(.97, .576, "Escala simétrica logarítmica, lineal cerca de cero", ha="right", fontsize=7.8)


def main(thesis_path=None):
    dates = selected("fechas_elevadas.tsv")
    pairs = selected("pares_diarios_75.tsv")
    counts = episode_counts(dates, pairs)
    plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":8.3, "axes.titlesize":9.4,
                         "axes.spines.top":False, "axes.spines.right":False, "pdf.fonttype":42})
    fig = plt.figure(figsize=(160/25.4, 5.5))
    thesis = thesis_path is not None
    episode_panel(fig, counts, thesis)
    transition_panels(fig, pairs, thesis)
    fig.savefig(thesis_path or OUTPUT / "fig_fiuna_mades_episodios_transiciones_2021.pdf",
                metadata={"CreationDate":None,"ModDate":None})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figura-tesis", type=Path, help="Genera la versión para el manuscrito desde las tablas existentes.")
    main(parser.parse_args().figura_tesis)
