"""Adapta la figura del máximo de E14 y muestra la humedad del núcleo."""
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


from matplotlib.ticker import MaxNLocator

source = SOURCE / "E14/salidas"
series = pd.read_csv(source / "cronologia_horaria.csv", parse_dates=["local"])
series.index = series.local.dt.tz_localize(None)
reports = pd.read_csv(source / "metar_leido.csv", parse_dates=["local"]).query("station == 'SGAS'")
reports["local"] = reports.local.dt.tz_localize(None)

pm_max = series.nucleo.idxmax()
start, end = pm_max - pd.Timedelta(hours=10), pm_max + pd.Timedelta(hours=14)
window = series.loc[start:end]
reports = reports[reports.local.between(start, end)]
levels = pd.read_csv(
    HOME / "historia_fisica_E14_20270101/salidas/fiuna_5min_E14.csv",
    parse_dates=["local"],
)
levels["hour"] = levels.local.dt.tz_localize(None).dt.floor("h")
levels = levels[levels.hour.between(start, end) & levels.est.between(2, 10)]
paired = levels.dropna(subset=["hum", "pm25"])
station_humidity = paired.groupby(["hour", "est"]).hum.agg(["count", "mean"]).query("count >= 6")
humidity = station_humidity.groupby(level="hour")["mean"].agg(["min", "max", "median", "count"])
humidity = humidity.reindex(window.index)
humidity.loc[humidity["count"].lt(5), ["min", "max", "median"]] = np.nan
assert humidity.loc[pm_max, "median"] == 100
assert humidity.loc[series.cerrito.idxmax(), "median"] == 100

fig, ax = figure([1.55, 1, 1, 1.05, 1], 5.4)
ax[0].plot(window.index, window.nucleo, color=BLUE, linewidth=1.45, label=NUCLEUS)
ax[0].plot(window.index, window.cerrito, color=ORANGE, linewidth=1.2, label="Cerrito")
ax[0].set(ylabel=PM, ylim=(0, 130), yticks=[0, 40, 80, 120])
fig.legend(*ax[0].get_legend_handles_labels(), loc="outside upper center", ncol=2)

ax[1].plot(reports.local, reports.v, color=BLUE, linewidth=1.1)
hourly = reports.local.dt.minute.eq(0) & reports.local.dt.hour.mod(2).eq(0)
arrows = reports[hourly & reports.dir.notna() & reports.v.gt(0)]
wind_arrows(ax[1], arrows, 13, scale=45, width=0.0022)
ax[1].set(ylabel=WIND, ylim=(0, 16), yticks=[0, 5, 10, 15])

ax[2].plot(reports.local, reports.temperatura, color=ORANGE, linewidth=1.1)
ax[2].set(ylabel="Temperatura\n(°C)")
ax[2].yaxis.set_major_locator(MaxNLocator(integer=True, nbins=4))

ax[3].fill_between(humidity.index, humidity["min"], humidity["max"], color=BLUE, alpha=0.17)
ax[3].plot(humidity.index, humidity["median"], color=BLUE, linewidth=1.1)
ax[3].set(ylabel="Humedad relativa\ndel núcleo (%)", ylim=(0, 105), yticks=[0, 25, 50, 75, 100])

ax[4].plot(window.index, window.capa_limite_centro_wrf_m, color=ORANGE,
           linewidth=1.1, linestyle="--", label="WRF")
ax[4].plot(window.index, window.capa_limite_era5_m, color=BLUE, linewidth=1.1, label="ERA5")
ax[4].set(ylabel="Capa límite\n(m)", ylim=(0, 3500), yticks=[0, 1000, 2000, 3000])
fig.legend(*ax[4].get_legend_handles_labels(), loc="outside lower center", ncol=2)
save(fig, ax, "fig_05_E14_detalle", start, end, [0, 4, 8, 12, 16, 20], 3)
