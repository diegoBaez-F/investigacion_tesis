#!/usr/bin/env python3
"""
Genera las 3 figuras candidatas a manuscrito (PDF + PNG 300 dpi) a partir de
las tablas TSV y /tmp/cache_incendios_plot.npz.
"""

import json
import pathlib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.colors import LogNorm
from matplotlib.gridspec import GridSpec
import shapefile

OUT_ROOT = pathlib.Path(
    "/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/GFAS/CARACTERIZACION_INCENDIOS_FIRMS_GFAS"
)
TAB_DIR = OUT_ROOT / "tablas"
FIG_DIR = OUT_ROOT / "figuras"
FIG_DIR.mkdir(parents=True, exist_ok=True)

ARLMAP_SHP = pathlib.Path(
    "/home/dbaez/simulations/engines/hysplit.v5.4.2_x86_64_public/graphics/arlmap.shp"
)
FIUNA_GEOJSON = pathlib.Path(
    "/home/dbaez/investigacion_tesis/METODOLOGIA/FIUNA_4_2_1/cartografia_fiuna.geojson"
)

plt.rcParams.update(
    {
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "legend.fontsize": 8.2,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.dpi": 300,
    }
)


def plot_borders(ax, lon_min, lon_max, lat_min, lat_max):
    """Dibuja fronteras de referencia desde arlmap.shp y cartografia_fiuna.geojson."""
    if ARLMAP_SHP.exists():
        sf = shapefile.Reader(str(ARLMAP_SHP))
        for shape in sf.shapes():
            pts = np.asarray(shape.points)
            if pts.size == 0:
                continue
            parts = list(shape.parts) + [len(pts)]
            for k in range(len(parts) - 1):
                seg = pts[parts[k] : parts[k + 1]]
                if (
                    seg[:, 0].max() < lon_min - 1
                    or seg[:, 0].min() > lon_max + 1
                    or seg[:, 1].max() < lat_min - 1
                    or seg[:, 1].min() > lat_max + 1
                ):
                    continue
                ax.plot(seg[:, 0], seg[:, 1], color="#333333", lw=0.55, alpha=0.8, zorder=4)
    if FIUNA_GEOJSON.exists():
        gj = json.loads(FIUNA_GEOJSON.read_text(encoding="utf-8"))
        for feat in gj.get("features", []):
            props = feat.get("properties", {})
            geom = feat.get("geometry", {})
            if geom.get("type") == "LineString" and "límite" in str(props.get("tipo", "")):
                coords = np.asarray(geom["coordinates"])
                ax.plot(coords[:, 0], coords[:, 1], color="#111111", lw=0.7, alpha=0.85, zorder=5)


def make_fig01(cache, t1, t2):
    fig = plt.figure(figsize=(13.2, 6.4), constrained_layout=True)
    gs = GridSpec(2, 2, figure=fig, width_ratios=[1.25, 1.0], height_ratios=[1.0, 1.0])

    # Panel A: Serie mensual VIIRS 2019-2025
    ax_a = fig.add_subplot(gs[0, 0])
    m1_c = t1[(t1["dominio"] == "cont_comun") & (t1["agregacion"] == "mensual")].copy()
    m1_w = t1[(t1["dominio"] == "wrf_chimere") & (t1["agregacion"] == "mensual")].copy()
    dt_v = pd.to_datetime(m1_c["periodo"] + "-15")

    ax_a.plot(dt_v, m1_c["sv_diaria_media_MW"] / 1e3, color="#d95f02", lw=1.5, label="Continental común")
    ax_a.plot(dt_v, m1_w["sv_diaria_media_MW"] / 1e3, color="#1b9e77", lw=1.2, ls="--", label="Interior WRF–CHIMERE")

    # Marcar meses con días sin filas (cobertura indeterminada)
    huecos = m1_c[m1_c["n_dias_indet"] > 0]
    first_h = True
    for _, hr in huecos.iterrows():
        d_m = pd.Timestamp(hr["periodo"] + "-15")
        ax_a.axvspan(
            d_m - pd.Timedelta(days=15),
            d_m + pd.Timedelta(days=15),
            color="#cccccc",
            alpha=0.45,
            zorder=0,
            label="Mes con días sin filas VIIRS" if first_h else None,
        )
        first_h = False

    ax_a.set_title("(a) VIIRS S-NPP (2019–2025): suma diaria media de FRP ($S_V$)", loc="left", fontweight="bold")
    ax_a.set_ylabel("$S_V$ media diaria ($10^3$ MW)")
    ax_a.xaxis.set_major_locator(mdates.YearLocator())
    ax_a.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax_a.grid(True, ls=":", alpha=0.4)
    ax_a.legend(loc="upper left", frameon=True, framealpha=0.9)

    # Panel B: Serie mensual GFAS 2019-2020
    ax_b = fig.add_subplot(gs[1, 0])
    m2_c = t2[(t2["dominio"] == "cont_comun") & (t2["agregacion"] == "mensual")].copy()
    m2_w = t2[(t2["dominio"] == "wrf_chimere") & (t2["agregacion"] == "mensual")].copy()
    dt_g = pd.to_datetime(m2_c["periodo"] + "-15")

    l1 = ax_b.bar(dt_g, m2_c["pm2p5_kt"], width=22, color="#7570b3", alpha=0.55, label=r"$\mathrm{PM}_{2,5}$ cont. común (kt)")
    l2 = ax_b.bar(dt_g, m2_w["pm2p5_kt"], width=22, color="#1b9e77", alpha=0.75, label=r"$\mathrm{PM}_{2,5}$ WRF–CHIMERE (kt)")
    ax_b.set_ylabel(r"Emisión mensual $\mathrm{PM}_{2,5}$ (kt)")
    ax_b.set_title(r"(b) GFAS v1.2 (2019–2020): emisiones mensuales de $\mathrm{PM}_{2,5}$ y CO", loc="left", fontweight="bold")
    ax_b.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    ax_b.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
    ax_b.grid(True, ls=":", alpha=0.4)

    ax_b2 = ax_b.twinx()
    ax_b2.spines["top"].set_visible(False)
    l3 = ax_b2.plot(dt_g, m2_c["co_kt"] / 1e3, color="#e7298a", lw=1.5, marker="o", ms=3, label="CO cont. común (Mt)")
    ax_b2.set_ylabel("Emisión mensual CO (Mt)", color="#e7298a")
    ax_b2.tick_params(axis="y", colors="#e7298a")

    handles = [l1, l2, l3[0]]
    labels = [h.get_label() for h in handles]
    ax_b.legend(handles, labels, loc="upper left", frameon=True, framealpha=0.9)

    # Panel C: Mapa acumulado PM2.5 2019-2020
    ax_c = fig.add_subplot(gs[:, 1])
    lat = cache["lat_centers"]
    lon = cache["lon_centers"]
    pm_map = cache["pm_cum_t_km2"].copy()
    pm_plot = np.where(pm_map > 0.01, pm_map, np.nan)

    # Fondo marino suave para celdas no continentales
    ocean_bg = np.where(cache["mask_cont"], np.nan, 1.0)
    ax_c.pcolormesh(lon, lat, ocean_bg, cmap=matplotlib.colors.ListedColormap(["#dceaf7"]), shading="nearest", zorder=1)

    vmax = float(np.nanpercentile(pm_plot, 99.5))
    mesh = ax_c.pcolormesh(
        lon,
        lat,
        pm_plot,
        cmap="inferno_r",
        norm=LogNorm(vmin=0.05, vmax=max(vmax, 10.0)),
        shading="nearest",
        zorder=2,
    )
    plot_borders(ax_c, -73.8, -43.2, -36.5, -10.2)

    # Contorno Lambert WRF-CHIMERE
    ax_c.plot(cache["ring_lon"], cache["ring_lat"], color="#000000", lw=1.6, ls="--", zorder=6, label="Contorno WRF–CHIMERE (9 km)")
    ax_c.scatter([-57.60], [-25.30], marker="*", s=70, color="#00e5ff", edgecolor="#000000", lw=0.7, zorder=7, label="Asunción (ref.)")

    ax_c.set_xlim(-73.8, -43.2)
    ax_c.set_ylim(-36.5, -10.2)
    ax_c.set_aspect("equal", adjustable="box")
    ax_c.set_xlabel("Longitud (°)")
    ax_c.set_ylabel("Latitud (°)")
    ax_c.set_title(r"(c) Emisión acumulada GFAS $\mathrm{PM}_{2,5}$ (2019–2020)", loc="left", fontweight="bold")
    ax_c.legend(loc="lower left", frameon=True, framealpha=0.9)

    cbar = fig.colorbar(mesh, ax=ax_c, shrink=0.78, pad=0.02)
    cbar.set_label(r"$\mathrm{PM}_{2,5}$ acumulada ($\mathrm{t\ km^{-2}}$)")

    for ext in ("pdf", "png"):
        fig.savefig(FIG_DIR / f"fig01_firms_gfas_estacionalidad_y_mapa.{ext}", dpi=300)
    plt.close(fig)
    print("Generada fig01")


def make_fig02(cache, t3):
    fig = plt.figure(figsize=(12.2, 6.8), constrained_layout=True)
    gs = GridSpec(2, 2, figure=fig, height_ratios=[0.95, 1.05])

    dates = pd.to_datetime(cache["dates_1920"])
    sv_c = cache["sv_1920_cont"]
    pg_c = cache["pg_1920_cont"]
    sv_w = cache["sv_1920_wrf"]
    pg_w = cache["pg_1920_wrf"]

    # Panel A: Serie diaria S_V vs P_G (cont_comun)
    ax_a = fig.add_subplot(gs[0, :])
    l1 = ax_a.plot(dates, sv_c / 1e3, color="#d95f02", lw=1.0, alpha=0.9, label="VIIRS $S_V$ ($10^3$ MW)")
    ax_a.set_ylabel("VIIRS $S_V$ ($10^3$ MW)", color="#d95f02")
    ax_a.tick_params(axis="y", colors="#d95f02")
    ax_a.set_title("(a) Serie diaria regional (2019–2020, continental común): $S_V$ (VIIRS) frente a $P_G$ (GFAS)", loc="left", fontweight="bold")
    ax_a.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    ax_a.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
    ax_a.grid(True, ls=":", alpha=0.4)

    ax_a2 = ax_a.twinx()
    ax_a2.spines["top"].set_visible(False)
    l2 = ax_a2.plot(dates, pg_c / 1e3, color="#386cb0", lw=1.0, alpha=0.85, label="GFAS $P_G$ ($10^3$ MW)")
    ax_a2.set_ylabel("GFAS $P_G$ ($10^3$ MW)", color="#386cb0")
    ax_a2.tick_params(axis="y", colors="#386cb0")
    ax_a.legend([l1[0], l2[0]], [l1[0].get_label(), l2[0].get_label()], loc="upper left", frameon=True)

    # Panel B: Dispersión diaria S_V vs P_G (escala log-log)
    ax_b = fig.add_subplot(gs[1, 0])
    mc = (sv_c > 0) & (pg_c > 0)
    mw = (sv_w > 0) & (pg_w > 0)
    ax_b.scatter(pg_c[mc], sv_c[mc], s=12, alpha=0.45, color="#386cb0", edgecolor="none", label="Continental común")
    ax_b.scatter(pg_w[mw], sv_w[mw], s=12, alpha=0.45, color="#1b9e77", edgecolor="none", label="WRF–CHIMERE")
    ax_b.set_xscale("log")
    ax_b.set_yscale("log")
    ax_b.set_xlabel("GFAS potencia media diaria $P_G$ (MW)")
    ax_b.set_ylabel("VIIRS suma diaria de FRP $S_V$ (MW)")
    ax_b.set_title("(b) Dispersión diaria $S_V$ vs. $P_G$ (días con señal positiva)", loc="left", fontweight="bold")
    ax_b.grid(True, which="both", ls=":", alpha=0.35)

    rc = t3[(t3["dominio"] == "cont_comun") & (t3["par_variables"] == "S_V_vs_P_G") & (t3["escala"] == "diario_regional_731d")].iloc[0]
    rw = t3[(t3["dominio"] == "wrf_chimere") & (t3["par_variables"] == "S_V_vs_P_G") & (t3["escala"] == "diario_regional_731d")].iloc[0]
    def fmt_es(v):
        return f"{v:.3f}".replace(".", ",")

    txt = (
        f"Cont. común: r={fmt_es(rc['pearson_r_todos'])}, ρ={fmt_es(rc['spearman_rho_todos'])}\n"
        f"WRF–CHIMERE: r={fmt_es(rw['pearson_r_todos'])}, ρ={fmt_es(rw['spearman_rho_todos'])}"
    )
    ax_b.text(0.04, 0.94, txt, transform=ax_b.transAxes, va="top", fontsize=8.2, bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#cccccc", alpha=0.9))
    ax_b.legend(loc="lower right", frameon=True)

    # Panel C: Evolución de r y rho por escala
    ax_c = fig.add_subplot(gs[1, 1])
    esc_order = [
        ("celda_dia_0p1deg", "Celda-día\n(0,1°)"),
        ("diario_anomalia_mes_cal", "Diario\n(anom.)"),
        ("diario_regional_731d", "Diario\n(731 d)"),
        ("bloques_7d_no_solapados", "Bloques\n7 d"),
        ("mensual_24m", "Mensual\n(24 m)"),
    ]
    x = np.arange(len(esc_order))

    for dom, col, mk in [("cont_comun", "#386cb0", "o"), ("wrf_chimere", "#1b9e77", "s")]:
        sub = t3[(t3["dominio"] == dom) & (t3["par_variables"] == "S_V_vs_P_G")].set_index("escala")
        r_vals = [sub.loc[k, "pearson_r_todos"] for k, _ in esc_order]
        rho_vals = [sub.loc[k, "spearman_rho_todos"] for k, _ in esc_order]
        lbl = "Cont. común" if dom == "cont_comun" else "WRF–CHIMERE"
        ax_c.plot(x, r_vals, color=col, marker=mk, lw=1.6, label=f"{lbl} — Pearson r")
        ax_c.plot(x, rho_vals, color=col, marker=mk, lw=1.3, ls="--", alpha=0.8, label=f"{lbl} — Spearman ρ")

    ax_c.set_xticks(x)
    ax_c.set_xticklabels([lbl for _, lbl in esc_order])
    ax_c.set_ylim(0.0, 1.05)
    ax_c.set_ylabel("Correlación ($S_V$ vs. $P_G$)")
    ax_c.set_title("(c) Concordancia $S_V$–$P_G$ según escala espacial y temporal", loc="left", fontweight="bold")
    ax_c.grid(True, ls=":", alpha=0.4)
    ax_c.legend(loc="lower right", frameon=True, fontsize=7.8)

    for ext in ("pdf", "png"):
        fig.savefig(FIG_DIR / f"fig02_contraste_firms_gfas.{ext}", dpi=300)
    plt.close(fig)
    print("Generada fig02")


def make_fig03(t4):
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12.2, 6.4), sharex=True, constrained_layout=True)

    eps = t4["episodio"].tolist()
    ndias = t4["n_dias"].tolist()
    xlabels = [f"{ep}\n({d} d)" for ep, d in zip(eps, ndias)]
    x = np.arange(len(eps))
    pm_tot = t4["pm2p5_cont_kt"].to_numpy()
    pct_w = t4["pct_pm2p5_wrf_chimere"].to_numpy()
    pm_in = pm_tot * (pct_w / 100.0)
    pm_out = pm_tot - pm_in

    # Panel A: PM2.5 total apilada (interior WRF-CHIMERE vs exterior cont_comun)
    ax1.bar(x, pm_in, width=0.68, color="#1b9e77", label="Interior WRF–CHIMERE")
    ax1.bar(x, pm_out, bottom=pm_in, width=0.68, color="#a6cee3", label="Resto de continental común")
    ax1.axvline(14.5, color="#555555", ls=":", lw=1.2)

    for i, (tot, pw) in enumerate(zip(pm_tot, pct_w)):
        lbl = f"{pw:.0f}%"
        if eps[i] in ("E03", "E04"):
            lbl += "*"
        ax1.text(i, tot + max(pm_tot) * 0.015, lbl, ha="center", va="bottom", fontsize=7.6)

    ax1.set_ylim(0, max(pm_tot) * 1.22)
    ax1.set_ylabel(r"Emisión $\mathrm{PM}_{2,5}$ (kt)")
    ax1.set_title(r"(a) Emisión acumulada GFAS $\mathrm{PM}_{2,5}$ por episodio y fracción dentro de WRF–CHIMERE", loc="left", fontweight="bold")
    ax1.grid(True, axis="y", ls=":", alpha=0.4)
    ax1.legend(loc="upper left", frameon=True)
    ax1.text(14.35, max(pm_tot) * 1.11, "Caso sep. 2024 →", ha="right", fontsize=8.3, color="#333333", style="italic")

    # Panel B: Alturas AGL ponderadas por masa (mami y apt)
    mami = t4["mami_pond_masa_m"].to_numpy()
    apt = t4["apt_pond_masa_m"].to_numpy()

    for i in range(len(x)):
        if np.isfinite(mami[i]) and np.isfinite(apt[i]):
            ax2.plot([i, i], [mami[i], apt[i]], color="#666666", lw=1.8, zorder=2)
    ax2.scatter(x, mami, s=42, color="#d95f02", zorder=4, label="mami (máxima inyección, pond. masa)")
    ax2.scatter(x, apt, s=42, marker="^", color="#7570b3", zorder=4, label="apt (tope de pluma, pond. masa)")
    ax2.axvline(14.5, color="#555555", ls=":", lw=1.2)

    ax2.set_ylim(1200, 3550)
    ax2.set_ylabel("Altura sobre la superficie (m AGL)")
    ax2.set_title(r"(b) Alturas de inyección GFAS (AGL) ponderadas por masa emitida de $\mathrm{PM}_{2,5}$", loc="left", fontweight="bold")
    ax2.set_xticks(x)
    ax2.set_xticklabels(xlabels, rotation=0, fontsize=8.0)
    ax2.grid(True, axis="y", ls=":", alpha=0.4)
    ax2.legend(loc="upper right", frameon=True)
    ax2.text(
        0.01,
        -0.23,
        "* E03 y E04 comparten el día nominal 2019-09-12. En 2024-09 se emplean los 30 NetCDF diarios oficiales (equivalentes a GRIB en 01–12 sep.).",
        transform=ax2.transAxes,
        fontsize=7.6,
        color="#444444",
    )

    for ext in ("pdf", "png"):
        fig.savefig(FIG_DIR / f"fig03_episodios_E01_E15_y_202409.{ext}", dpi=300)
    plt.close(fig)
    print("Generada fig03")


def main():
    cache = np.load("/tmp/cache_incendios_plot.npz", allow_pickle=True)
    t1 = pd.read_csv(TAB_DIR / "01_firms_mensual_anual_2019_2025.tsv", sep="\t")
    t2 = pd.read_csv(TAB_DIR / "02_gfas_mensual_anual_2019_2020.tsv", sep="\t")
    t3 = pd.read_csv(TAB_DIR / "03_contraste_firms_gfas_2019_2020.tsv", sep="\t")
    t4 = pd.read_csv(TAB_DIR / "04_episodios_E01_E15_y_202409.tsv", sep="\t")

    make_fig01(cache, t1, t2)
    make_fig02(cache, t3)
    make_fig03(t4)


if __name__ == "__main__":
    main()
