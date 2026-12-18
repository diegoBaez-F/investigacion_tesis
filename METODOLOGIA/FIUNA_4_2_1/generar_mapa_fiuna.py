#!/usr/bin/env python3
"""Mapa vectorial de FIUNA a partir de metadatos y cartografía archivados."""
import argparse
import csv
from datetime import datetime, timezone
import json
from math import cos, radians
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from matplotlib.ticker import FuncFormatter, MultipleLocator

ROOT = Path(__file__).resolve().parent
STAMP = datetime(2026, 12, 18, tzinfo=timezone.utc)
COLORS = {"Tráfico": ("#a73d35", "o"),
          "Fondo urbano": ("#24708b", "s"),
          "Fondo rural": ("#397754", "^")}
METRO = (-57.677, -57.485, -25.363, -25.224)
ALTERNATIVA = (-57.550335, -24.962842)


def load_stations():
    with (ROOT / "estaciones_fiuna.tsv").open(encoding="utf-8") as source:
        rows = list(csv.DictReader(source, delimiter="\t"))
    for row in rows:
        row["id"] = int(row["id"])
        row["latitud"] = float(row["latitud"])
        row["longitud"] = float(row["longitud"])
    assert [row["id"] for row in rows] == list(range(1, 12))
    return rows


def lines(geometry):
    if geometry["type"] == "LineString":
        return [geometry["coordinates"]]
    if geometry["type"] == "MultiLineString":
        return geometry["coordinates"]
    raise ValueError(geometry["type"])


def draw_base(ax, geometry, bounds, interval, scale_km, detail=False):
    west, east, south, north = bounds
    ax.set(xlim=(west, east), ylim=(south, north), facecolor="#fafafa")
    # Equirectangular local: compensar la contracción zonal a la latitud central.
    ax.set_aspect(1 / cos(radians((south + north) / 2)))
    for feature in geometry["features"]:
        kind = feature["properties"]["tipo"]
        if (detail and kind != "límite detalle") or (not detail and kind == "límite detalle"):
            continue
        river = kind == "río"
        for line in lines(feature["geometry"]):
            ax.plot(*zip(*line), color="#8bb5cb" if river else "#888888",
                    linewidth=1.25 if river else 0.7,
                    linestyle="-" if river else "--", zorder=1 if river else 2)
    ax.xaxis.set_major_locator(MultipleLocator(interval))
    ax.yaxis.set_major_locator(MultipleLocator(interval))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{abs(x):.2f}° O"))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f"{abs(y):.2f}° S"))
    ax.tick_params(labelsize=7, length=2.5)
    ax.grid(color="#d5d9da", linewidth=0.45, zorder=0)
    for spine in ax.spines.values():
        spine.set_color("#777777")
        spine.set_linewidth(0.65)
    bar_lat = south + (0.075 if detail else 0.65) * (north - south)
    bar_lon = east - 0.06 * (east - west)
    # Longitud aproximada sobre el paralelo local, en grados.
    span = scale_km / (111.32 * cos(radians(bar_lat)))
    ax.plot([bar_lon - span, bar_lon], [bar_lat, bar_lat],
            color="#26343b", lw=2.0, solid_capstyle="butt", zorder=5)
    ax.text(bar_lon - span / 2, bar_lat + 0.012 * (north - south),
            f"{scale_km} km", ha="center", va="bottom", fontsize=7,
            bbox={"facecolor": "#fafafa", "edgecolor": "none", "pad": 0.6})


def plot_station(ax, row, size):
    color, marker = COLORS[row["clase"]]
    ax.scatter(row["longitud"], row["latitud"], s=size, c=color,
               marker=marker, edgecolors="white", linewidths=0.65, zorder=4)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "mapa_fiuna.pdf")
    args = parser.parse_args()
    stations = load_stations()
    geometry = json.loads((ROOT / "cartografia_fiuna.geojson").read_text())
    plt.rcParams.update({"font.family": "serif", "font.serif": ["DejaVu Serif"],
                         "font.size": 8, "pdf.fonttype": 42, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(7.0, 4.35))
    region = fig.add_axes([0.08, 0.24, 0.39, 0.68])
    metro = fig.add_axes([0.55, 0.27, 0.42, 0.62])
    draw_base(region, geometry, (-57.82, -57.42, -25.39, -24.90), 0.1, 10)
    draw_base(metro, geometry, METRO, 0.05, 5, detail=True)
    region.set_title("a) Asunción y Bajo Chaco", fontsize=9, pad=8)
    metro.set_title("b) Área metropolitana", fontsize=9, pad=8)
    west, east, south, north = METRO
    region.add_patch(Rectangle((west, south), east-west, north-south,
                               fill=False, ec="#596b73", lw=1, ls=":", zorder=3))
    for row in stations:
        plot_station(region, row, 19 if row["id"] != 11 else 46)
        if row["id"] != 11:
            plot_station(metro, row, 37)
    region.scatter(*ALTERNATIVA, s=37, marker="+", color="#303030", linewidth=1.2, zorder=5)
    region.annotate("11 · Cerrito", (-57.544753, -24.954630), xytext=(-24, 13),
                    textcoords="offset points", ha="right", va="bottom",
                    fontsize=8, arrowprops={"arrowstyle": "-", "lw": 0.6, "color": "#397754"})
    region.annotate("2021", ALTERNATIVA, xytext=(15, -10),
                    textcoords="offset points", fontsize=7,
                    arrowprops={"arrowstyle": "-", "lw": 0.6, "color": "#303030"})
    region.text(-57.81, -25.01, "Bajo Chaco", fontsize=8, color="#546168")
    region.text(-57.57, -25.205, "Río Paraguay", fontsize=7, color="#36758f",
                rotation=47, ha="left")
    region.text(-57.79, -25.36, "Argentina", fontsize=7, color="#777777")
    offsets = {1:(9,-5),2:(10,0),3:(0,-12),4:(-8,-8),5:(8,-8),
               6:(6,9),7:(-3,-12),8:(-9,7),9:(12,0),10:(7,7)}
    for row in stations[:-1]:
        dx, dy = offsets[row["id"]]
        metro.annotate(str(row["id"]), (row["longitud"], row["latitud"]),
                       xytext=(dx,dy), textcoords="offset points",
                       ha="center", va="center", fontsize=8, color="#26343b",
                       zorder=6)
    handles = [Line2D([], [], marker=marker, color=color, ls="", markersize=5.3,
                      label=label) for label, (color, marker) in COLORS.items()]
    handles.append(Line2D([], [], marker="+", color="#303030", ls="", markersize=6,
                          label="Cerrito (2021)"))
    handles.append(Line2D([], [], color="#8bb5cb", lw=1.25, label="Ríos"))
    handles.append(Line2D([], [], color="#888888", ls="--", lw=0.7, label="Límite internacional"))
    fig.legend(handles=handles, loc="lower center", ncol=3, bbox_to_anchor=(0.5,0.055),
               frameon=False, fontsize=7.5, columnspacing=1.5, handletextpad=0.4)
    fig.text(0.5, 0.025, "Coordenadas WGS 84 · Natural Earth 1:50 M (a) y 1:10 M (b)",
             ha="center", fontsize=7, color="#535353")
    fig.savefig(args.output, metadata={"Title": "Red FIUNA: distribución de estaciones",
                                       "CreationDate": STAMP, "ModDate": STAMP})
    plt.close(fig)


if __name__ == "__main__":
    main()
