#!/usr/bin/env python3
"""Generacion de 4 figuras vectoriales PDF limpias para el expediente MADES 2022-2026.

Cumple las convenciones de tesis_maestria/AGENTS.md: espanol academico natural,
coma decimal en ejes y anotaciones, cero identificadores internos de codigo o columnas.
"""
from __future__ import annotations

import os
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.ticker import FuncFormatter

mpl.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 8.5,
        "axes.titlesize": 9.5,
        "axes.labelsize": 8.5,
        "xtick.labelsize": 7.8,
        "ytick.labelsize": 7.8,
        "legend.fontsize": 7.6,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    }
)

OUT_DIR = Path(__file__).resolve().parents[1]
TAB_DIR = OUT_DIR / "tablas"
FIG_DIR = OUT_DIR / "figuras"
CACHE_DIR = Path(os.environ.get(
    "MADES_PRODUCT_DIR", "/home/dbaez/tesis/data/mades/productos_temporales/utc_declarado_20261226",
))

ST_LABELS = {
    1: "1 · Parque Guasú (ref.)",
    10: "10 · Parque Guasú (Kunak)",
    8: "8 · FIUNA (Kunak)",
    9: "9 · Costanera Norte (Kunak)",
    2: "2 · Costanera (Oizom)",
    3: "3 · Villa Elisa (Oizom)",
    4: "4 · Campus UNA (hist.)",
    5: "5 · Itaipú Km 3,5 (CDE)",
    6: "6 · Itaipú Piscicultura",
    7: "7 · Itaipú Tati Yupi",
}

ST_ORDER = [1, 10, 8, 9, 2, 3, 4, 5, 6, 7]

TECH_COLORS = {
    "Thermo Fisher": "#1b4f72",
    "Kunak AirPro": "#2e86c1",
    "Oizom (Asunción/Central)": "#d35400",
    "Oizom (Alto Paraná)": "#1e8449",
}


MESES_ES = {1: "Ene", 2: "Feb", 3: "Mar", 4: "Abr", 5: "May", 6: "Jun", 7: "Jul", 8: "Ago", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dic"}


def fmt_mes_anio_es(x, pos=None) -> str:
    dt = mdates.num2date(x)
    return f"{MESES_ES[dt.month]}\n{dt.year}"


def fmt_dia_mes_es(x, pos=None) -> str:
    dt = mdates.num2date(x)
    return f"{dt.day:02d} {MESES_ES[dt.month].lower()}"


def fmt_es(dec: int = 1):
    def _f(x, pos=None):
        if dec == 0:
            s = f"{int(round(x)):,}".replace(",", "\u202f")
        else:
            s = f"{x:,.{dec}f}".replace(",", "\u202f").replace(".", ",")
        return s.replace("-", "\u2212")

    return FuncFormatter(_f)


def fmt_num(x: float, dec: int = 2) -> str:
    if dec == 0:
        s = f"{int(round(x)):,}".replace(",", "\u202f")
    else:
        s = f"{x:,.{dec}f}".replace(",", "\u202f").replace(".", ",")
    return s.replace("-", "\u2212")


def flag_zero_flatlines(s: pd.Series, min_len: int = 12) -> pd.Series:
    if len(s) == 0:
        return pd.Series(dtype=bool)
    grid = pd.date_range(s.index.min(), s.index.max(), freq="h", tz="UTC")
    sg = s.reindex(grid)
    is_zero = (sg == 0.0).fillna(False).to_numpy()
    flag = np.zeros(len(is_zero), dtype=bool)
    i, n = 0, len(is_zero)
    while i < n:
        if is_zero[i]:
            j = i
            while j < n and is_zero[j]:
                j += 1
            if j - i >= min_len:
                flag[i:j] = True
            i = j
        else:
            i += 1
    return pd.Series(flag, index=grid).reindex(s.index).fillna(False).astype(bool)


# =============================================================================
# FIGURA 1: Cobertura mensual y distribuciones de PM2.5 (2024-2026)
# =============================================================================
def make_fig01(h: pd.DataFrame) -> None:
    m_df = pd.read_csv(TAB_DIR / "07_api_cobertura_mensual_pm25.tsv", sep="\t")
    months = [f"{y}-{m:02d}" for y in (2024, 2025, 2026) for m in range(1, 13)]

    mat = np.full((len(ST_ORDER), len(months)), np.nan)
    for r_i, st in enumerate(ST_ORDER):
        sub = m_df[m_df["station_id"] == st].set_index("mes")
        for c_i, ym in enumerate(months):
            if ym in sub.index:
                mat[r_i, c_i] = float(sub.loc[ym, "cobertura_pct"])

    fig = plt.figure(figsize=(11.8, 6.4))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.25, 1.0], wspace=0.22)
    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])

    # Panel (a): Coverage heatmap
    cmap = mpl.colormaps["YlGnBu"].copy()
    cmap.set_bad("#f0f0f0")
    im = ax1.imshow(mat, aspect="auto", cmap=cmap, vmin=0, vmax=100, interpolation="nearest")
    ax1.set_yticks(range(len(ST_ORDER)))
    ax1.set_yticklabels([ST_LABELS[s] for s in ST_ORDER], fontsize=7.6)
    xticks = [0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 35]
    xlabels = ["Ene\n2024", "Abr", "Jul", "Oct", "Ene\n2025", "Abr", "Jul", "Oct", "Ene\n2026", "Abr", "Jul", "Oct", "Dic"]
    ax1.set_xticks(xticks)
    ax1.set_xticklabels(xlabels, fontsize=7.3)
    ax1.axhline(6.5, color="#222222", lw=1.2, ls="--")
    ax1.text(35.1, 6.22, "Asunción y Central", fontsize=7.2, fontweight="bold", color="#222222", va="bottom", ha="right",
             bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="#cccccc", alpha=0.92))
    ax1.text(35.1, 6.78, "Alto Paraná", fontsize=7.2, fontweight="bold", color="#1e8449", va="top", ha="right",
             bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="#a9dfbf", alpha=0.92))
    ax1.set_title("(a) Cobertura horaria mensual de $\\mathrm{PM}_{2{,}5}$ (2024–2026)", fontweight="bold", pad=11)
    cb = fig.colorbar(im, ax=ax1, orientation="horizontal", fraction=0.05, pad=0.14, aspect=30)
    cb.set_label("Cobertura mensual (%)", fontsize=7.8)
    cb.ax.xaxis.set_major_formatter(fmt_es(0))
    for sp in ("top", "right"):
        ax1.spines[sp].set_visible(True)
        ax1.spines[sp].set_color("#bbbbbb")

    # Panel (b): Distributions P5-P95, IQR, Median across 2024-2026 (clean for Est 1 & Est 2 zero-stuck marked)
    pm25 = h[(h["variable"] == "pm25") & (h["hour_utc"] >= "2024-01-01")].copy()
    y_positions = np.arange(len(ST_ORDER))
    for idx, st in enumerate(ST_ORDER):
        sub = pm25[pm25["station_id"] == st].set_index("hour_utc")["val"].sort_index()
        # Display full-series distribution (and mark Est. 1 and Est. 2 sensitivity in caption/annotation)
        if st == 1:
            col = TECH_COLORS["Thermo Fisher"]
        elif st in (8, 9, 10):
            col = TECH_COLORS["Kunak AirPro"]
        elif st in (2, 3, 4):
            col = TECH_COLORS["Oizom (Asunción/Central)"]
        else:
            col = TECH_COLORS["Oizom (Alto Paraná)"]

        # Exclude negative/zero-flatline outage hours for Est. 1 and Est. 2 in main bar + show note
        if st == 1:
            zf = flag_zero_flatlines(sub, 12)
            vals = sub[(sub >= 0) & (~zf)].to_numpy()
        elif st == 2:
            zf = flag_zero_flatlines(sub, 12)
            vals = sub[~zf].to_numpy()
        else:
            vals = sub.to_numpy()

        q05, q25, q50, q75, q95 = np.quantile(vals, [0.05, 0.25, 0.50, 0.75, 0.95])
        ax2.plot([q05, q95], [idx, idx], color=col, lw=1.4, zorder=2)
        ax2.plot([q25, q75], [idx, idx], color=col, lw=5.8, solid_capstyle="butt", zorder=3)
        ax2.scatter([q50], [idx], facecolor="white", edgecolor=col, s=26, lw=1.3, zorder=4)
        ax2.text(q95 + 0.9, idx, f"P50: {fmt_num(q50, 1)}", va="center", ha="left", fontsize=7.0, color="#333333")

    ax2.set_yticks(y_positions)
    ax2.set_yticklabels(["" for _ in ST_ORDER])
    ax2.invert_yaxis()
    ax2.axhline(6.5, color="#222222", lw=1.2, ls="--")
    ax2.set_xlim(0, 68)
    ax2.xaxis.set_major_formatter(fmt_es(0))
    ax2.set_xlabel("Concentración horaria de $\\mathrm{PM}_{2{,}5}$ ($\\mu\\mathrm{g}\\,\\mathrm{m}^{-3}$)")
    ax2.set_title("(b) Distribución P5–P95, IQR y mediana (2024–2026)", fontweight="bold", pad=11)
    ax2.grid(axis="x", ls=":", alpha=0.5)

    handles = [
        mpl.lines.Line2D([0], [0], color=c, lw=5, label=lbl)
        for lbl, c in TECH_COLORS.items()
    ]
    ax2.legend(handles=handles, loc="lower right", frameon=True, facecolor="white", framealpha=0.95, edgecolor="#cccccc")
    ax2.text(
        0.98,
        0.82,
        "Est. 1 y 2: excluidas horas\nnegativas o en cero persistente",
        transform=ax2.transAxes,
        ha="right",
        va="top",
        fontsize=6.8,
        color="#444444",
        bbox=dict(boxstyle="round,pad=0.28", fc="white", ec="#cccccc", alpha=0.95),
    )

    fig.subplots_adjust(left=0.215, right=0.98, top=0.88, bottom=0.16)
    fig.savefig(FIG_DIR / "fig01_mades_cobertura_y_distribuciones_pm25.pdf")
    plt.close(fig)


# =============================================================================
# FIGURA 2: Ciclos estacionales, multifraccion y contraste de proximidad 2026
# =============================================================================
def make_fig02(h: pd.DataFrame) -> None:
    fig = plt.figure(figsize=(12.2, 7.2))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.05], width_ratios=[1.15, 1.0], hspace=0.36, wspace=0.26)
    ax_a = fig.add_subplot(gs[0, :])
    ax_b = fig.add_subplot(gs[1, 0])
    ax_c = fig.add_subplot(gs[1, 1])

    # Panel (a): Monthly median PM2.5 timeline 2024-2026 by group
    pm25 = h[(h["variable"] == "pm25") & (h["hour_utc"] >= "2024-01-01")].copy()
    # Clean Est 1 and Est 2 outage hours so monthly curves reflect real concentrations
    for st_clean in (1, 2):
        sub = pm25[pm25["station_id"] == st_clean].set_index("hour_utc")["val"].sort_index()
        zf = flag_zero_flatlines(sub, 12)
        bad_ts = zf[zf].index
        if st_clean == 1:
            bad_ts = bad_ts.union(sub[sub < 0].index)
        pm25 = pm25[~((pm25["station_id"] == st_clean) & (pm25["hour_utc"].isin(bad_ts)))]

    pm25["ym"] = pm25["hour_utc"].dt.tz_localize(None).dt.to_period("M").dt.to_timestamp()
    groups = [
        ("Asunción/Central (Oizom, est. 2–4)", [2, 3, 4], TECH_COLORS["Oizom (Asunción/Central)"], "-o"),
        ("Alto Paraná (Oizom, est. 5–7)", [5, 6, 7], TECH_COLORS["Oizom (Alto Paraná)"], "-s"),
        ("Parque Guasú (referencia, est. 1)", [1], TECH_COLORS["Thermo Fisher"], "-^"),
        ("Asunción (Kunak AirPro, est. 8–10)", [8, 9, 10], TECH_COLORS["Kunak AirPro"], "-D"),
    ]
    for lbl, sts, col, fmt in groups:
        g = pm25[pm25["station_id"].isin(sts)]
        # Hourly network median first, then monthly median (requiring >= 180 h)
        hm = g.groupby("hour_utc")["val"].median()
        ym_idx = hm.index.tz_localize(None).to_period("M").to_timestamp()
        mm = hm.groupby(ym_idx).agg(["count", "median"])
        mm = mm[mm["count"] >= 180]
        ax_a.plot(mm.index, mm["median"], fmt, color=col, lw=1.6, ms=4.2, label=lbl)

    ax_a.axvspan(pd.Timestamp("2024-08-25"), pd.Timestamp("2024-10-05"), color="#f5b7b1", alpha=0.35, zorder=0)
    ax_a.annotate(
        "Episodio extremo\nsep. 2024",
        xy=(pd.Timestamp("2024-09-01"), 20.5),
        xytext=(pd.Timestamp("2024-11-15"), 23.0),
        fontsize=7.6,
        color="#922b21",
        fontweight="bold",
        arrowprops=dict(arrowstyle="->", color="#922b21", lw=0.9),
    )
    ax_a.set_ylim(0, 33.5)
    ax_a.set_ylabel("Mediana mensual $\\mathrm{PM}_{2{,}5}$ ($\\mu\\mathrm{g}\\,\\mathrm{m}^{-3}$)")
    ax_a.set_title("(a) Evolución estacional mensual de $\\mathrm{PM}_{2{,}5}$ por polo y tecnología (2024–2026)", fontweight="bold", pad=11)
    ax_a.yaxis.set_major_formatter(fmt_es(0))
    ax_a.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 4, 7, 10]))
    ax_a.xaxis.set_major_formatter(FuncFormatter(fmt_mes_anio_es))
    ax_a.grid(axis="y", ls=":", alpha=0.5)
    ax_a.legend(loc="upper center", ncol=2, frameon=True, facecolor="white", framealpha=0.95, edgecolor="#cccccc")

    # Panel (b): Multifraction ratios by regime (consistent with Table 12; Alto Parana flagged for cross-export inversions)
    mf = pd.read_csv(TAB_DIR / "12_api_multifraccion_fondo_vs_extremos.tsv", sep="\t")
    cats = [
        ("Asunción/Central\n(Oizom, est. 2–3)", [2, 3], False),
        ("Alto Paraná*\n(Oizom, est. 5–7)", [5, 6, 7], True),
        ("Asunción\n(Kunak 2026, est. 8–10)", [8, 9, 10], False),
    ]
    x = np.arange(len(cats))
    w = 0.24
    reg_specs = [
        ("Fondo (<P50)", "Fondo (<P50)", "#aed6f1", -w),
        ("Extremo (>P90)", "Extremo (>P90)", "#2e86c1", 0.0),
        ("Episodio sep. 2024", "Sep. 2024", "#c0392b", w),
    ]
    for reg_key, reg_lbl, col, dx in reg_specs:
        vals_25_10 = []
        vals_1_25 = []
        flags = []
        for _, sts, is_flagged in cats:
            sub = mf[(mf["station_id"].isin(sts)) & (mf["regimen"] == reg_key)]
            vals_25_10.append(sub["coc_pm25_pm10_p50"].median() if len(sub) else np.nan)
            vals_1_25.append(sub["coc_pm1_pm25_p50"].median() if len(sub) else np.nan)
            flags.append(is_flagged)
        bars = ax_b.bar(x + dx, vals_25_10, width=w * 0.92, color=col, edgecolor="#333333", lw=0.5, label=f"$\\mathrm{{PM}}_{{2{{,}}5}}/\\mathrm{{PM}}_{{10}}$ · {reg_lbl}")
        for bar, flg in zip(bars, flags):
            if flg:
                bar.set_hatch("///")
                bar.set_alpha(0.72)
        ax_b.scatter(x + dx, vals_1_25, marker="D", s=26, facecolor="white", edgecolor=col, lw=1.3, zorder=5)
        for xi, v1, v2 in zip(x + dx, vals_25_10, vals_1_25):
            if not np.isnan(v1):
                ax_b.text(xi, v1 + 0.015, fmt_num(v1, 2), ha="center", va="bottom", fontsize=6.6, color="#222222")
            if not np.isnan(v2):
                txt_col = "#1f618d" if col == "#aed6f1" else col
                ax_b.text(xi, v2 + 0.02, fmt_num(v2, 2), ha="center", va="bottom", fontsize=6.7, color=txt_col, fontweight="bold")

    ax_b.scatter([], [], marker="D", s=26, facecolor="white", edgecolor="#333333", lw=1.2, label="Rombos: $\\mathrm{PM}_1/\\mathrm{PM}_{2{,}5}$")
    ax_b.set_xticks(x)
    ax_b.set_xticklabels([c[0] for c in cats], fontsize=7.6)
    ax_b.set_ylim(0, 1.32)
    ax_b.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax_b.yaxis.set_major_formatter(fmt_es(1))
    ax_b.set_ylabel("Cociente granulométrico mediano")
    ax_b.set_title("(b) Cocientes granulométricos registrados según régimen", fontweight="bold", pad=9)
    ax_b.grid(axis="y", ls=":", alpha=0.5)
    ax_b.legend(loc="upper center", ncol=2, fontsize=6.5, frameon=True, facecolor="white", framealpha=0.96, edgecolor="#cccccc")
    ax_b.text(
        0.50,
        0.03,
        "*Alto Paraná (barras rayadas): 18–25 % inversiones $\\mathrm{PM}_1>\\mathrm{PM}_{2{,}5}$ por discrepancia entre exportaciones",
        transform=ax_b.transAxes,
        ha="center",
        va="bottom",
        fontsize=6.2,
        color="#444444",
        bbox=dict(boxstyle="round,pad=0.20", fc="white", ec="#cccccc", alpha=0.94),
    )

    # Panel (c): 2026 co-located daily scatter Est. 1 (ref.) vs Est. 10 (Kunak, 70 m)
    # Built directly from unfiltered h with the exact same filter as Table 10 (negatives + zero-flatlines >= 12 h).
    w26_raw = h[(h["variable"] == "pm25") & (h["hour_utc"] >= "2026-01-01") & (h["station_id"].isin([1, 10]))].pivot(
        index="hour_utc", columns="station_id", values="val"
    ).sort_index()
    w26_pair = w26_raw[[1, 10]].dropna()
    z1_26 = flag_zero_flatlines(w26_raw[1].dropna(), 12).reindex(w26_pair.index, fill_value=False).astype(bool)
    z10_26 = flag_zero_flatlines(w26_raw[10].dropna(), 12).reindex(w26_pair.index, fill_value=False).astype(bool)
    excluded = (w26_pair[1] < 0) | (w26_pair[10] < 0) | z1_26 | z10_26
    w26 = w26_pair.loc[~excluded]
    d1 = w26[1].groupby(w26.index.normalize()).agg(["count", "mean"])
    d10 = w26[10].groupby(w26.index.normalize()).agg(["count", "mean"])
    dp = pd.concat([d1[d1["count"] >= 18]["mean"].rename("ref"), d10[d10["count"] >= 18]["mean"].rename("kunak")], axis=1).dropna()
    dp_pre = dp[dp.index < pd.Timestamp("2026-06-01", tz="UTC")]
    dp_post = dp[dp.index >= pd.Timestamp("2026-06-01", tz="UTC")]

    ax_c.scatter(dp_pre["ref"], dp_pre["kunak"], s=24, marker="^", alpha=0.85, facecolor="#e67e22", edgecolor="#873600", lw=0.5, label=f"Antes de junio ($n={len(dp_pre)}$ d)", zorder=4)
    ax_c.scatter(dp_post["ref"], dp_post["kunak"], s=20, marker="o", alpha=0.76, facecolor=TECH_COLORS["Kunak AirPro"], edgecolor="#1b4f72", lw=0.4, label=f"Desde junio ($n={len(dp_post)}$ d)", zorder=3)
    lim = max(dp["ref"].max(), dp["kunak"].max()) * 1.06
    ax_c.plot([0, lim], [0, lim], ls="--", color="#888888", lw=1.0, label="Identidad 1:1")
    ratio_post = float((dp_post["kunak"] / dp_post["ref"]).median())
    ax_c.plot([0, lim], [0, ratio_post * lim], ls="-", color="#c0392b", lw=1.2, label=f"Cociente diario desde junio ({fmt_num(ratio_post, 2)})")
    rho_all = float(dp["ref"].corr(dp["kunak"], method="spearman"))
    rho_pre = float(dp_pre["ref"].corr(dp_pre["kunak"], method="spearman"))
    rho_post = float(dp_post["ref"].corr(dp_post["kunak"], method="spearman"))
    ratio_pre = float((dp_pre["kunak"] / dp_pre["ref"]).median())
    ax_c.text(
        0.03,
        0.96,
        f"Parque Guasú (70 m; $n = {len(dp)}$ días $\\geq 18$ h)\n"
        f"Total: $\\rho_d = {fmt_num(rho_all, 3)}$\n"
        f"Antes de junio: $\\rho_d = {fmt_num(rho_pre, 3)}$, $\\mathrm{{K/R}}_d = {fmt_num(ratio_pre, 2)}$\n"
        f"Desde junio: $\\rho_d = {fmt_num(rho_post, 3)}$, $\\mathrm{{K/R}}_d = {fmt_num(ratio_post, 2)}$",
        transform=ax_c.transAxes,
        va="top",
        ha="left",
        fontsize=6.9,
        bbox=dict(boxstyle="round,pad=0.30", fc="white", ec="#cccccc", alpha=0.95),
        zorder=6,
    )
    ax_c.set_xlim(0, 62)
    ax_c.set_ylim(0, 32)
    ax_c.xaxis.set_major_formatter(fmt_es(0))
    ax_c.yaxis.set_major_formatter(fmt_es(0))
    ax_c.set_xlabel("Parque Guasú referencia ($\\mu\\mathrm{g}\\,\\mathrm{m}^{-3}$, media diaria)")
    ax_c.set_ylabel("Parque Guasú Kunak ($\\mu\\mathrm{g}\\,\\mathrm{m}^{-3}$, media diaria)")
    ax_c.set_title("(c) Contraste co-ubicado en Parque Guasú (2026)", fontweight="bold", pad=9)
    ax_c.grid(ls=":", alpha=0.5)
    ax_c.legend(loc="lower right", fontsize=6.7, frameon=True, facecolor="white", framealpha=0.95, edgecolor="#cccccc")

    fig.subplots_adjust(left=0.07, right=0.98, top=0.90, bottom=0.09)
    fig.savefig(FIG_DIR / "fig02_mades_ciclos_multifraccion_y_contraste2026.pdf")
    plt.close(fig)


# =============================================================================
# FIGURA 3: Coherencia espacial, gases/meteorologia y episodio sep. 2024
# =============================================================================
def make_fig03(h: pd.DataFrame) -> None:
    fig = plt.figure(figsize=(13.0, 7.6))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.15, 0.95], width_ratios=[0.92, 1.28], hspace=0.40, wspace=0.58)
    ax_a = fig.add_subplot(gs[0, 0])
    ax_b = fig.add_subplot(gs[0, 1])
    ax_c = fig.add_subplot(gs[1, :])

    # Panel (a): Spatial coherence matrix (Spearman hourly anomalies, Oizom 2-7, 2024-2025)
    sp = pd.read_csv(TAB_DIR / "09_api_coherencia_espacial_pares.tsv", sep="\t")
    sp24 = sp[(sp["periodo"] == "2024_2025") & (sp["filtro"] == "todos")]
    sts = [2, 3, 4, 5, 6, 7]
    short_lbl = {
        2: "Costanera",
        3: "Villa Elisa",
        4: "Campus UNA",
        5: "Itaipú Km 3,5",
        6: "Piscicultura",
        7: "Tati Yupi",
    }
    M = np.eye(len(sts))
    for _, row in sp24.iterrows():
        if row["est_a"] in sts and row["est_b"] in sts:
            i, j = sts.index(int(row["est_a"])), sts.index(int(row["est_b"]))
            M[i, j] = M[j, i] = float(row["spearman_anom_h"])

    im_a = ax_a.imshow(M, cmap="YlGnBu", vmin=0.25, vmax=1.0)
    ax_a.set_xticks(range(len(sts)))
    ax_a.set_yticks(range(len(sts)))
    ax_a.set_xticklabels([short_lbl[s] for s in sts], rotation=35, ha="right", fontsize=7.4)
    ax_a.set_yticklabels([short_lbl[s] for s in sts], fontsize=7.4)
    for i in range(len(sts)):
        for j in range(len(sts)):
            val = M[i, j]
            txt_c = "white" if val > 0.68 else "#111111"
            ax_a.text(j, i, fmt_num(val, 2), ha="center", va="center", fontsize=7.1, color=txt_c, fontweight="bold" if i != j else "normal")
    ax_a.axhline(2.5, color="#c0392b", lw=1.4)
    ax_a.axvline(2.5, color="#c0392b", lw=1.4)
    cb_a = fig.colorbar(im_a, ax=ax_a, fraction=0.046, pad=0.04)
    cb_a.set_label("Spearman $\\rho$ (anomalías)", fontsize=7.5)
    cb_a.ax.yaxis.set_major_formatter(fmt_es(1))
    ax_a.set_title("(a) Coherencia espacial de $\\mathrm{PM}_{2{,}5}$ (2024–2025)", fontweight="bold", pad=8)

    # Panel (b): Heatmap of median Spearman PM2.5 vs criteria gases & meteorology
    as_df = pd.read_csv(TAB_DIR / "13_api_asociaciones_gases_meteo.tsv", sep="\t")
    cov_order = ["co", "no", "no2", "o3", "so2", "temperature", "relative_humidity", "pressure", "wind_speed"]
    cov_labels = ["CO", "NO", "$\\mathrm{NO}_2$", "$\\mathrm{O}_3$", "$\\mathrm{SO}_2$", "Temp.", "HR", "Presión", "Viento"]
    rows_spec = [
        ("Oizom · Sep. 2024", "Oizom", ["Septiembre 2024"]),
        ("Oizom · Seca (jul.–oct.)", "Oizom", ["Est. seca (jul.-oct.)", "Est. seca (jul.-oct., pre-cambio CO)"]),
        ("Oizom · Resto del año", "Oizom", ["Resto del año (nov.-jun.)", "Resto del año (nov.-jun., pre-cambio CO)"]),
        ("Kunak · Seca (2026)", "Kunak AirPro", ["Est. seca (jul.-oct.)"]),
        ("Kunak · Resto (2026)", "Kunak AirPro", ["Resto del año (nov.-jun.)"]),
        ("Referencia · Seca (2026)", "Thermo Fisher", ["Est. seca (jul.-oct.)"]),
        ("Referencia · Resto (2026)", "Thermo Fisher", ["Resto del año (nov.-jun.)"]),
    ]
    B = np.full((len(rows_spec), len(cov_order)), np.nan)
    for r_i, (_, tech, regs) in enumerate(rows_spec):
        sub = as_df[(as_df["tecnologia"] == tech) & (as_df["regimen"].isin(regs))]
        for c_i, cv in enumerate(cov_order):
            s_cv = sub[sub["covariable"] == cv]["spearman_pm25"]
            if len(s_cv):
                B[r_i, c_i] = float(s_cv.median())

    cmap_b = mpl.colormaps["RdBu_r"].copy()
    cmap_b.set_bad("#eeeeee")
    im_b = ax_b.imshow(B, aspect="auto", cmap=cmap_b, vmin=-0.75, vmax=0.75)
    ax_b.set_xticks(range(len(cov_order)))
    ax_b.set_xticklabels(cov_labels, fontsize=7.6)
    ax_b.set_yticks(range(len(rows_spec)))
    ax_b.set_yticklabels([r[0] for r in rows_spec], fontsize=7.4)
    for i in range(B.shape[0]):
        for j in range(B.shape[1]):
            v = B[i, j]
            if np.isnan(v):
                ax_b.text(j, i, "—", ha="center", va="center", fontsize=7.2, color="#888888")
            else:
                tc = "white" if abs(v) > 0.48 else "#111111"
                ax_b.text(j, i, fmt_num(v, 2), ha="center", va="center", fontsize=6.9, color=tc)
    ax_b.axvline(4.5, color="#222222", lw=1.1, ls="--")
    cb_b = fig.colorbar(im_b, ax=ax_b, fraction=0.042, pad=0.03)
    cb_b.set_label("Mediana Spearman $\\rho$", fontsize=7.5)
    cb_b.ax.yaxis.set_major_formatter(fmt_es(1))
    ax_b.set_title("(b) Asociación horaria de $\\mathrm{PM}_{2{,}5}$ con gases y meteorología", fontweight="bold", pad=8)

    # Panel (c): Synchronized regional PM2.5 hourly time series during September 2024
    sep = h[(h["variable"] == "pm25") & (h["hour_utc"] >= "2024-09-01") & (h["hour_utc"] < "2024-10-01")].copy()
    grid_sep = pd.date_range("2024-09-01 00:00", "2024-09-30 23:00", freq="h", tz="UTC")
    asu_sep = sep[sep["station_id"].isin([2, 3, 4])].groupby("hour_utc")["val"].median().reindex(grid_sep)
    ap_sep = sep[sep["station_id"].isin([5, 6, 7])].groupby("hour_utc")["val"].median().reindex(grid_sep)

    ax_c.plot(grid_sep.tz_localize(None), asu_sep.values, color=TECH_COLORS["Oizom (Asunción/Central)"], lw=1.25, label="Asunción y Central (mediana est. 2–4)")
    ax_c.plot(grid_sep.tz_localize(None), ap_sep.values, color=TECH_COLORS["Oizom (Alto Paraná)"], lw=1.25, alpha=0.9, label="Alto Paraná (mediana est. 5–7)")
    dist = pd.read_csv(TAB_DIR / "08_api_distribuciones_pm25_polo_anio.tsv", sep="\t")
    dist = dist[(dist["nivel"] == "polo_tecnologia_anio") & (dist["tecnologia"] == "Oizom")
                & (dist["periodo"].astype(str) == "2024")].set_index("polo")
    asu_2024 = dist.loc["Asunción/Central", "p50"]
    ap_2024 = dist.loc["Alto Paraná", "p50"]
    ax_c.axhline(float(asu_2024), color=TECH_COLORS["Oizom (Asunción/Central)"], ls=":", lw=0.9, alpha=0.8, label="Mediana anual 2024 Asunción/Central (" + fmt_num(asu_2024, 1) + " $\\mu\\mathrm{g}\\,\\mathrm{m}^{-3}$)")
    ax_c.axhline(float(ap_2024), color=TECH_COLORS["Oizom (Alto Paraná)"], ls=":", lw=0.9, alpha=0.8, label="Mediana anual 2024 Alto Paraná (" + fmt_num(ap_2024, 1) + " $\\mu\\mathrm{g}\\,\\mathrm{m}^{-3}$)")
    ax_c.set_ylabel("$\\mathrm{PM}_{2{,}5}$ horaria ($\\mu\\mathrm{g}\\,\\mathrm{m}^{-3}$)")
    ax_c.set_title("(c) Evolución horaria sincronizada en ambos polos durante septiembre de 2024", fontweight="bold", pad=6)
    ax_c.yaxis.set_major_formatter(fmt_es(0))
    ax_c.xaxis.set_major_locator(mdates.DayLocator(bymonthday=[1, 5, 10, 15, 20, 25, 30]))
    ax_c.xaxis.set_major_formatter(FuncFormatter(fmt_dia_mes_es))
    ax_c.grid(ls=":", alpha=0.5)
    ax_c.legend(loc="upper right", ncol=2, fontsize=7.2, frameon=True, facecolor="white", framealpha=0.95, edgecolor="#cccccc")

    fig.subplots_adjust(left=0.08, right=0.93, top=0.93, bottom=0.08)
    fig.savefig(FIG_DIR / "fig03_mades_espacial_gases_meteo_y_sep2024.pdf")
    plt.close(fig)


# =============================================================================
# FIGURA 4: Libros historicos XLS 2021-2023 (estacionalidad y calidad interna)
# =============================================================================
def make_fig04() -> None:
    mon = pd.read_csv(TAB_DIR / "03_xls_estacionalidad_mensual_2021_2023.tsv", sep="\t")
    inv = pd.read_csv(TAB_DIR / "01_xls_inventario_y_cobertura_2021_2023.tsv", sep="\t")
    coh = pd.read_csv(TAB_DIR / "04_xls_coherencia_pm_2021_2023.tsv", sep="\t")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 4.5), gridspec_kw={"width_ratios": [1.22, 1.0], "wspace": 0.42})

    yr_colors = {2021: "#7f8c8d", 2022: "#2e86c1", 2023: "#c0392b"}
    m_lbls = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
    for yr in (2021, 2022, 2023):
        s25 = mon[(mon["anio"] == yr) & (mon["variable"] == "PM25") & (mon["n_validas"] >= 180)].sort_values("mes")
        s10 = mon[(mon["anio"] == yr) & (mon["variable"] == "PM10") & (mon["n_validas"] >= 180)].sort_values("mes")
        ax1.plot(s25["mes"], s25["p50"], "-o", color=yr_colors[yr], lw=1.6, ms=4.2, label=f"$\\mathrm{{PM}}_{{2{{,}}5}}$ {yr}")
        ax1.plot(s10["mes"], s10["p50"], "--s", color=yr_colors[yr], lw=1.2, ms=3.6, alpha=0.8, label=f"$\\mathrm{{PM}}_{{10}}$ {yr}")

    ax1.set_xticks(range(1, 13))
    ax1.set_xticklabels(m_lbls)
    ax1.set_ylim(0, 128)
    ax1.set_ylabel("Mediana mensual (unidades del registro horario)")
    ax1.yaxis.set_major_formatter(fmt_es(0))
    ax1.set_title("(a) Estacionalidad mensual en libros horarios (2021–2023)", fontweight="bold", pad=12)
    ax1.grid(axis="y", ls=":", alpha=0.5)
    ax1.legend(loc="upper left", ncol=3, fontsize=7.1, frameon=True, facecolor="white", framealpha=0.95, edgecolor="#cccccc")

    # Panel (b): Quality & coherence diagnostics across 2021-2023
    metrics = [
        ("Cobertura $\\mathrm{PM}_{2{,}5}$ (%)", [float(inv[(inv["anio"] == y) & (inv["variable"] == "PM25")]["cobertura_pct"].iloc[0]) for y in (2021, 2022, 2023)]),
        ("Negativos $\\mathrm{NO}_2$ (%)", [float(inv[(inv["anio"] == y) & (inv["variable"] == "NO2")]["negativos_pct"].iloc[0]) for y in (2021, 2022, 2023)]),
        ("Negativos $\\mathrm{PM}_{2{,}5}$ (%)", [float(inv[(inv["anio"] == y) & (inv["variable"] == "PM25")]["negativos_pct"].iloc[0]) for y in (2021, 2022, 2023)]),
        ("Inversiones\n$\\mathrm{PM}_{10}<\\mathrm{PM}_{2{,}5}$ (%)", [float(coh[coh["anio"] == y]["inversiones_pos_pct"].iloc[0]) for y in (2021, 2022, 2023)]),
    ]
    y_pos = np.arange(len(metrics))
    h_bar = 0.25
    for idx_y, yr in enumerate((2021, 2022, 2023)):
        vals = [m[1][idx_y] for m in metrics]
        off = (idx_y - 1) * h_bar
        ax2.barh(y_pos + off, vals, height=h_bar * 0.9, color=yr_colors[yr], label=str(yr))
        for yi, v in zip(y_pos + off, vals):
            ax2.text(v + 1.2, yi, f"{fmt_num(v, 1)} %", va="center", ha="left", fontsize=6.9, color="#222222")

    ax2.set_yticks(y_pos)
    ax2.set_yticklabels([m[0] for m in metrics], fontsize=7.6)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 118)
    ax2.xaxis.set_major_formatter(fmt_es(0))
    ax2.set_xlabel("Porcentaje (%)")
    ax2.set_title("(b) Indicadores de integridad y coherencia interna", fontweight="bold", pad=12)
    ax2.grid(axis="x", ls=":", alpha=0.5)
    ax2.legend(loc="lower right", frameon=True, facecolor="white", framealpha=0.95, edgecolor="#cccccc")

    fig.subplots_adjust(left=0.07, right=0.98, top=0.83, bottom=0.14)
    fig.savefig(FIG_DIR / "fig04_mades_xls_2021_2023_estacionalidad_y_coherencia.pdf")
    plt.close(fig)


def main() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    h = pd.read_parquet(CACHE_DIR / "api_hourly.parquet")
    h["hour_utc"] = pd.to_datetime(h["hour_utc"], utc=True)

    make_fig01(h)
    make_fig02(h)
    make_fig03(h)
    print("=== 3 FIGURAS DEL PANEL API GENERADAS EN", FIG_DIR, "===")


if __name__ == "__main__":
    main()
