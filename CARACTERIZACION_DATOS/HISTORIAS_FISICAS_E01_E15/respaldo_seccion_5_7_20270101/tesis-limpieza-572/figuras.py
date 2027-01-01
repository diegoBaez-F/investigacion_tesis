"""Adapta los giros del 9 de septiembre y el 31 de octubre desde sus series archivadas."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import numpy as np
import pandas as pd

HOME = Path.home()
SOURCE = HOME / "investigacion_tesis/CARACTERIZACION_DATOS/HISTORIAS_FISICAS_E01_E15"
OUT = Path(__file__).resolve().parent
BLUE, ORANGE, GRAY = "#236fbd", "#c34e20", "#555550"
NUCLEUS = "Núcleo urbano"
PM = "PM$_{2{,}5}$\n(µg m$^{-3}$)"
WIND = "Viento\n(m s$^{-1}$)"
COMMA = FuncFormatter(lambda value, _: f"{value:g}".replace(".", ",").replace("-", "−"))

plt.rcParams.update({
    "font.size": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": "#888888",
    "axes.grid": True,
    "axes.axisbelow": True,
    "grid.color": "#e6e6e3",
    "grid.linewidth": 0.6,
    "legend.frameon": False,
    "pdf.fonttype": 42,
})


def figure(ratios, height):
    return plt.subplots(
        len(ratios), sharex=True, figsize=(6.9, height),
        height_ratios=ratios, layout="constrained",
    )


def wind_arrows(ax, reports, height, scale, width):
    angle = np.radians(reports.dir)
    ax.quiver(
        reports.local, np.full(len(reports), height),
        -np.sin(angle), -np.cos(angle), scale=scale, width=width, color=GRAY,
    )


def save(fig, axes, name, start, end, tick_hours, zone):
    last = axes[-1]
    last.set_xlim(start, end)
    last.xaxis.set_major_locator(mdates.HourLocator(byhour=tick_hours))
    last.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m\n%H h"))
    last.set_xlabel(f"Hora local (UTC−{zone})")
    for ax in axes:
        ax.yaxis.set_major_formatter(COMMA)
        ax.set_ylabel(ax.get_ylabel(), rotation=0, ha="right", va="center", labelpad=8)
        assert not ax.texts and not ax.get_title() and not ax.get_title(loc="left")
    fig.align_ylabels(axes)
    fig.canvas.draw()
    bounds = fig.get_tightbbox(fig.canvas.get_renderer())
    width, height = fig.get_size_inches()
    assert 0 <= bounds.x0 <= bounds.x1 <= width and 0 <= bounds.y0 <= bounds.y1 <= height
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"{name}.{ext}", dpi=150)
    plt.close(fig)


e03 = SOURCE / "E03/salidas"
diagnostics = SOURCE.parent / "CHIMERE/DIAGNOSTICOS_E01_E15"
stations = pd.read_csv(e03 / "pm25_horario_estacion_E03.csv", parse_dates=["local"])
stations = stations.pivot(index="local", columns="est", values="pm25").sort_index()
urban = stations.loc[:, 2:10]
nucleus = urban.median(axis=1).where(urban.count(axis=1).ge(5))
metar = pd.read_csv(e03 / "metar_SGAS_leido.csv", parse_dates=["local"])
aod = pd.read_csv(e03 / "aod_50km.csv", parse_dates=["local"])
chronology = pd.read_csv(e03 / "cronologia_horaria.csv", parse_dates=["local"])
temperature = pd.read_csv(
    HOME / "historia_fisica_E03_20261231/salidas/fiuna_5min_E03.csv",
    parse_dates=["local"],
).query("2 <= est <= 10")
temperature = temperature.groupby(temperature.local.dt.floor("10min")).temp.median()
wrf = pd.read_csv(
    diagnostics / "estructura_3d_E01_E15/salidas/E03/serie_columna_asuncion.tsv",
    sep="\t", parse_dates=["hora_local"],
)

start, end = pd.Timestamp("2019-09-09 06:00"), pd.Timestamp("2019-09-10 18:00")
metar = metar[metar.local.between(start, end) & metar.v.le(20)]
fig, ax = figure([1.65, 1, 1, 1.05, 1], 5.9)
for station in urban.columns:
    ax[0].plot(urban.index, urban[station], color="#b0b0ab", linewidth=0.65,
               label="Estaciones del núcleo" if station == urban.columns[0] else None)
ax[0].plot(nucleus.index, nucleus, color=BLUE, linewidth=1.45, label=NUCLEUS)
ax[0].plot(stations.index, stations[11], color=ORANGE, linewidth=1.15, label="Cerrito")
ax[0].plot(chronology.local, chronology.PM_s, linestyle="--", color=GRAY, linewidth=1.15,
           label="CHIMERE")
ax[0].set(ylabel=PM, ylim=(0, 65), yticks=[0, 20, 40, 60])
fig.legend(*ax[0].get_legend_handles_labels(), loc="outside upper center", ncol=4)

ax[1].plot(metar.local, metar.v, color=BLUE, linewidth=1.1)
wind = metar[metar.v.gt(0) & metar.dir.notna()]
arrows = wind.iloc[::2]
special = wind[wind.local.eq(pd.Timestamp("2019-09-09 18:08"))]
arrows = pd.concat([arrows, special]).drop_duplicates("local").sort_values("local")
wind_arrows(ax[1], arrows, 13, scale=45, width=0.0022)
ax[1].set(ylabel=WIND, ylim=(0, 16), yticks=[0, 5, 10, 15])

ax[2].plot(metar.local, metar.vis, color=GRAY, linewidth=1.1)
smoke = metar[metar.fu]
ax[2].plot(smoke.local, smoke.vis, marker="o", markersize=5, linestyle="none",
           color=ORANGE, markeredgecolor="white")
ax[2].set(ylabel="Visibilidad\n(km)", ylim=(0, 11), yticks=[0, 5, 10])

ax[3].plot(temperature.index, temperature, color=BLUE, linewidth=1.1, label="Sensores")
ax[3].plot(wrf.hora_local, wrf.t2_C, linestyle="--", color=GRAY, linewidth=1.1, label="WRF a 2 m")
ax[3].set(ylabel="Temperatura\n(°C)", ylim=(14, 43), yticks=[20, 30, 40])
fig.legend(*ax[3].get_legend_handles_labels(), loc="outside lower center", ncol=2)

ax[4].plot(aod.local, aod["aod"], marker="o", markersize=4, linestyle="none", color=BLUE)
ax[4].set(ylabel="AOD a 550 nm\n(adim.)", ylim=(0, 1.6), yticks=[0, 0.5, 1, 1.5])
save(fig, ax, "fig_05_E03_giro", start, end, [0, 4, 8, 12, 16, 20], 4)

e06 = SOURCE / "E06/salidas"
chronology = pd.read_csv(e06 / "cronologia_horaria.csv", parse_dates=["local"]).set_index("local")
metar = pd.read_csv(e06 / "metar_leido.csv", parse_dates=["local"]).query("station == 'SGAS'")
start, end = pd.Timestamp("2019-10-30 21:00"), pd.Timestamp("2019-10-31 21:00")
window = chronology.loc[start:end]
metar = metar[metar.local.between(start, end)]
fig, ax = figure([1.55, 1, 1, 1, 1], 5.4)
ax[0].plot(window.index, window.nucleo, color=BLUE, linewidth=1.45, label=NUCLEUS)
ax[0].plot(window.index, window.cerrito, color=ORANGE, linewidth=1.15, label="Cerrito")
ax[0].set(ylabel=PM, ylim=(0, 40), yticks=[0, 10, 20, 30, 40])
fig.legend(*ax[0].get_legend_handles_labels(), loc="outside upper center", ncol=2)

ax[1].plot(metar.local, metar.v, color=BLUE, linewidth=1.1)
exact = metar.local.dt.minute.eq(0) & metar.local.dt.hour.mod(2).eq(0)
special = metar.local.eq(pd.Timestamp("2019-10-31 01:20"))
arrows = metar[metar.v.gt(0) & metar.dir.notna() & (exact | special)]
wind_arrows(ax[1], arrows, 13, scale=45, width=0.0022)
ax[1].set(ylabel=WIND, ylim=(0, 16), yticks=[0, 5, 10, 15])

ax[2].plot(metar.local, metar.temperatura, color=ORANGE, linewidth=1.1)
ax[2].set(ylabel="Temperatura\n(°C)", ylim=(20, 40), yticks=[20, 30, 40])
ax[3].plot(metar.local, metar.qnh, color=GRAY, linewidth=1.1)
ax[3].set(ylabel="QNH\n(hPa)", ylim=(1000, 1015), yticks=[1000, 1005, 1010, 1015])
ax[4].bar(window.index, window.celda, width=1/24, align="edge", color=BLUE)
ax[4].set(ylabel="Lluvia estimada\n(mm h$^{-1}$)", ylim=(0, 0.25), yticks=[0, 0.1, 0.2])
save(fig, ax, "fig_05_E06_giro", start, end, [0, 4, 8, 12, 16, 20], 3)
