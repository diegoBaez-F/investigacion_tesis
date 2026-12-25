#!/usr/bin/env python3
"""
Genera las figuras diagnósticas de evaluación WRF-CHIMERE (PDF + PNG 300 dpi):
- fig02_chimere_pm25_E01_E10_y_202409: CHIMERE vs FIUNA (E01-E10, desarrollo) y sep. 2024 (MADES 01-22 sep).
- fig03_chimere_vertical_y_bordes: diagnóstico vertical (_fem y _out 3D) y bordes químicos IBC (E01-E10 y E13 sin FIUNA).
Nota: fig01_wrf_meteo_E01_E15_y_202409 ya fue generada y verificada; se preserva sin recalcular salvo invocación explícita.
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
    "axes.titlesize": 10.0,
    "axes.labelsize": 9.0,
    "legend.fontsize": 7.8,
    "xtick.labelsize": 8.1,
    "ytick.labelsize": 8.1,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 300,
})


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

    # Panel C: Serie horaria sep. 2024 (01-22 sep, 408 h válidas con brechas)
    ax_c = fig.add_subplot(gs[1, 0])
    ax_c.plot(pd.to_datetime(s_ac["dt"]), s_ac["obs"], color="#222222", lw=1.2, label="Obs. MADES (est. 1–4)")
    ax_c.plot(pd.to_datetime(s_ac["dt"]), s_ac["mod"], color="#d95f02", lw=1.2, label="CHIMERE (est. 1–4)")
    ax_c.set_ylabel(r"$\mathrm{PM}_{2,5}$ ($\mu\mathrm{g\,m^{-3}}$)")
    ax_c.set_title("(c) 01–22 sep. 2024 · Asunción/Central (n=408 h; r=0,408; ρ=0,647)", loc="left", fontweight="bold")
    ax_c.xaxis.set_major_locator(mdates.DayLocator(interval=3))
    ax_c.xaxis.set_major_formatter(mdates.DateFormatter("%d-%b"))
    ax_c.grid(True, ls=":", alpha=0.4)
    ax_c.legend(loc="upper right", frameon=True)

    ax_d = fig.add_subplot(gs[1, 1])
    ax_d.plot(pd.to_datetime(s_ce["dt"]), s_ce["obs"], color="#222222", lw=1.2, label="Obs. MADES (est. 5–7)")
    ax_d.plot(pd.to_datetime(s_ce["dt"]), s_ce["mod"], color="#1b9e77", lw=1.2, label="CHIMERE (est. 5–7)")
    ax_d.set_ylabel(r"$\mathrm{PM}_{2,5}$ ($\mu\mathrm{g\,m^{-3}}$)")
    ax_d.set_title("(d) 01–22 sep. 2024 · CDE/Hernandarias (n=408 h; r=0,482; ρ=0,756)", loc="left", fontweight="bold")
    ax_d.xaxis.set_major_locator(mdates.DayLocator(interval=3))
    ax_d.xaxis.set_major_formatter(mdates.DateFormatter("%d-%b"))
    ax_d.grid(True, ls=":", alpha=0.4)
    ax_d.legend(loc="upper right", frameon=True)

    for ext in ("pdf", "png"):
        fig.savefig(FIG_DIR / f"fig02_chimere_pm25_E01_E10_y_202409.{ext}", dpi=300)
    plt.close(fig)
    print("Generada fig02")


def make_fig03():
    t6 = pd.read_csv(TAB_DIR / "06_chimere_vertical_inyeccion_y_columna.tsv", sep="\t")
    t7 = pd.read_csv(TAB_DIR / "07_chimere_bordes_quimicos_ibc.tsv", sep="\t")
    eps = t6["episodio"].tolist()
    x = np.arange(len(eps))

    fig = plt.figure(figsize=(13.0, 4.4), constrained_layout=True)
    gs = GridSpec(1, 3, figure=fig)

    # Panel A: Perfil de inyección _fem vs GFAS mami
    ax_a = fig.add_subplot(gs[0, 0])
    b1 = ax_a.bar(x, t6["fem_0_450m_pct"], color="#1b9e77", alpha=0.85, label="0–450 m (capas 1–6)")
    b2 = ax_a.bar(x, t6["fem_450_1200m_pct"], bottom=t6["fem_0_450m_pct"], color="#386cb0", alpha=0.85, label="450–1.200 m (capas 7–8)")
    b3 = ax_a.bar(x, t6["fem_1200_2900m_pct"] + t6["fem_gt2900m_pct"],
                  bottom=t6["fem_0_450m_pct"] + t6["fem_450_1200m_pct"], color="#d95f02", alpha=0.85, label=">1.200 m (capas 9–15)")
    ax_a.axvline(9.5, color="#555555", ls=":", lw=1.1)
    ax_a.set_xticks(x)
    ax_a.set_xticklabels(eps, rotation=35, ha="right")
    ax_a.set_ylim(0, 118)
    ax_a.set_ylabel("Fracción de emisión _fem (%)")
    ax_a.set_title("(a) Inyección vertical efectiva (_fem)", loc="left", fontweight="bold")
    ax_a.legend(loc="upper center", ncol=1, frameon=True, fontsize=7.2)
    ax_a.grid(True, axis="y", ls=":", alpha=0.35)

    # Panel B: Estructura vertical de masa columnar PM2.5 en Asunción (_out 3D)
    ax_b = fig.add_subplot(gs[0, 1])
    ax_b.bar(x - 0.18, t6["out_frac_pbl_pct"], width=0.36, color="#7570b3", alpha=0.85, label="Masa en PBLH (%)")
    ax_b.bar(x + 0.18, t6["out_frac_gt1200m_pct"], width=0.36, color="#e7298a", alpha=0.8, label="Masa >1.200 m (%)")
    ax_b.axvline(9.5, color="#555555", ls=":", lw=1.1)
    ax_b.set_xticks(x)
    ax_b.set_xticklabels(eps, rotation=35, ha="right")
    ax_b.set_ylim(0, 102)
    ax_b.set_ylabel("Fracción de masa columnar (%)")
    ax_b.set_title("(b) Masa columnar PM₂,₅ en Asunción (_out)", loc="left", fontweight="bold")
    ax_b.grid(True, axis="y", ls=":", alpha=0.35)
    ax_b2 = ax_b.twinx()
    ax_b2.spines["top"].set_visible(False)
    l_m = ax_b2.plot(x, t6["out_col_mass_mgm2"], "ko--", lw=1.1, ms=3.5, label="M_col (mg m⁻²)")
    ax_b2.set_ylabel(r"$M_{\mathrm{col}}$ ($\mathrm{mg\,m^{-2}}$)", color="#222222")
    h1, lab1 = ax_b.get_legend_handles_labels()
    h2, lab2 = ax_b2.get_legend_handles_labels()
    ax_b.legend(h1 + h2, lab1 + lab2, loc="upper left", frameon=True, fontsize=7.0)

    # Panel C: Condiciones de borde químicas IBC (CO norte vs sur y % emisión externa GFAS)
    ax_c = fig.add_subplot(gs[0, 2])
    ax_c.plot(x, t7["CO_north_ppb"], "o-", color="#d95f02", lw=1.4, label="CO borde norte (ppb)")
    ax_c.plot(x, t7["CO_south_ppb"], "s-", color="#386cb0", lw=1.3, label="CO borde sur (ppb)")
    ax_c.axvline(9.5, color="#555555", ls=":", lw=1.1)
    ax_c.set_xticks(x)
    ax_c.set_xticklabels(eps, rotation=35, ha="right")
    ax_c.set_ylim(50, 470)
    ax_c.set_ylabel("CO en bordes IBC (ppb)")
    ax_c.set_title("(c) Bordes IBC (LMDz4-INCA3) y emisión externa", loc="left", fontweight="bold")
    ax_c.grid(True, ls=":", alpha=0.35)
    ax_c2 = ax_c.twinx()
    ax_c2.spines["top"].set_visible(False)
    b_ext = ax_c2.bar(x, t7["gfas_emision_externa_pct"], width=0.42, color="#999999", alpha=0.32, label="Emisión GFAS externa (%)")
    ax_c2.set_ylim(0, 80)
    ax_c2.set_ylabel("Emisión GFAS externa (%)", color="#555555")
    h1, lab1 = ax_c.get_legend_handles_labels()
    h2, lab2 = ax_c2.get_legend_handles_labels()
    ax_c.legend(h1 + h2, lab1 + lab2, loc="upper right", frameon=True, fontsize=7.0)

    for ext in ("pdf", "png"):
        fig.savefig(FIG_DIR / f"fig03_chimere_vertical_y_bordes.{ext}", dpi=300)
    plt.close(fig)
    print("Generada fig03")


if __name__ == "__main__":
    make_fig02()
    make_fig03()
