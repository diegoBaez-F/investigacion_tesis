#!/usr/bin/env python3
"""Generación reproducible de las 5 figuras científicas vectoriales (PDF)."""

from __future__ import annotations

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


BASE_DIR = Path(
    "/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FIUNA/CODEX/REFERENCIA_TEMPORAL"
)
TABLAS_DIR = BASE_DIR / "tablas"
FIGURAS_DIR = BASE_DIR / "figuras"

# Paleta sobria apta para daltonismo (Okabe-Ito adaptada)
COLORS = {
    "H_Efectiva": "#0072B2",
    "H_Asuncion": "#D55E00",
    "H_UTC+3": "#009E73",
    "H_UTC+4": "#CC79A7",
    "H_UTC+2": "#999999",
    "H_UTC+5": "#E69F00",
    "ERA5": "#111111",
    "DINAC": "#56B4E9",
}

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "axes.titlesize": 10,
        "axes.labelsize": 9,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "legend.fontsize": 8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
    }
)


def fig01_procedencia_dinac() -> None:
    hr = pd.read_csv(TABLAS_DIR / "meteostat_estructura_horaria.tsv", sep="\t")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.2), constrained_layout=True)

    hours = hr["hour_utc"].to_numpy()
    syn_mask = hr["es_hora_sinoptica_3h"].to_numpy(dtype=bool)

    # Panel a: Porcentaje con parte decimal no nula por hora UTC
    w = 0.38
    ax1.bar(
        hours - w / 2,
        hr["pct_pres_con_decimal"],
        width=w,
        color="#0072B2",
        label="Presión con decimal (.1–.9)",
    )
    ax1.bar(
        hours + w / 2,
        hr["pct_temp_con_decimal"],
        width=w,
        color="#E69F00",
        label="Temperatura con decimal (.1–.9)",
    )
    for h in hours[syn_mask]:
        ax1.axvspan(h - 0.48, h + 0.48, color="#0072B2", alpha=0.08, zorder=0)
    ax1.set_xticks(hours)
    ax1.set_xlabel("Hora UTC en dinac_meteostat_asu_* (2019–2021)")
    ax1.set_ylabel("Registros con cifra decimal no nula (%)")
    ax1.set_ylim(0, 100)
    ax1.set_title("a) Alternancia trihoraria SYNOP (flag B) vs. METAR entero (flag D)")
    ax1.legend(loc="upper right", frameon=False)
    ax1.grid(axis="y", alpha=0.25, linestyle=":")

    # Panel b: Ciclo medio horario de presión SLP en DINAC mostrando el serrucho QFF/QNH
    ax2.plot(
        hours,
        hr["media_pres_hpa"],
        color="#333333",
        linewidth=1.4,
        zorder=2,
        label="Media horaria SLP (2019–2021)",
    )
    ax2.scatter(
        hours[syn_mask],
        hr.loc[syn_mask, "media_pres_hpa"],
        color="#0072B2",
        s=42,
        zorder=3,
        label="Horas sinópticas 3h (SYNOP QFF, 0,1 hPa)",
    )
    ax2.scatter(
        hours[~syn_mask],
        hr.loc[~syn_mask, "media_pres_hpa"],
        color="#D55E00",
        marker="s",
        s=32,
        zorder=3,
        label="Horas intermedias (METAR QNH entero, 1 hPa)",
    )
    ax2.set_xticks(hours)
    ax2.set_xlabel("Hora UTC")
    ax2.set_ylabel("Presión media reducida al nivel del mar (hPa)")
    ax2.set_title("b) Escalón artificial QFF/QNH (~0,5–1,0 hPa) en diferencias de 1 h")
    ax2.legend(loc="upper right", frameon=False)
    ax2.grid(alpha=0.25, linestyle=":")

    fig.savefig(FIGURAS_DIR / "01_procedencia_y_serrucho_dinac.pdf")
    plt.close(fig)


def fig02_metricas_globales_y_discriminacion() -> None:
    glob = pd.read_csv(TABLAS_DIR / "contraste_global_hipotesis.tsv", sep="\t")
    sens = pd.read_csv(TABLAS_DIR / "sensibilidad_agregacion_duplicados.tsv", sep="\t")

    fig, axes = plt.subplots(2, 3, figsize=(13.2, 7.2), constrained_layout=True)
    order_h = ["H_UTC+2", "H_UTC+3", "H_UTC+4", "H_UTC+5", "H_Asuncion", "H_Efectiva"]
    labels_h = ["+2 h", "+3 h", "+4 h", "+5 h", "America/\nAsuncion", "Efectiva\n(reloj)"]

    panels = [
        (axes[0, 0], "ERA5_2019_2020_celda_cercana", "pres", "a) ERA5 2019–2020: Anomalía de presión", "RMSE (hPa)"),
        (axes[0, 1], "ERA5_2019_2020_celda_cercana", "dpres", "b) ERA5 2019–2020: ΔP horaria (1 h)", "RMSE (hPa/h)"),
        (axes[0, 2], "ERA5_2019_2020_celda_cercana", "temp", "c) ERA5 2019–2020: Anomalía de temperatura", "RMSE (°C)"),
        (axes[1, 0], "DINAC_2019_2021_completo", "pres", "d) DINAC 2019–2021: Anomalía de presión", "RMSE (hPa)"),
        (axes[1, 1], "DINAC_2019_2021_completo", "temp", "e) DINAC 2019–2021: Anomalía de temperatura", "RMSE (°C)"),
    ]

    for ax, ref_tag, vk, title, ylabel in panels:
        sub = glob[(glob["referencia"] == ref_tag) & (glob["variable"] == vk)].set_index("hipotesis").loc[order_h]
        x = np.arange(len(order_h))
        vals = sub["rmse_eval"].to_numpy()
        bar_colors = [COLORS[h] for h in order_h]
        bars = ax.bar(x, vals, color=bar_colors, width=0.62, edgecolor="none", alpha=0.9)
        for bx, val, r_val in zip(bars, vals, sub["pearson_r"].to_numpy()):
            ax.text(
                bx.get_x() + bx.get_width() / 2.0,
                val + 0.015 * max(vals),
                f"{val:.2f}\n(r={r_val:.2f})",
                ha="center",
                va="bottom",
                fontsize=7,
            )
        ax.set_xticks(x)
        ax.set_xticklabels(labels_h)
        ax.set_ylabel(ylabel)
        ax.set_ylim(0, max(vals) * 1.24)
        ax.set_title(title)
        ax.grid(axis="y", alpha=0.25, linestyle=":")

    # Panel f: Sesgo de agregación (:00 exacto vs centrada [-30m,+25m] vs izquierda [00m,+55m]) en Estacion4 R1 invierno 2019
    axf = axes[1, 2]
    s_cent = sens[
        (sens["esquema"] == "media_centrada_[-30m,+25m]_R1_2019_inv_Est04_vs_ERA5")
        & (sens["variable"] == "dpres")
    ].sort_values("hipotesis")
    s_left = sens[
        (sens["esquema"] == "media_izquierda_[00m,+55m]_R1_2019_inv_Est04_vs_ERA5")
        & (sens["variable"] == "dpres")
    ].sort_values("hipotesis")
    st_reg = pd.read_csv(TABLAS_DIR / "contraste_por_estacion_regimen.tsv", sep="\t")
    s_ex00 = st_reg[
        (st_reg["referencia"] == "ERA5")
        & (st_reg["regimen"] == "R1_2019_inv")
        & (st_reg["st_num"] == 4)
        & (st_reg["variable"] == "dpres")
        & (st_reg["hipotesis"].str.startswith("H_UTC+"))
    ].sort_values("hipotesis")

    offs = [2, 3, 4, 5]
    axf.plot(offs, s_ex00["pearson_r"], "-o", color="#0072B2", label="Puntual :00 (centro +0 min)")
    axf.plot(offs, s_cent["pearson_r"], "-s", color="#009E73", label="Media [-30m, +25m] (centro -2,5 min)")
    axf.plot(offs, s_left["pearson_r"], "-^", color="#D55E00", label="Media [00m, +55m] (centro +27,5 min)")
    axf.set_xticks(offs)
    axf.set_xticklabels(["+2 h", "+3 h", "+4 h", "+5 h"])
    axf.set_xlabel("Desplazamiento candidato aplicado a FIUNA")
    axf.set_ylabel("Correlación r en ΔP horaria (vs. ERA5)")
    axf.set_title("f) Sesgo artificial (+27,5 min) de resample('1h') izquierdo")
    axf.legend(loc="lower center", frameon=False, fontsize=7.5)
    axf.grid(alpha=0.25, linestyle=":")

    fig.savefig(FIGURAS_DIR / "02_metricas_globales_y_discriminacion.pdf")
    plt.close(fig)


def fig03_evolucion_mensual_y_deriva() -> None:
    mon = pd.read_csv(TABLAS_DIR / "contraste_mensual_red.tsv", sep="\t")
    drift = pd.read_csv(TABLAS_DIR / "deriva_subhoraria_5min.tsv", sep="\t")

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12.5, 7.4), constrained_layout=True)

    # Panel a: RMSE mensual de anomalía de presión frente a DINAC (33 meses)
    sub_m = mon[(mon["referencia"] == "DINAC") & (mon["variable"] == "pres")].copy()
    sub_m["fecha_mes"] = pd.to_datetime(sub_m["mes"] + "-15")

    for h, lw, ls in [
        ("H_UTC+3", 1.3, "--"),
        ("H_UTC+4", 1.3, "-."),
        ("H_UTC+5", 1.1, ":"),
        ("H_Asuncion", 1.8, "--"),
        ("H_Efectiva", 2.2, "-"),
    ]:
        sh = sub_m[sub_m["hipotesis"] == h].sort_values("fecha_mes")
        ax1.plot(sh["fecha_mes"], sh["rmse_eval"], linestyle=ls, linewidth=lw, marker="o", markersize=3.5, color=COLORS[h], label=h)

    ax1.set_ylim(0.45, 1.52)
    jump_dates = ["2019-10-08", "2020-03-23", "2020-10-04", "2021-03-29", "2021-10-04"]
    for jd in jump_dates:
        ax1.axvline(pd.Timestamp(jd), color="#444444", linestyle=":", linewidth=1.0)
        ax1.text(pd.Timestamp(jd) - pd.Timedelta(days=4), 1.36, jd, rotation=90, va="top", ha="right", fontsize=7.5, color="#333333")

    ax1.set_ylabel("RMSE anomalía de presión vs. DINAC (hPa)")
    ax1.set_title("a) Evolución mensual del error de alineación barométrica en la red FIUNA (2019–2021)")
    ax1.legend(ncol=5, loc="upper left", frameon=True, facecolor="white", framealpha=0.92, edgecolor="none")
    ax1.grid(alpha=0.25, linestyle=":")
    ax1.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    ax1.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))

    # Panel b: Deriva subhoraria a 5 min por régimen (atraso sobre el huso civil nominal +3h/+4h)
    reg_order = [
        "R1_2019_inv",
        "R2_19_20_ver",
        "R3_2020_inv",
        "R4_20_21_ver",
        "R5_2021_inv",
        "R6_2021_ver",
    ]
    reg_labels = [
        "R1 Inv 2019\n(nominal +4h)",
        "R2 Ver 19–20\n(nominal +3h)",
        "R3 Inv 2020\n(nominal +4h)",
        "R4 Ver 20–21\n(nominal +3h)",
        "R5 Inv 2021\n(nominal +4h)",
        "R6 Ver 2021\n(nominal +3h)",
    ]
    x_pos = np.arange(len(reg_order))

    # Banda min-max de toda la red respecto de Estacion10 + atraso absoluto frente a DINAC/ERA5
    highlight_sts = [
        (10, "Estacion10 (Botánico, ~3–4 min/año)", "#009E73", "o"),
        (1, "Estacion1 (Campus UNA, ~10 min/año)", "#56B4E9", "s"),
        (8, "Estacion8 (Centro, ~11 min/año)", "#CC79A7", "^"),
        (4, "Estacion4 (Perón, ~18 min/año)", "#D55E00", "D"),
    ]
    for st_num, lbl, col, mk in highlight_sts:
        sd = drift[drift["st_num"] == st_num].set_index("regimen").reindex(reg_order)
        ax2.plot(
            x_pos,
            sd["atraso_sobre_nominal_dinac_min"],
            marker=mk,
            linewidth=1.8,
            color=col,
            label=lbl,
        )
    ax2.axhline(0, color="#666666", linewidth=0.9, linestyle="-")
    ax2.axhline(30, color="#B22222", linewidth=1.0, linestyle="--", label="Umbral +30 min (empate con huso entero siguiente)")
    ax2.set_xticks(x_pos)
    ax2.set_xticklabels(reg_labels)
    ax2.set_ylabel("Atraso adicional sobre huso nominal (min)")
    ax2.set_title("b) Deriva progresiva de los relojes RTC autónomos (barrido exacto cada 5 min sin interpolación)")
    ax2.legend(loc="upper left", ncol=2, frameon=False)
    ax2.grid(alpha=0.25, linestyle=":")

    fig.savefig(FIGURAS_DIR / "03_evolucion_mensual_y_deriva_rtc.pdf")
    plt.close(fig)


def fig04_foco_marzo_y_octubre_2020() -> None:
    ex = pd.read_csv(TABLAS_DIR / "series_ejemplos_alineadas.tsv", sep="\t")
    ex["utc_dt"] = pd.to_datetime(ex["utc"])

    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(12.2, 9.2), constrained_layout=True)

    # Panel a: Bloque compensatorio del 08/03/2020 (Estacion4)
    s_a = ex[(ex["ventana"] == "compensatorio_2020_03_08") & (ex["st_num"] == 4)].copy()
    for col in ["era5_pres", "pres_H_Efectiva", "pres_H_Asuncion"]:
        s_a[col] = s_a[col] - s_a[col].mean()
    ax1.plot(s_a["utc_dt"], s_a["era5_pres"], "-k", linewidth=2.0, label="ERA5 sp (anomalía)")
    ax1.plot(s_a["utc_dt"], s_a["pres_H_Efectiva"], "-o", color=COLORS["H_Efectiva"], markersize=4.5, label="FIUNA Est4 — H_Efectiva (-60 min en bloque 03:00–04:55)")
    ax1.plot(s_a["utc_dt"], s_a["pres_H_Asuncion"], "--s", color=COLORS["H_Asuncion"], markersize=4.0, label="FIUNA Est4 — America/Asuncion (hueco en 05:00 UTC y desfase)")
    ax1.axvspan(pd.Timestamp("2020-03-08 05:00"), pd.Timestamp("2020-03-08 06:55"), color="#0072B2", alpha=0.10, label="Bloque compensatorio (24 registros)")
    ax1.set_ylim(-1.1, 2.55)
    ax1.set_ylabel("Anomalía de presión (hPa)")
    ax1.set_title("a) Ajuste compensatorio del 08/03/2020 en Estacion4: reconstrucción exacta de la hora 05:00–06:55 UTC")
    ax1.legend(loc="upper left", ncol=2, frameon=True, facecolor="white", framealpha=0.90, edgecolor="none")
    ax1.grid(alpha=0.25, linestyle=":")
    ax1.xaxis.set_major_formatter(mdates.DateFormatter("%m-%d %H:%M"))

    # Panel b: Retroceso estacional enmascarado del 23/03/2020 (d_min=+5, d_id=+13)
    s_b = ex[(ex["ventana"] == "otono_2020_enmascarado") & (ex["st_num"] == 4)].copy()
    for col in ["era5_pres", "pres_H_Efectiva", "pres_H_Asuncion", "pres_H_UTC+3"]:
        s_b[col] = s_b[col] - s_b[col].mean()
    ax2.plot(s_b["utc_dt"], s_b["era5_pres"], "-k", linewidth=2.0, label="ERA5 sp (anomalía)")
    ax2.plot(s_b["utc_dt"], s_b["pres_H_Efectiva"], "-", color=COLORS["H_Efectiva"], linewidth=1.8, label="FIUNA Est4 — H_Efectiva (cambio +3h→+4h en d_id=13, 23/03 13:00)")
    ax2.plot(s_b["utc_dt"], s_b["pres_H_Asuncion"], "--", color=COLORS["H_Asuncion"], linewidth=1.5, label="FIUNA Est4 — America/Asuncion (cambio prematuro el 22/03 03:00 UTC)")
    ax2.plot(s_b["utc_dt"], s_b["pres_H_UTC+3"], ":", color=COLORS["H_UTC+3"], linewidth=1.3, label="FIUNA Est4 — H_UTC+3 fijo (desfasada tras 23/03 17:00 UTC)")
    ax2.axvspan(pd.Timestamp("2020-03-22 03:00"), pd.Timestamp("2020-03-23 16:55"), color="#D55E00", alpha=0.10, label="Ventana de divergencia (38 h)")
    ax2.axvline(pd.Timestamp("2020-03-23 17:00"), color="#0072B2", linestyle="--", linewidth=1.2)
    ax2.set_ylim(-4.6, 4.9)
    ax2.set_ylabel("Anomalía de presión (hPa)")
    ax2.set_title("b) Marzo 2020: transición enmascarada del lunes 23/03/2020 (d_min=+5 min, ΔID=+13 en las 11 estaciones)")
    ax2.legend(loc="upper left", ncol=2, frameon=True, facecolor="white", framealpha=0.90, edgecolor="none", fontsize=7.5)
    ax2.grid(alpha=0.25, linestyle=":")
    ax2.xaxis.set_major_formatter(mdates.DateFormatter("%m-%d %H:%M"))

    # Panel c: Octubre 2020 escalonado entre estaciones (Estacion9 salta 02/10 vs Estacion4 salta 04/10)
    s_c4 = ex[(ex["ventana"] == "octubre_2020_escalonado") & (ex["st_num"] == 4)].copy()
    s_c9 = ex[(ex["ventana"] == "octubre_2020_escalonado") & (ex["st_num"] == 9)].copy()
    ax3.plot(s_c4["utc_dt"], s_c4["era5_pres"] - s_c4["era5_pres"].mean(), "-k", linewidth=2.0, label="ERA5 sp (anomalía)")
    ax3.plot(
        s_c9["utc_dt"],
        s_c9["pres_H_Efectiva"] - s_c9["pres_H_Efectiva"].mean(),
        "-",
        color="#0072B2",
        linewidth=1.6,
        label="Estacion9 — H_Efectiva (adelanto real 02/10 05:45)",
    )
    ax3.plot(
        s_c9["utc_dt"],
        s_c9["pres_H_Asuncion"] - s_c9["pres_H_Asuncion"].mean(),
        "--",
        color="#D55E00",
        linewidth=1.4,
        label="Estacion9 — America/Asuncion (desfasada 1 h entre 02/10 y 04/10)",
    )
    ax3.plot(
        s_c4["utc_dt"],
        s_c4["pres_H_Efectiva"] - s_c4["pres_H_Efectiva"].mean(),
        "-.",
        color="#009E73",
        linewidth=1.5,
        label="Estacion4 — H_Efectiva (adelanto real 04/10 15:50)",
    )
    ax3.axvspan(pd.Timestamp("2020-10-02 09:45"), pd.Timestamp("2020-10-04 04:00"), color="#E69F00", alpha=0.12, label="Est9 ya en UTC-3 mientras America/Asuncion sigue en UTC-4")
    ax3.set_ylim(-9.8, 9.6)
    ax3.set_ylabel("Anomalía de presión (hPa)")
    ax3.set_xlabel("Tiempo UTC")
    ax3.set_title("c) Octubre 2020: adelantos escalonados por estación (02/10 en Est8–9 vs. 04/10 en Est1–7,10)")
    ax3.legend(loc="upper left", ncol=2, frameon=True, facecolor="white", framealpha=0.90, edgecolor="none", fontsize=7.5)
    ax3.grid(alpha=0.25, linestyle=":")
    ax3.xaxis.set_major_formatter(mdates.DateFormatter("%m-%d %H:%M"))

    fig.savefig(FIGURAS_DIR / "04_foco_marzo_abril_y_octubre_2020.pdf")
    plt.close(fig)


def fig05_ventanas_divergencia() -> None:
    win = pd.read_csv(TABLAS_DIR / "contraste_ventanas_cambio.tsv", sep="\t")
    ex = pd.read_csv(TABLAS_DIR / "series_ejemplos_alineadas.tsv", sep="\t")
    ex["utc_dt"] = pd.to_datetime(ex["utc"])

    fig = plt.figure(figsize=(12.4, 7.6), constrained_layout=True)
    gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.1])
    ax1a = fig.add_subplot(gs[0, 0])
    ax1b = fig.add_subplot(gs[0, 1])
    ax2 = fig.add_subplot(gs[1, :])

    # Panel a: Diferencias horarias ΔT (1 h) frente a DINAC en todas las ventanas de divergencia y bloques compensatorios
    div_tags = [
        ("2019_oct_divergencia_69h", "Oct 2019\n(69 h)"),
        ("2020_mar08_bloque_compensatorio_2h", "08/Mar/20\n(bloque 2h)"),
        ("2020_mar_divergencia_37h", "Mar 2020\n(37 h)"),
        ("2020_oct03_est8_9_adelantadas", "03/Oct/20\n(Est8–9)"),
        ("2021_mar14_bloque_compensatorio_2h", "14/Mar/21\n(bloque 2h)"),
        ("2021_mar_divergencia_44h", "Mar 2021\n(44 h)"),
        ("2021_oct_divergencia_42h", "Oct 2021\n(42 h)"),
    ]
    x = np.arange(len(div_tags))
    w = 0.36
    vals_asu_dt, vals_ef_dt = [], []
    for tag, _ in div_tags:
        sub = win[(win["referencia"] == "DINAC") & (win["ventana"] == tag) & (win["variable"] == "dtemp")].set_index("hipotesis")
        vals_asu_dt.append(float(sub.loc["H_Asuncion", "rmse_eval"]))
        vals_ef_dt.append(float(sub.loc["H_Efectiva", "rmse_eval"]))

    b1 = ax1a.bar(x - w / 2, vals_asu_dt, width=w, color=COLORS["H_Asuncion"], label="America/Asuncion")
    b2 = ax1a.bar(x + w / 2, vals_ef_dt, width=w, color=COLORS["H_Efectiva"], label="H_Efectiva")
    for bx, v in zip(b1, vals_asu_dt):
        ax1a.text(bx.get_x() + bx.get_width() / 2, v + 0.03, f"{v:.2f}", ha="center", va="bottom", fontsize=6.8)
    for bx, v in zip(b2, vals_ef_dt):
        ax1a.text(bx.get_x() + bx.get_width() / 2, v + 0.03, f"{v:.2f}", ha="center", va="bottom", fontsize=6.8)
    ax1a.set_xticks(x)
    ax1a.set_xticklabels([lbl for _, lbl in div_tags], fontsize=7.5)
    ax1a.set_ylabel("RMSE ΔT horaria vs. DINAC (°C/h)")
    ax1a.set_ylim(0, max(max(vals_asu_dt), max(vals_ef_dt)) * 1.24)
    ax1a.set_title("a) Ventanas de divergencia y bloques: RMSE en ΔT (1 h) vs. DINAC")
    ax1a.legend(loc="upper right", frameon=False)
    ax1a.grid(axis="y", alpha=0.25, linestyle=":")

    # Panel b: Ventanas 2019–2020 frente a ERA5 sp (anomalía de presión sin serrucho QFF/QNH)
    era_tags = [
        ("2019_oct_divergencia_69h", "Oct 2019\n(69 h div.)"),
        ("2020_mar08_bloque_compensatorio_2h", "08/Mar/2020\n(bloque 2 h)"),
        ("2020_mar_divergencia_37h", "Mar 2020\n(37 h div.)"),
        ("2020_oct03_est8_9_adelantadas", "03/Oct/2020\n(Est8–9 adel.)"),
    ]
    xe = np.arange(len(era_tags))
    vals_asu_ep, vals_ef_ep = [], []
    for tag, _ in era_tags:
        sub = win[(win["referencia"] == "ERA5") & (win["ventana"] == tag) & (win["variable"] == "pres")].set_index("hipotesis")
        vals_asu_ep.append(float(sub.loc["H_Asuncion", "rmse_eval"]))
        vals_ef_ep.append(float(sub.loc["H_Efectiva", "rmse_eval"]))

    be1 = ax1b.bar(xe - w / 2, vals_asu_ep, width=w, color=COLORS["H_Asuncion"], label="America/Asuncion")
    be2 = ax1b.bar(xe + w / 2, vals_ef_ep, width=w, color=COLORS["H_Efectiva"], label="H_Efectiva")
    for bx, v in zip(be1, vals_asu_ep):
        ax1b.text(bx.get_x() + bx.get_width() / 2, v + 0.015, f"{v:.2f}", ha="center", va="bottom", fontsize=7.5)
    for bx, v in zip(be2, vals_ef_ep):
        ax1b.text(bx.get_x() + bx.get_width() / 2, v + 0.015, f"{v:.2f}", ha="center", va="bottom", fontsize=7.5)
    ax1b.set_xticks(xe)
    ax1b.set_xticklabels([lbl for _, lbl in era_tags])
    ax1b.set_ylabel("RMSE anomalía de presión vs. ERA5 (hPa)")
    ax1b.set_ylim(0, max(vals_asu_ep) * 1.25)
    ax1b.set_title("b) Ventanas 2019–2020 vs. ERA5 sp: anomalía barométrica")
    ax1b.legend(loc="upper right", frameon=False)
    ax1b.grid(axis="y", alpha=0.25, linestyle=":")

    # Panel c: Serie de temperatura alineada en la divergencia de marzo 2021 (Estacion1 vs DINAC)
    s_d = ex[(ex["ventana"] == "otono_2021_divergencia") & (ex["st_num"] == 1)].copy()
    ax2.plot(s_d["utc_dt"], s_d["dinac_temp"], "-k", linewidth=2.0, label="DINAC (SGAS 86218, UTC)")
    ax2.plot(s_d["utc_dt"], s_d["temp_H_Efectiva"], "-o", color=COLORS["H_Efectiva"], markersize=3.5, linewidth=1.6, label="Estacion1 — H_Efectiva (retroceso real 29/03 20:00→19:05; sin pérdida)")
    ax2.plot(s_d["utc_dt"], s_d["temp_H_Asuncion"], "--", color=COLORS["H_Asuncion"], linewidth=1.5, label="Estacion1 — America/Asuncion (cambio oficial 28/03 03:00 UTC + hora descartada)")
    ax2.axvspan(pd.Timestamp("2021-03-28 03:00"), pd.Timestamp("2021-03-29 23:00"), color="#D55E00", alpha=0.10, label="44 h de divergencia (deriva RTC ~25 min sitúa DINAC entre +3h y +4h)")
    ax2.set_ylim(17.5, 31.8)
    ax2.set_ylabel("Temperatura (°C)")
    ax2.set_xlabel("Tiempo UTC")
    ax2.set_title("c) Serie horaria alineada en marzo de 2021 (Estacion1 vs. DINAC): efecto conjunto del cambio diferido y la deriva RTC")
    ax2.legend(loc="upper left", ncol=2, frameon=True, facecolor="white", framealpha=0.92, edgecolor="none", fontsize=7.5)
    ax2.grid(alpha=0.25, linestyle=":")
    ax2.xaxis.set_major_formatter(mdates.DateFormatter("%m-%d %H:%M"))

    fig.savefig(FIGURAS_DIR / "05_ventanas_divergencia_asuncion_vs_efectiva.pdf")
    plt.close(fig)


def main() -> None:
    FIGURAS_DIR.mkdir(parents=True, exist_ok=True)
    fig01_procedencia_dinac()
    fig02_metricas_globales_y_discriminacion()
    fig03_evolucion_mensual_y_deriva()
    fig04_foco_marzo_y_octubre_2020()
    fig05_ventanas_divergencia()
    print("5 figuras PDF generadas en:", FIGURAS_DIR)


if __name__ == "__main__":
    main()
