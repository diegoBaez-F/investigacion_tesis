#!/usr/bin/env python3
"""
Genera 2 figuras diagnósticas de evaluación WRF-CHIMERE (PDF + PNG 300 dpi):
- fig01_wrf_meteo_E01_E15_y_202409: desempeño WRF por episodio (E01-E10 vs E11-E15) y 2024-09.
- fig02_chimere_pm25_E01_E10_y_202409: CHIMERE vs FIUNA (E01-E10, desarrollo) y sep. 2024 (MADES).
"""

import pathlib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.gridspec import GridSpec

OUT_ROOT = pathlib.Path(
    "/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/CHIMERE/EVALUACION_WRF_CHIMERE"
)
TAB_DIR = OUT_ROOT / "tablas"
FIG_DIR = OUT_ROOT / "figuras"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.size": 9.2,
    "axes.titlesize": 10.2,
    "axes.labelsize": 9.2,
    "legend.fontsize": 8.0,
    "xtick.labelsize": 8.2,
    "ytick.labelsize": 8.2,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 300,
})


def make_fig01():
    t1 = pd.read_csv(TAB_DIR / "01_wrf_meteo_E01_E15.tsv", sep="\t")
    t2 = pd.read_csv(TAB_DIR / "02_wrf_meteo_202409_correcciones.tsv", sep="\t")
    eps = t1[~t1["grupo"].str.startswith("TOTAL")].copy()
    x = np.arange(len(eps))
    labels = eps["grupo"].tolist()

    fig = plt.figure(figsize=(12.6, 6.4), constrained_layout=True)
    gs = GridSpec(2, 2, figure=fig, width_ratios=[1.5, 1.0])

    # Panel A: Correlaciones T2, MSLP, WSPD y PBLH por episodio
    ax_a = fig.add_subplot(gs[0, 0])
    ax_a.plot(x, eps["T2_r"], "o-", color="#d95f02", lw=1.4, label="T2 vs. Meteostat")
    ax_a.plot(x, eps["MSLP_r"], "s-", color="#386cb0", lw=1.4, label="MSLP vs. Meteostat")
    ax_a.plot(x, eps["WSPD_r"], "^-", color="#1b9e77", lw=1.4, label="Viento 10 m vs. Meteostat")
    ax_a.plot(x, eps["PBLH_vs_ERA5_r"], "d--", color="#7570b3", lw=1.3, label="PBLH vs. ERA5 (diag.)")
    ax_a.axvline(9.5, color="#555555", ls=":", lw=1.2)
    ax_a.text(4.5, 0.28, "E01–E10 (desarrollo)", ha="center", fontsize=8.0, color="#444444")
    ax_a.text(12.0, 0.28, "E11–E15 (prueba)", ha="center", fontsize=8.0, color="#444444")
    ax_a.set_xticks(x)
    ax_a.set_xticklabels(labels)
    ax_a.set_ylim(0.0, 1.05)
    ax_a.set_ylabel("Correlación de Pearson (r)")
    ax_a.set_title("(a) Correlación horaria WRF en Asunción por episodio (2019–2020)", loc="left", fontweight="bold")
    ax_a.grid(True, ls=":", alpha=0.4)
    ax_a.legend(loc="lower left", ncol=2, frameon=True)

    # Panel B: Sesgo T2 y PBLH por episodio
    ax_b = fig.add_subplot(gs[1, 0])
    b1 = ax_b.bar(x - 0.18, eps["T2_bias_C"], width=0.36, color="#d95f02", alpha=0.8, label="Sesgo T2 (°C)")
    ax_b.axhline(0, color="#333333", lw=0.8)
    ax_b.axvline(9.5, color="#555555", ls=":", lw=1.2)
    ax_b.set_xticks(x)
    ax_b.set_xticklabels(labels)
    ax_b.set_ylabel("Sesgo T2 (°C)", color="#d95f02")
    ax_b.tick_params(axis="y", colors="#d95f02")
    ax_b.set_title("(b) Sesgo horario de T2 y de PBLH (WRF − referencia) por episodio", loc="left", fontweight="bold")
    ax_b.grid(True, axis="y", ls=":", alpha=0.4)

    ax_b2 = ax_b.twinx()
    ax_b2.spines["top"].set_visible(False)
    b2 = ax_b2.bar(x + 0.18, eps["PBLH_vs_ERA5_bias_m"], width=0.36, color="#7570b3", alpha=0.75, label="Sesgo PBLH vs. ERA5 (m)")
    ax_b2.set_ylabel("Sesgo PBLH (m)", color="#7570b3")
    ax_b2.tick_params(axis="y", colors="#7570b3")
    ax_b.legend([b1, b2], [b1.get_label(), b2.get_label()], loc="upper left", frameon=True)

    # Panel C: Corrección PSFC vs MSLP y viento en sep. 2024
    ax_c = fig.add_subplot(gs[:, 1])
    asu24 = t2[t2["sitio"] == "Asuncion_WMO86218"].set_index("variable")
    cats = ["Presión PSFC\n(ARGENCON orig.)", "Presión MSLP\n(corregida)", "T2 (°C)", "Viento 10 m\n(m/s)"]
    keys = ["Presion_PSFC_ARGENCON_orig", "Presion_MSLP_corregida", "T2_C", "WSPD_ms"]
    biases = [float(asu24.loc[k, "bias"]) for k in keys]
    rmses = [float(asu24.loc[k, "rmse"]) for k in keys]
    xc = np.arange(len(cats))
    ax_c.barh(xc - 0.18, biases, height=0.34, color="#386cb0", label="Sesgo (WRF − obs.)")
    ax_c.barh(xc + 0.18, rmses, height=0.34, color="#e7298a", alpha=0.8, label="RMSE")
    ax_c.axvline(0, color="#333333", lw=0.8)
    for i, (bi, rm) in enumerate(zip(biases, rmses)):
        ax_c.text(bi - 0.3 if bi < 0 else bi + 0.3, i - 0.18, f"{bi:+.2f}".replace(".", ","), va="center", ha="right" if bi < 0 else "left", fontsize=7.8)
        ax_c.text(rm + 0.3, i + 0.18, f"{rm:.2f}".replace(".", ","), va="center", ha="left", fontsize=7.8)
    ax_c.set_yticks(xc)
    ax_c.set_yticklabels(cats)
    ax_c.set_xlim(min(biases) - 4.0, max(rmses) + 4.0)
    ax_c.set_xlabel("Magnitud (hPa, °C o m s⁻¹ según variable)")
    ax_c.set_title("(c) Sep. 2024 (Asunción): PSFC vs. MSLP", loc="left", fontweight="bold")
    ax_c.grid(True, axis="x", ls=":", alpha=0.4)
    ax_c.legend(loc="lower right", frameon=True)

    for ext in ("pdf", "png"):
        fig.savefig(FIG_DIR / f"fig01_wrf_meteo_E01_E15_y_202409.{ext}", dpi=300)
    plt.close(fig)
    print("Generada fig01")


def make_fig02():
    t3 = pd.read_csv(TAB_DIR / "03_chimere_fiuna_E01_E10_resumen.tsv", sep="\t")
    t4 = pd.read_csv(TAB_DIR / "04_chimere_fiuna_estaciones_intracelda_E01_E10.tsv", sep="\t")
    s_ac = pd.read_parquet("/tmp/cache_chimere_202409_Region_Asuncion_Central_1_4.parquet")
    s_ce = pd.read_parquet("/tmp/cache_chimere_202409_Region_CDE_Hernandarias_5_7.parquet")

    fig = plt.figure(figsize=(12.8, 6.8), constrained_layout=True)
    gs = GridSpec(2, 2, figure=fig, height_ratios=[1.0, 1.05])

    # Panel A: E01-E10 nucleo_urbano_9 (media y P90 obs vs mod)
    ax_a = fig.add_subplot(gs[0, 0])
    sub = t3[(t3["modo"] == "sin_24h_iniciales") & (t3["grupo"] == "nucleo_urbano_9") & (t3["episodio"] != "TOTAL_E01_E10_dedup")]
    x = np.arange(len(sub))
    ax_a.bar(x - 0.18, sub["obs_mean"], width=0.34, color="#333333", alpha=0.8, label="Obs. FIUNA media")
    ax_a.bar(x + 0.18, sub["mod_mean"], width=0.34, color="#1b9e77", alpha=0.85, label="CHIMERE media")
    ax_a.plot(x - 0.18, sub["obs_p90"], "ko", ms=4, label="Obs. P90")
    ax_a.plot(x + 0.18, sub["mod_p90"], "^", color="#d95f02", ms=5, label="CHIMERE P90")
    ax_a.set_xticks(x)
    ax_a.set_xticklabels(sub["episodio"].tolist())
    ax_a.set_ylabel(r"$\mathrm{PM}_{2,5}$ ($\mu\mathrm{g\,m^{-3}}$)")
    ax_a.set_title("(a) E01–E10 (desarrollo, núcleo urbano 9): media y P90", loc="left", fontweight="bold")
    ax_a.grid(True, axis="y", ls=":", alpha=0.4)
    ax_a.legend(loc="upper right", ncol=2, frameon=True, fontsize=7.6)

    # Panel B: Variabilidad entre estaciones FIUNA y celda compartida (77,119)
    ax_b = fig.add_subplot(gs[0, 1])
    x4 = np.arange(len(t4))
    is_shared = t4["celda_iy_ix"] == "(77,119)"
    cols_bar = ["#e7298a" if sh else "#386cb0" for sh in is_shared]
    ax_b.bar(x4 - 0.18, t4["obs_mean"], width=0.34, color=cols_bar, alpha=0.85, label="Obs. FIUNA (rosa: celda compartida)")
    ax_b.bar(x4 + 0.18, t4["mod_mean"], width=0.34, color="#1b9e77", alpha=0.8, label="CHIMERE (celda asignada)")
    ax_b.set_xticks(x4)
    ax_b.set_xticklabels([f"E{int(s)}" for s in t4["station_id"]])
    ax_b.set_ylabel(r"Media $\mathrm{PM}_{2,5}$ ($\mu\mathrm{g\,m^{-3}}$)")
    ax_b.set_ylim(0, 20.5)
    ax_b.set_title("(b) Estaciones FIUNA (E01–E10): 5 estaciones en la misma celda 9 km", loc="left", fontweight="bold")
    ax_b.grid(True, axis="y", ls=":", alpha=0.4)
    ax_b.legend(loc="upper left", frameon=True, fontsize=7.6)

    # Panel C: Serie horaria sep. 2024 (Asunción/Central y CDE/Hernandarias)
    ax_c = fig.add_subplot(gs[1, 0])
    ax_c.plot(pd.to_datetime(s_ac["dt"]), s_ac["obs"], color="#222222", lw=1.2, label="Obs. MADES (est. 1–4)")
    ax_c.plot(pd.to_datetime(s_ac["dt"]), s_ac["mod"], color="#d95f02", lw=1.2, label="CHIMERE (est. 1–4)")
    ax_c.set_ylabel(r"$\mathrm{PM}_{2,5}$ ($\mu\mathrm{g\,m^{-3}}$)")
    ax_c.set_title("(c) Sep. 2024 · Asunción/Central (r=0,408; ρ=0,647; sesgo=−17,9)", loc="left", fontweight="bold")
    ax_c.xaxis.set_major_locator(mdates.DayLocator(interval=3))
    ax_c.xaxis.set_major_formatter(mdates.DateFormatter("%d-%b"))
    ax_c.grid(True, ls=":", alpha=0.4)
    ax_c.legend(loc="upper right", frameon=True)

    ax_d = fig.add_subplot(gs[1, 1])
    ax_d.plot(pd.to_datetime(s_ce["dt"]), s_ce["obs"], color="#222222", lw=1.2, label="Obs. MADES (est. 5–7)")
    ax_d.plot(pd.to_datetime(s_ce["dt"]), s_ce["mod"], color="#1b9e77", lw=1.2, label="CHIMERE (est. 5–7)")
    ax_d.set_ylabel(r"$\mathrm{PM}_{2,5}$ ($\mu\mathrm{g\,m^{-3}}$)")
    ax_d.set_title("(d) Sep. 2024 · CDE/Hernandarias (r=0,482; ρ=0,756; sesgo=−17,5)", loc="left", fontweight="bold")
    ax_d.xaxis.set_major_locator(mdates.DayLocator(interval=3))
    ax_d.xaxis.set_major_formatter(mdates.DateFormatter("%d-%b"))
    ax_d.grid(True, ls=":", alpha=0.4)
    ax_d.legend(loc="upper right", frameon=True)

    for ext in ("pdf", "png"):
        fig.savefig(FIG_DIR / f"fig02_chimere_pm25_E01_E10_y_202409.{ext}", dpi=300)
    plt.close(fig)
    print("Generada fig02")


if __name__ == "__main__":
    make_fig01()
    make_fig02()
