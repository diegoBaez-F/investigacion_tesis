#!/usr/bin/env python3
"""
Genera las 3 figuras diagnósticas de evaluación WRF-CHIMERE (PDF + PNG 300 dpi)
exclusivamente a partir de las tablas y cachés ya generadas en el expediente:
- fig01_wrf_meteo_E01_E15_y_202409: desempeño WRF por episodio (E01-E10 vs E11-E15) y sep. 2024.
- fig02_chimere_pm25_E01_E10_y_202409: CHIMERE vs FIUNA (E01-E10, desarrollo) y sep. 2024 (MADES 01-22 sep, con cortes en brechas).
- fig03_chimere_vertical_y_bordes: diagnóstico vertical (_fem y _out 3D) y bordes químicos IBC (E01-E10 y E13 sin FIUNA).
"""

import pathlib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.gridspec import GridSpec
from matplotlib.ticker import FuncFormatter

OUT_ROOT = pathlib.Path(__file__).resolve().parents[1]
TAB_DIR = OUT_ROOT / "tablas"
FIG_DIR = OUT_ROOT / "figuras"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.size": 9.2,
    "axes.titlesize": 9.8,
    "axes.labelsize": 9.0,
    "legend.fontsize": 7.6,
    "xtick.labelsize": 8.0,
    "ytick.labelsize": 8.0,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 300,
})

MESES_ES = {
    1: "ene", 2: "feb", 3: "mar", 4: "abr", 5: "may", 6: "jun",
    7: "jul", 8: "ago", 9: "sep", 10: "oct", 11: "nov", 12: "dic",
}


def comma_fmt(decimals=1):
    """Formateador numérico en español con coma decimal y signo menos tipográfico."""
    def _fmt(val, _pos):
        if abs(val) < 1e-12:
            val = 0.0
        if decimals == 0:
            s = f"{int(round(val))}"
        else:
            s = f"{val:.{decimals}f}".replace(".", ",")
        return s.replace("-", "−")
    return FuncFormatter(_fmt)


def fecha_es_fmt(x, _pos):
    dt = mdates.num2date(x)
    return f"{dt.day:02d} {MESES_ES[dt.month]}"


def reindex_hourly_with_gaps(df, time_col="dt"):
    """Reindexa sobre malla horaria UTC continua insertando NaN en horas faltantes."""
    d = df.copy()
    d[time_col] = pd.to_datetime(d[time_col], utc=True)
    d = d.sort_values(time_col).drop_duplicates(subset=[time_col]).set_index(time_col)
    full_idx = pd.date_range(d.index.min(), d.index.max(), freq="h", tz="UTC")
    return d.reindex(full_idx).reset_index().rename(columns={"index": time_col})


def make_fig01():
    t1 = pd.read_csv(TAB_DIR / "01_wrf_meteo_E01_E15.tsv", sep="\t")
    t2 = pd.read_csv(TAB_DIR / "02_wrf_meteo_202409_correcciones.tsv", sep="\t")
    eps = t1[~t1["grupo"].str.startswith("TOTAL")].copy()
    x = np.arange(len(eps))
    labels = eps["grupo"].tolist()

    fig = plt.figure(figsize=(12.8, 6.6), constrained_layout=True)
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
    ax_a.yaxis.set_major_formatter(comma_fmt(1))
    ax_a.set_ylabel("Correlación de Pearson (r)")
    ax_a.set_title("(a) Correlación horaria WRF en Asunción por episodio (2019–2020)", loc="left", fontweight="bold")
    ax_a.grid(True, ls=":", alpha=0.4)
    ax_a.legend(loc="lower left", ncol=2, frameon=True)

    # Panel B: Sesgo T2 y PBLH por episodio
    ax_b = fig.add_subplot(gs[1, 0])
    b1 = ax_b.bar(x - 0.18, eps["T2_bias_C"], width=0.36, color="#d95f02", alpha=0.8, label="Sesgo T2 (°C)")
    ax_b.axhline(0, color="#333333", lw=0.8, zorder=3)
    ax_b.axvline(9.5, color="#555555", ls=":", lw=1.2, zorder=1)
    ax_b.set_xticks(x)
    ax_b.set_xticklabels(labels)
    ax_b.set_ylim(-0.5, 3.0)
    ax_b.yaxis.set_major_formatter(comma_fmt(1))
    ax_b.set_ylabel("Sesgo T2 (°C)", color="#d95f02")
    ax_b.tick_params(axis="y", colors="#d95f02")
    ax_b.set_title("(b) Sesgo horario de T2 y de PBLH (WRF − referencia) por episodio", loc="left", fontweight="bold")
    ax_b.grid(True, axis="y", ls=":", alpha=0.4)

    ax_b2 = ax_b.twinx()
    ax_b2.spines["top"].set_visible(False)
    b2 = ax_b2.bar(x + 0.18, eps["PBLH_vs_ERA5_bias_m"], width=0.36, color="#7570b3", alpha=0.75, label="Sesgo PBLH vs. ERA5 (m)", zorder=2)
    ax_b2.axhline(0, color="#333333", lw=0.8, zorder=3)
    ax_b2.set_ylim(-150, 900)
    ax_b2.set_yticks([0, 200, 400, 600, 800])
    ax_b2.yaxis.set_major_formatter(comma_fmt(0))
    ax_b2.set_ylabel("Sesgo PBLH (m)", color="#7570b3")
    ax_b2.tick_params(axis="y", colors="#7570b3")
    leg_b = ax_b2.legend([b1, b2], [b1.get_label(), b2.get_label()], loc="upper right", frameon=True, facecolor="white", framealpha=0.95)
    leg_b.set_zorder(10)

    # Panel C: Corrección PSFC vs MSLP y viento en sep. 2024
    ax_c = fig.add_subplot(gs[:, 1])
    asu24 = t2[t2["sitio"] == "Asuncion_WMO86218"].set_index("variable")
    cats = ["Presión PSFC\n(ARGENCON orig.)", "Presión MSLP\n(corregida)", "T2 (°C)", "Viento 10 m\n(m s⁻¹)"]
    keys = ["Presion_PSFC_ARGENCON_orig", "Presion_MSLP_corregida", "T2_C", "WSPD_ms"]
    biases = [float(asu24.loc[k, "bias"]) for k in keys]
    rmses = [float(asu24.loc[k, "rmse"]) for k in keys]
    xc = np.arange(len(cats))
    ax_c.barh(xc - 0.18, biases, height=0.34, color="#386cb0", label="Sesgo (WRF − obs.)")
    ax_c.barh(xc + 0.18, rmses, height=0.34, color="#e7298a", alpha=0.8, label="RMSE")
    ax_c.axvline(0, color="#333333", lw=0.8)
    for i, (bi, rm) in enumerate(zip(biases, rmses)):
        bi_txt = f"{bi:+.2f}".replace(".", ",").replace("-", "−")
        rm_txt = f"{rm:.2f}".replace(".", ",")
        ax_c.text(bi - 0.35 if bi < 0 else bi + 0.35, i - 0.18, bi_txt, va="center", ha="right" if bi < 0 else "left", fontsize=7.8)
        ax_c.text(rm + 0.35, i + 0.18, rm_txt, va="center", ha="left", fontsize=7.8)
    ax_c.set_yticks(xc)
    ax_c.set_yticklabels(cats)
    ax_c.set_xlim(min(biases) - 4.5, max(rmses) + 4.5)
    ax_c.xaxis.set_major_formatter(comma_fmt(0))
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
    s_ac = reindex_hourly_with_gaps(pd.read_parquet(OUT_ROOT / "productos" / "202409" / "pm25_Region_Asuncion_Central_1_4.parquet"))
    s_ce = reindex_hourly_with_gaps(pd.read_parquet(OUT_ROOT / "productos" / "202409" / "pm25_Region_CDE_Hernandarias_5_7.parquet"))

    fig = plt.figure(figsize=(13.0, 7.1), constrained_layout=True)
    gs = GridSpec(2, 2, figure=fig, height_ratios=[1.05, 1.05])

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
    ax_a.set_ylim(0, 30)
    ax_a.yaxis.set_major_formatter(comma_fmt(0))
    ax_a.set_ylabel("PM₂,₅ (µg m⁻³)")
    ax_a.set_title("(a) E01–E10 (desarrollo, núcleo urbano 9): media y P90 de PM₂,₅", loc="left", fontweight="bold")
    ax_a.grid(True, axis="y", ls=":", alpha=0.4)
    ax_a.legend(loc="upper right", ncol=2, frameon=True, fontsize=7.5)

    # Panel B: Variabilidad entre estaciones FIUNA y celda compartida (77,119)
    ax_b = fig.add_subplot(gs[0, 1])
    x4 = np.arange(len(t4))
    is_shared = t4["celda_iy_ix"] == "(77,119)"
    cols_bar = ["#e7298a" if sh else "#386cb0" for sh in is_shared]
    ax_b.bar(x4 - 0.18, t4["obs_mean"], width=0.34, color=cols_bar, alpha=0.85, label="Obs. FIUNA (rosa: celda compartida)")
    ax_b.bar(x4 + 0.18, t4["mod_mean"], width=0.34, color="#1b9e77", alpha=0.8, label="CHIMERE (celda asignada)")
    st_labels = ["Est. 1*" if int(s) == 1 else f"Est. {int(s)}" for s in t4["station_id"]]
    ax_b.set_xticks(x4)
    ax_b.set_xticklabels(st_labels, rotation=32, ha="right")
    ax_b.set_ylabel("Media PM₂,₅ (µg m⁻³)")
    ax_b.set_ylim(0, 22.8)
    ax_b.yaxis.set_major_formatter(comma_fmt(1))
    ax_b.set_title("(b) Estaciones FIUNA (E01–E10): 5 estaciones en la misma celda 9 km", loc="left", fontweight="bold")
    ax_b.grid(True, axis="y", ls=":", alpha=0.4)
    ax_b.legend(loc="upper left", frameon=True, fontsize=7.4)
    ax_b.text(
        0.99, 0.96,
        "*Est. 1 (Campus UNA): solo E08 parcial,\nE09 y E10 (n = 597 h; resto: n = 1.776 h)",
        transform=ax_b.transAxes, ha="right", va="top", fontsize=7.2,
        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#cccccc", alpha=0.92),
    )

    # Panel C y D: Series horarias sep. 2024 reindexadas sobre malla continua (ruptura en brechas)
    t5 = pd.read_csv(TAB_DIR / "05_chimere_202409_mades_pm25.tsv", sep="\t")
    r_ac = t5[(t5["ventana"] == "csv_completo_01_22") & (t5["ambito"] == "Region_Asuncion_Central_1_4")].iloc[0]
    r_ce = t5[(t5["ventana"] == "csv_completo_01_22") & (t5["ambito"] == "Region_CDE_Hernandarias_5_7")].iloc[0]
    fmt3 = lambda v: f"{float(v):.3f}".replace(".", ",")

    ax_c = fig.add_subplot(gs[1, 0])
    ax_c.plot(s_ac["dt"], s_ac["obs"], color="#222222", lw=1.2, label="Obs. MADES (est. 1–4)")
    ax_c.plot(s_ac["dt"], s_ac["mod"], color="#d95f02", lw=1.2, label="CHIMERE (est. 1–4)")
    ax_c.set_ylabel("PM₂,₅ (µg m⁻³)")
    ax_c.yaxis.set_major_formatter(comma_fmt(0))
    ax_c.set_title(
        f"(c) 01–22 sep. 2024 · Asunción/Central (n={int(r_ac['n'])} h; r={fmt3(r_ac['r'])}; ρ={fmt3(r_ac['rho'])})",
        loc="left", fontweight="bold",
    )
    ax_c.xaxis.set_major_locator(mdates.DayLocator(interval=3))
    ax_c.xaxis.set_major_formatter(FuncFormatter(fecha_es_fmt))
    ax_c.grid(True, ls=":", alpha=0.4)
    ax_c.legend(loc="upper right", frameon=True)

    ax_d = fig.add_subplot(gs[1, 1])
    ax_d.plot(s_ce["dt"], s_ce["obs"], color="#222222", lw=1.2, label="Obs. MADES (est. 5–7)")
    ax_d.plot(s_ce["dt"], s_ce["mod"], color="#1b9e77", lw=1.2, label="CHIMERE (est. 5–7)")
    ax_d.set_ylabel("PM₂,₅ (µg m⁻³)")
    ax_d.yaxis.set_major_formatter(comma_fmt(0))
    ax_d.set_title(
        f"(d) 01–22 sep. 2024 · CDE/Hernandarias (n={int(r_ce['n'])} h; r={fmt3(r_ce['r'])}; ρ={fmt3(r_ce['rho'])})",
        loc="left", fontweight="bold",
    )
    ax_d.xaxis.set_major_locator(mdates.DayLocator(interval=3))
    ax_d.xaxis.set_major_formatter(FuncFormatter(fecha_es_fmt))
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

    fig = plt.figure(figsize=(14.2, 4.9), constrained_layout=True)
    fig.set_constrained_layout_pads(w_pad=0.12, h_pad=0.08, wspace=0.06)
    gs = GridSpec(1, 3, figure=fig)

    # Panel A: Perfil de inyección _fem
    ax_a = fig.add_subplot(gs[0, 0])
    ax_a.bar(x, t6["fem_0_450m_pct"], color="#1b9e77", alpha=0.85, label="0–450 m (capas 1–6)")
    ax_a.bar(x, t6["fem_450_1200m_pct"], bottom=t6["fem_0_450m_pct"], color="#386cb0", alpha=0.85, label="450–1.200 m (capas 7–8)")
    ax_a.bar(
        x, t6["fem_1200_2900m_pct"] + t6["fem_gt2900m_pct"],
        bottom=t6["fem_0_450m_pct"] + t6["fem_450_1200m_pct"], color="#d95f02", alpha=0.85, label=">1.200 m (capas 9–15)",
    )
    ax_a.axvline(9.5, color="#444444", ls=":", lw=1.2)
    ax_a.text(4.5, 103.5, "E01–E10 desarrollo", ha="center", va="bottom", fontsize=7.2, color="#333333")
    ax_a.text(9.65, 103.5, "E13 prueba\n(sin FIUNA)", ha="left", va="bottom", fontsize=6.6, color="#333333")
    ax_a.set_xticks(x)
    ax_a.set_xticklabels(eps, rotation=35, ha="right")
    ax_a.set_xlim(-0.7, 11.45)
    ax_a.set_ylim(0, 134)
    ax_a.set_yticks([0, 20, 40, 60, 80, 100])
    ax_a.yaxis.set_major_formatter(comma_fmt(0))
    ax_a.set_ylabel("Fracción de emisión _fem (%)")
    ax_a.set_title("(a) Inyección vertical efectiva (_fem)", loc="left", fontweight="bold")
    ax_a.legend(loc="upper left", ncol=1, frameon=True, fontsize=7.0)
    ax_a.grid(True, axis="y", ls=":", alpha=0.35)

    # Panel B: Estructura vertical de masa columnar PM2,5 en Asunción (_out 3D)
    ax_b = fig.add_subplot(gs[0, 1])
    ax_b.bar(x - 0.18, t6["out_frac_pbl_pct"], width=0.36, color="#7570b3", alpha=0.85, label="Masa en PBLH (%)")
    ax_b.bar(x + 0.18, t6["out_frac_gt1200m_pct"], width=0.36, color="#e7298a", alpha=0.8, label="Masa >1.200 m (%)")
    ax_b.axvline(9.5, ymin=0.0, ymax=0.81, color="#444444", ls=":", lw=1.2, zorder=1)
    ax_b.text(4.8, 89.0, "E01–E10 desarrollo", ha="center", va="bottom", fontsize=7.2, color="#333333")
    ax_b.text(9.65, 86.0, "E13 prueba\n(sin FIUNA)", ha="left", va="bottom", fontsize=6.6, color="#333333")
    ax_b.set_xticks(x)
    ax_b.set_xticklabels(eps, rotation=35, ha="right")
    ax_b.set_xlim(-0.7, 11.45)
    ax_b.set_ylim(0, 124)
    ax_b.set_yticks([0, 20, 40, 60, 80, 100])
    ax_b.yaxis.set_major_formatter(comma_fmt(0))
    ax_b.set_ylabel("Fracción de masa columnar (%)")
    ax_b.set_title("(b) Masa columnar PM₂,₅ en Asunción (_out)", loc="left", fontweight="bold")
    ax_b.grid(True, axis="y", ls=":", alpha=0.35)

    ax_b2 = ax_b.twinx()
    ax_b2.spines["top"].set_visible(False)
    ax_b2.plot(x, t6["out_col_mass_mgm2"], "ko--", lw=1.1, ms=3.5, label=r"$M_{\mathrm{col}}$ (mg m⁻²)")
    ax_b2.set_ylim(0, 80)
    ax_b2.yaxis.set_major_formatter(comma_fmt(0))
    ax_b2.set_ylabel(r"$M_{\mathrm{col}}$ (mg m⁻²)", color="#222222")
    h1, lab1 = ax_b.get_legend_handles_labels()
    h2, lab2 = ax_b2.get_legend_handles_labels()
    leg_b = ax_b2.legend(h1 + h2, lab1 + lab2, loc="upper left", frameon=True, facecolor="white", framealpha=0.95, fontsize=6.8)
    leg_b.set_zorder(10)
    ax_b2.text(
        0.99, 0.98,
        "No excluyentes:\nsolapan si PBLH > 1.200 m\n(suma posible >100 %)",
        transform=ax_b2.transAxes, ha="right", va="top", fontsize=6.4, zorder=10,
        bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#cccccc", alpha=0.95),
    )

    # Panel C: Condiciones de borde químicas IBC (CO norte vs sur y % emisión externa GFAS)
    ax_c = fig.add_subplot(gs[0, 2])
    ax_c.plot(x, t7["CO_north_ppb"], "o-", color="#d95f02", lw=1.4, label="CO borde norte (ppb)")
    ax_c.plot(x, t7["CO_south_ppb"], "s-", color="#386cb0", lw=1.3, label="CO borde sur (ppb)")
    ax_c.axvline(9.5, ymin=0.0, ymax=0.83, color="#444444", ls=":", lw=1.2, zorder=1)
    ax_c.text(4.5, 422, "E01–E10 desarrollo", ha="center", va="bottom", fontsize=7.2, color="#333333")
    ax_c.text(9.65, 398, "E13 prueba\n(sin FIUNA)", ha="left", va="bottom", fontsize=6.6, color="#333333")
    ax_c.set_xticks(x)
    ax_c.set_xticklabels(eps, rotation=35, ha="right")
    ax_c.set_xlim(-0.7, 11.45)
    ax_c.set_ylim(50, 520)
    ax_c.yaxis.set_major_formatter(comma_fmt(0))
    ax_c.set_ylabel("CO en bordes IBC (ppb)")
    ax_c.set_title("(c) Bordes IBC (LMDz4-INCA3) y emisión externa", loc="left", fontweight="bold")
    ax_c.grid(True, ls=":", alpha=0.35)

    ax_c2 = ax_c.twinx()
    ax_c2.spines["top"].set_visible(False)
    ax_c2.bar(x, t7["gfas_emision_externa_pct"], width=0.42, color="#999999", alpha=0.32, label="Emisión GFAS externa (%)")
    ax_c2.set_ylim(0, 88)
    ax_c2.yaxis.set_major_formatter(comma_fmt(0))
    ax_c2.set_ylabel("Emisión GFAS externa (%)", color="#555555")
    h1, lab1 = ax_c.get_legend_handles_labels()
    h2, lab2 = ax_c2.get_legend_handles_labels()
    leg_c = ax_c2.legend(h1 + h2, lab1 + lab2, loc="upper right", frameon=True, facecolor="white", framealpha=0.95, fontsize=6.8)
    leg_c.set_zorder(10)

    for ext in ("pdf", "png"):
        fig.savefig(FIG_DIR / f"fig03_chimere_vertical_y_bordes.{ext}", dpi=300)
    plt.close(fig)
    print("Generada fig03")


def make_fig_argencon():
    """Contraste regional para la ventana 1–16, con brechas abiertas."""
    fig, axes = plt.subplots(2, 1, figsize=(6.4, 5.8), sharex=True, layout="constrained")
    regions = [("asuncion_central", "Asunción y Central"), ("itaipu", "Ciudad del Este y Hernandarias")]
    for ax, (key, name) in zip(axes, regions):
        path = OUT_ROOT / "productos" / "202409" / f"pm25_{key}_mean_20240901_20240916_timeseries.csv"
        data = pd.read_csv(path).rename(
            columns={"time_utc": "dt", "observed_mean": "obs", "modelled_mean": "mod"},
        )
        data = reindex_hourly_with_gaps(data)
        ax.plot(data["dt"], data["obs"], color="#222222", lw=1.15, label="MADES")
        ax.plot(data["dt"], data["mod"], color="#d95f02", lw=1.1, label="CHIMERE")
        ax.set_title(name, loc="left", fontweight="bold")
        ax.set_ylabel("PM₂,₅ (µg m⁻³)")
        ax.grid(True, ls=":", alpha=0.4)
        ax.legend(frameon=False)
    axes[-1].xaxis.set_major_locator(mdates.DayLocator(interval=3))
    axes[-1].xaxis.set_major_formatter(FuncFormatter(fecha_es_fmt))
    axes[-1].set_xlabel("Fecha (UTC)")
    for ext in ("pdf", "png"):
        fig.savefig(FIG_DIR / f"fig07_pm25_regional_timeseries_combined.{ext}", dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    import sys
    if "--only-fig01" in sys.argv:
        make_fig01()
    elif "--only-fig02" in sys.argv:
        make_fig02()
        make_fig_argencon()
    else:
        make_fig01()
        make_fig02()
        make_fig03()
        make_fig_argencon()
