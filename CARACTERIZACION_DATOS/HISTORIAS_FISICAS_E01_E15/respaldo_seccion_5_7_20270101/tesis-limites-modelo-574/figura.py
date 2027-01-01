"""Adapta el detalle archivado del 29 y 30 de agosto de 2020."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

root = Path.home() / "investigacion_tesis/CARACTERIZACION_DATOS/CHIMERE/DIAGNOSTICOS_E01_E15"
out = Path(__file__).resolve().parent
data = pd.read_csv(
    root / "recorrido_E10_E12/tablas/pm25_horaria_estacion.tsv",
    sep="\t", parse_dates=["local"],
)
start, end = pd.Timestamp("2020-08-29 12:00"), pd.Timestamp("2020-08-30 19:00")
data = data[data.episodio.eq("E12") & data.local.between(start, end)].sort_values("local")

plt.rcParams.update({
    "font.size": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": "#888888",
    "axes.axisbelow": True,
    "grid.color": "#dedede",
    "grid.linewidth": 0.6,
    "legend.frameon": False,
    "pdf.fonttype": 42,
})
figure, axes = plt.subplots(2, sharex=True, figsize=(6.9, 3.7), layout="constrained")
giro = pd.Timestamp("2020-08-29 23:00")

for ax, station, site, expected in (
    (axes[0], 0, "Núcleo urbano", (9.23, 560.13)),
    (axes[1], 11, "Cerrito", (12.29, 605.63)),
):
    series = data[data.station_id.eq(station)]
    peak = series.loc[series.sim.idxmax()]
    assert (peak.obs, peak.sim) == expected
    assert series[["obs","sim"]].min().min() > 0
    ax.axvline(giro, linestyle=":", color="#777777", linewidth=1)
    ax.plot(series.local, series.obs, color="#236fbd", label="LME–FIUNA", linewidth=1.45)
    ax.plot(series.local, series.sim, color="#c34e20", label="CHIMERE", linewidth=1.45)
    ax.set_yscale("log")
    ax.set_ylim(0.9, 1000)
    ax.set_yticks([1, 10, 100, 1000], ["1", "10", "100", "1 000"])
    ax.set_ylabel(site + "\nPM$_{2{,}5}$\n(µg m$^{-3}$)", rotation=0, ha="right", va="center", labelpad=9)
    ax.grid(axis="y")
    assert not ax.texts and not ax.get_title()
axes[-1].set_xlim(start, end)
axes[-1].xaxis.set_major_locator(mdates.HourLocator(byhour=[0, 6, 12, 18]))
axes[-1].xaxis.set_major_formatter(mdates.DateFormatter("%d/%m\n%H h"))
axes[-1].set_xlabel("Hora local (UTC−4)")
figure.align_ylabels(axes)
figure.legend(*axes[0].get_legend_handles_labels(), loc="outside upper center", ncol=2)

figure.canvas.draw()
box = figure.get_tightbbox(figure.canvas.get_renderer())
width, height = figure.get_size_inches()
assert 0 <= box.x0 <= box.x1 <= width and 0 <= box.y0 <= box.y1 <= height
for extension in ("pdf", "png"):
    figure.savefig(out / f"fig_05_E12_maximo.{extension}", dpi=160)
