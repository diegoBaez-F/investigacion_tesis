"""Adapta E10 detalle y E04 frente desde sus series archivadas."""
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


# Misma ventana, series y orden de paneles que el detalle de E10.
e10 = SOURCE / "E10/salidas"
x = pd.read_csv(e10 / "cronologia_horaria.csv", parse_dates=["local"]).set_index("local")
m = pd.read_csv(e10 / "metar_leido.csv", parse_dates=["local"]).query("station == 'SGAS'")
peak = x.nucleo.idxmax()
start, end = peak - pd.Timedelta(hours=10), peak + pd.Timedelta(hours=14)
zoom = x.loc[start:end]
m = m[m.local.between(start, end)]
fig, ax = figure([1.5, 1, 1, 1, 1, 1.1], 6.25)

ax[0].plot(zoom.index, zoom.nucleo, color=BLUE, linewidth=1.55, label=NUCLEUS)
ax[0].plot(zoom.index, zoom.cerrito, color=ORANGE, linewidth=1.2, label="Cerrito")
ax[0].set(ylabel=PM, ylim=(0, 200), yticks=[0, 50, 100, 150, 200])

ax[1].plot(m.local, m.v, color=BLUE, linewidth=1.1)
q = m[m.v.gt(0) & m.dir.notna() & m.local.dt.minute.eq(0) & m.local.dt.hour.mod(2).eq(0)]
wind_arrows(ax[1], q, 13, scale=45, width=0.0022)
ax[1].set(ylabel=WIND, ylim=(0, 16), yticks=[0, 5, 10, 15])

ax[2].plot(m.local, m.temperatura, color=ORANGE, linewidth=1.1)
ax[2].set(ylabel="Temperatura\n(°C)", yticks=[20, 30, 40], ylim=(17, 41))
ax[3].plot(m.local, m.qnh, color=GRAY, linewidth=1.1)
ax[3].set(ylabel="QNH\n(hPa)", yticks=[1005, 1010, 1015], ylim=(1004, 1018))
ax[4].bar(zoom.index, zoom.celda, width=1/24, align="edge", color=BLUE)
zero_rain = zoom[zoom.celda.eq(0)]
ax[4].plot(zero_rain.index, zero_rain.celda, linestyle="none", marker=".",
           markersize=3, color=BLUE, clip_on=False)
upper = max(0.1, zoom.celda.max() * 1.15)
ax[4].set(ylabel="Lluvia estimada\n(mm h$^{-1}$)", ylim=(0, upper))
if upper == 0.1:
    ax[4].set_yticks([0, 0.05, 0.1])
ax[5].plot(zoom.index, zoom.capa_limite_centro_wrf_m, color=ORANGE,
           linewidth=1.1, linestyle="--", label="WRF")
ax[5].plot(zoom.index, zoom.capa_limite_era5_m, color=BLUE, linewidth=1.1, label="ERA5")
ax[5].set(ylabel="Capa límite\n(m)", ylim=(0, 5000), yticks=[0, 2000, 4000])
legend_pm = ax[0].get_legend_handles_labels()
legend_blh = ax[5].get_legend_handles_labels()
fig.legend(*legend_pm, loc="outside upper center", ncol=2)
fig.legend(*legend_blh, loc="outside lower center", ncol=2)
save(fig, ax, "fig_05_E10_detalle", start, end, [0, 4, 8, 12, 16, 20], 3)


# Misma ventana y variables que la figura del frente de E04.
e04 = SOURCE / "E04/salidas"
v = pd.read_csv(e04 / "pm25_horario_estacion_E04.csv", parse_dates=["local"])
v = v.pivot(index="local", columns="est", values="pm25").sort_index()
stations = v.loc[:, 2:10]
nucleus = stations.median(axis=1).where(stations.count(axis=1).ge(5))
m = pd.read_csv(e04 / "metar_SGAS_leido.csv", parse_dates=["local"])
t = pd.read_csv(HOME / "historia_fisica_E04_20261231/salidas/fiuna_5min_E04.csv",
                parse_dates=["local"]).query("2 <= est <= 10")
t = t.groupby(t.local.dt.floor("10min")).temp.median()
start, end = pd.Timestamp("2019-09-15 12:00"), pd.Timestamp("2019-09-18 12:00")
fig, ax = figure([1.7, 1.05, 1, 1], 5.05)

for station in stations.columns:
    ax[0].plot(stations.index, stations[station], color="#b0b0ab", linewidth=0.7,
               label="Estaciones del núcleo" if station == stations.columns[0] else None)
ax[0].plot(nucleus.index, nucleus, color=BLUE, linewidth=1.55, label=NUCLEUS)
ax[0].plot(v.index, v[11], color=ORANGE, linewidth=1.2, label="Cerrito")
ax[0].set(ylabel=PM, ylim=(0, 180), yticks=[0, 40, 80, 120, 160])
fig.legend(*ax[0].get_legend_handles_labels(), loc="outside upper center", ncol=3)

ax[1].plot(m.local, m.v, color=BLUE, linewidth=1.1)
q = m[m.v.gt(0) & m.dir.notna() & m.local.between(start, end)].iloc[::3]
wind_arrows(ax[1], q, 14, scale=40, width=0.0022)
ax[1].set(ylabel=WIND, ylim=(0, 17), yticks=[0, 5, 10, 15])
ax[2].plot(m.local, m.vis, color=GRAY, linewidth=1.1)
smoke = m[m.fu]
ax[2].plot(smoke.local, smoke.vis, marker="o", markersize=5, linestyle="none",
           color=ORANGE, markeredgecolor="white")
ax[2].set(ylabel="Visibilidad\n(km)", ylim=(0, 11), yticks=[0, 5, 10])
ax[3].plot(t.index, t, color=BLUE, linewidth=1.1)
ax[3].set(ylabel="Temperatura\n(°C)", ylim=(10, 45), yticks=[10, 20, 30, 40])

save(fig, ax, "fig_05_E04_frente", start, end, [0, 12], 4)
