#!/usr/bin/env python3
"""Bloque 5 — Generacion de figuras (PDF vectorial + PNG 180 dpi), MANIFIESTO.json y SHA256SUMS.txt."""
from __future__ import annotations

import os
os.environ.setdefault("OMP_NUM_THREADS", "8")

from pathlib import Path
import hashlib
import json
import platform
import sys
from datetime import datetime, timezone

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.colors import LogNorm

OUT_BASE = Path("/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FISICA_ATMOSFERICA_H1")
TAB_DIR = OUT_BASE / "tablas"
FIG_DIR = OUT_BASE / "figuras"
CACHE_DIR = OUT_BASE / "cache"
FIG_DIR.mkdir(parents=True, exist_ok=True)

ASU_LAT, ASU_LON = -25.30, -57.63
DEV_START = pd.Timestamp("2019-04-01T00:00:00Z")
DEV_END = pd.Timestamp("2020-05-01T00:00:00Z")

plt.rcParams.update({
    "font.size": 9,
    "axes.titlesize": 10,
    "axes.labelsize": 9,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "legend.fontsize": 8,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def save_fig(fig, stem: str):
    fig.savefig(FIG_DIR / f"{stem}.pdf", bbox_inches="tight")
    fig.savefig(FIG_DIR / f"{stem}.png", dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"  Figura guardada: {stem}.pdf / .png")


def plot_fig01():
    grid = pd.read_parquet(CACHE_DIR / "firms_grid_025deg_2019_2020.parquet")
    f_d = pd.read_csv(TAB_DIR / "01_firms_diario_anillos_2019_2025.tsv", sep="\t", parse_dates=["date_utc"])
    g_d = pd.read_csv(TAB_DIR / "01_gfas_diario_anillos_2019_2020.tsv", sep="\t", parse_dates=["date_utc"])
    f_m = pd.read_csv(TAB_DIR / "01_firms_mensual_anillos_2019_2025.tsv", sep="\t")
    g_m = pd.read_csv(TAB_DIR / "01_gfas_mensual_anillos_2019_2020.tsv", sep="\t")

    fig = plt.figure(figsize=(13, 8.2), constrained_layout=True)
    gs = fig.add_gridspec(2, 2, height_ratios=[1.15, 1.0])

    # Panel A: Mapa espacial FIRMS 2019-2020
    ax0 = fig.add_subplot(gs[0, 0])
    sc = ax0.scatter(
        grid["lon"], grid["lat"], c=grid["frp_sum"], s=4, marker="s",
        cmap="inferno_r", norm=LogNorm(vmin=max(1.0, grid["frp_sum"].quantile(0.05)), vmax=grid["frp_sum"].quantile(0.995)),
        linewidths=0, rasterized=True,
    )
    plt.colorbar(sc, ax=ax0, label="FRP acumulada 2019–2020 (MW / celda 0,25°)")
    theta = np.linspace(0, 2 * np.pi, 200)
    for r_km, ls in [(100, ":"), (250, "--"), (500, "-."), (1000, "-")]:
        dlat = r_km / 111.32
        dlon = r_km / (111.32 * np.cos(np.radians(ASU_LAT)))
        ax0.plot(ASU_LON + dlon * np.cos(theta), ASU_LAT + dlat * np.sin(theta), color="#1F4E79", lw=0.9, ls=ls, alpha=0.85)
    ax0.plot(ASU_LON, ASU_LAT, marker="*", color="#00B4D8", mec="black", ms=9, zorder=5, label="Asunción")
    ax0.set_xlim(ASU_LON - 11.5, ASU_LON + 11.5)
    ax0.set_ylim(ASU_LAT - 10.5, ASU_LAT + 10.5)
    ax0.set_xlabel("Longitud (°)")
    ax0.set_ylabel("Latitud (°)")
    ax0.set_title("A. Distribución espacial FIRMS/VIIRS (2019–2020) y radios 100–1000 km")
    ax0.grid(alpha=0.2)

    # Panel B: Mensual FIRMS vs GFAS 2019-2020
    ax1 = fig.add_subplot(gs[0, 1])
    fm1920 = f_m[f_m["ym"].str.startswith(("2019-", "2020-"))].reset_index(drop=True)
    x = np.arange(len(fm1920))
    ax1.bar(x - 0.18, fm1920["firms_frp_r0_1000"] / 1e6, width=0.36, color="#D95F02", alpha=0.85, label="FIRMS FRP 0–1000 km (×10⁶ MW)")
    ax1_r = ax1.twinx()
    ax1_r.spines["top"].set_visible(False)
    ax1_r.bar(x + 0.18, g_m["gfas_pm2p5fire_tday_r0_1000"] / 1e3, width=0.36, color="#2B6CB0", alpha=0.75, label="GFAS PM₂,₅ 0–1000 km (×10³ t/mes)")
    ax1.axvspan(2.5, 15.5, color="#E2E8F0", alpha=0.45, zorder=0)
    ax1.axvline(15.5, color="#B91C1C", ls="--", lw=1.1)
    ax1.set_xticks(x[::2])
    ax1.set_xticklabels(fm1920["ym"].iloc[::2], rotation=40, ha="right")
    ax1.set_ylabel("FIRMS FRP mensual (×10⁶ MW)", color="#D95F02")
    ax1_r.set_ylabel("GFAS emisión PM₂,₅ (×10³ t/mes)", color="#2B6CB0")
    ax1.set_title("B. Estacionalidad mensual FIRMS vs. GFAS v1.2 (2019–2020; sombreado = 2A)")
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax1_r.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left", frameon=True)

    # Panel C: Series diarias 7d rolling 2019-2020
    ax2 = fig.add_subplot(gs[1, :])
    m = f_d[(f_d["date_utc"] >= "2019-01-01") & (f_d["date_utc"] <= "2020-12-31")].merge(g_d, on="date_utc", how="inner")
    f7 = m["firms_frp_r0_1000"].rolling(7, min_periods=1).mean() / 1e3
    g7 = m["gfas_pm2p5fire_tday_r0_1000"].rolling(7, min_periods=1).mean()
    ax2.plot(m["date_utc"], f7, color="#D95F02", lw=1.3, label="FIRMS FRP 0–1000 km (media móvil 7 d, ×10³ MW)")
    ax2_r = ax2.twinx()
    ax2_r.spines["top"].set_visible(False)
    ax2_r.plot(m["date_utc"], g7, color="#2B6CB0", lw=1.2, alpha=0.85, label="GFAS PM₂,₅ 0–1000 km (media móvil 7 d, t/día)")
    ax2.axvspan(DEV_START, DEV_END, color="#E2E8F0", alpha=0.35, zorder=0)
    ax2.axvline(DEV_END, color="#B91C1C", ls="--", lw=1.1, label="Sello prueba 2A (2020-05-01)")
    ax2.set_ylabel("FIRMS FRP (×10³ MW)", color="#D95F02")
    ax2_r.set_ylabel("GFAS emisión PM₂,₅ (t/día)", color="#2B6CB0")
    ax2.set_xlabel("Fecha (UTC)")
    ax2.set_title("C. Evolución diaria suavizada (7 d) de actividad ígnea regional: FIRMS/VIIRS vs. CAMS GFAS v1.2 (2019–2020)")
    ax2.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    ax2.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
    ax2.grid(alpha=0.2)
    l1, lb1 = ax2.get_legend_handles_labels()
    l2, lb2 = ax2_r.get_legend_handles_labels()
    ax2.legend(l1 + l2, lb1 + lb2, loc="upper left", ncol=3, frameon=True)

    save_fig(fig, "fig01_estacionalidad_firms_gfas")


def plot_fig02():
    dens = pd.read_parquet(CACHE_DIR / "hysplit_density_05deg_2019_2025.parquet")
    sec = pd.read_csv(TAB_DIR / "02_hysplit_sectores_alturas.tsv", sep="\t")
    prof = pd.read_csv(TAB_DIR / "02_hysplit_perfil_vertical_48h.tsv", sep="\t")

    fig = plt.figure(figsize=(13.5, 8.2), constrained_layout=True)
    gs = fig.add_gridspec(2, 3, height_ratios=[1.15, 1.0])

    # Fila superior: densidad espacial Jul-Oct (2019-2025) para 100, 500, 1000 m
    sub_dry = dens[dens["estacion_anio"] == "seco_quema_jul_oct"]
    vmax = sub_dry["n_pts"].quantile(0.995)
    for idx, h in enumerate([100.0, 500.0, 1000.0]):
        ax = fig.add_subplot(gs[0, idx])
        d_h = sub_dry[sub_dry["start_height_m"] == h]
        sc = ax.scatter(
            d_h["lon"], d_h["lat"], c=d_h["n_pts"], s=11, marker="s",
            cmap="viridis", norm=LogNorm(vmin=10, vmax=vmax), linewidths=0, rasterized=True,
        )
        ax.plot(ASU_LON, ASU_LAT, marker="*", color="#EF4444", mec="white", ms=9, zorder=5)
        ax.set_xlim(-70, -45)
        ax.set_ylim(-38, -12)
        ax.set_title(f"Corredor Jul–Oct · {int(h)} m AGL (2019–2025)")
        ax.set_xlabel("Longitud (°)")
        if idx == 0:
            ax.set_ylabel("Latitud (°)")
        ax.grid(alpha=0.2)
        if idx == 2:
            plt.colorbar(sc, ax=ax, label="Puntos horarios / celda 0,5°")

    # Inferior izq (2 cols): Sectores a -24 h (Jul-Oct vs Nov-Jun) por altura
    ax_s = fig.add_subplot(gs[1, :2])
    s24 = sec[(sec["periodo"] == "2019_2025") & (sec["edad"] == "-24h") & (sec["regimen_estacional"] == "seco_quema_jul_oct")]
    sectors = ["N", "NE", "E", "SE", "S", "SO", "O", "NO"]
    x = np.arange(len(sectors))
    colors = {100: "#0F766E", 500: "#2563EB", 1000: "#9333EA"}
    w = 0.26
    for i, h in enumerate([100, 500, 1000]):
        vals = [float(s24[(s24["start_height_m"] == h) & (s24["sector"] == s)]["pct"].iloc[0]) for s in sectors]
        ax_s.bar(x + (i - 1) * w, vals, width=w, color=colors[h], alpha=0.88, label=f"{h} m AGL")
    ax_s.set_xticks(x)
    ax_s.set_xticklabels(sectors)
    ax_s.set_ylabel("Frecuencia de procedencia a −24 h (%)")
    ax_s.set_xlabel("Sector direccional de origen respecto de Asunción")
    ax_s.set_title("Sectores de procedencia a −24 h en estación seca/de quema (Jul–Oct, 2019–2025)")
    ax_s.grid(axis="y", alpha=0.25)
    ax_s.legend(frameon=True)

    # Inferior der: Perfiles verticales medianos + IQR (2019-2025)
    ax_p = fig.add_subplot(gs[1, 2])
    p25 = prof[prof["periodo"] == "2019_2025"]
    for h in [100, 500, 1000]:
        sh = p25[p25["start_height_m"] == float(h)].sort_values("age_h")
        ax_p.plot(sh["age_h"], sh["p50"], color=colors[h], lw=1.8, label=f"{h} m AGL (P50)")
        ax_p.fill_between(sh["age_h"], sh["p25"], sh["p75"], color=colors[h], alpha=0.16)
    ax_p.set_xlabel("Antigüedad de retrotrayectoria (h)")
    ax_p.set_ylabel("Altura sobre el terreno (m AGL)")
    ax_p.set_title("Evolución vertical 0 a −48 h (P50 e IQR, 2019–2025)")
    ax_p.grid(alpha=0.25)
    ax_p.legend(loc="upper left", frameon=True)

    save_fig(fig, "fig02_regimenes_hysplit_alturas")


def plot_fig03():
    corr = pd.read_csv(TAB_DIR / "04_acoplamiento_spearman_desarrollo.tsv", sep="\t")
    sec_pm = pd.read_csv(TAB_DIR / "04_pm25_por_sector_hysplit_desarrollo.tsv", sep="\t")

    fig = plt.figure(figsize=(13.5, 8.2), constrained_layout=True)
    gs = fig.add_gridspec(2, 2, width_ratios=[1.25, 1.0])

    # Panel A: Barras Spearman (anomalias horarias y promedios diarios) para nucleo_urbano_9 y Cerrito
    ax0 = fig.add_subplot(gs[:, 0])
    sel_vars = [
        ("firms_frp24h_r0_100", "FIRMS FRP 24h (0–100 km)"),
        ("firms_frp24h_r100_250", "FIRMS FRP 24h (100–250 km)"),
        ("firms_frp24h_r250_500", "FIRMS FRP 24h (250–500 km)"),
        ("firms_frp24h_r500_1000", "FIRMS FRP 24h (500–1000 km)"),
        ("gfas_pm2p5fire_tday_r0_1000", "GFAS PM₂,₅ diario (0–1000 km)"),
        ("h100_c24_wfrp_r100", "HYSPLIT 100 m × FIRMS (causal)"),
        ("h500_c24_wfrp_r100", "HYSPLIT 500 m × FIRMS (causal)"),
        ("h1000_c24_wfrp_r100", "HYSPLIT 1000 m × FIRMS (causal)"),
        ("h500_pm12_wfrp_r100", "HYSPLIT 500 m × FIRMS (±12 h)"),
        ("era5_blh_m", "ERA5 BLH (m)"),
        ("era5_wspd_ms", "ERA5 viento 10 m (m/s)"),
        ("dinac_wspd_ms", "DINAC viento (m/s)"),
        ("hum_urbano9", "FIUNA HR mediana (%)"),
        ("dinac_prcp_24h_mm", "DINAC precipitación 24 h (mm)"),
    ]
    y = np.arange(len(sel_vars))
    u9_a, cer_a, u9_d = [], [], []
    for v, _ in sel_vars:
        ru = corr[(corr["grupo_pm25"] == "nucleo_urbano_9") & (corr["variable"] == v)]
        rc = corr[(corr["grupo_pm25"] == "Cerrito") & (corr["variable"] == v)]
        u9_a.append(float(ru["spearman_anomalia"].iloc[0]) if len(ru) and pd.notna(ru["spearman_anomalia"].iloc[0]) else np.nan)
        cer_a.append(float(rc["spearman_anomalia"].iloc[0]) if len(rc) and pd.notna(rc["spearman_anomalia"].iloc[0]) else np.nan)
        u9_d.append(float(ru["spearman_diario"].iloc[0]) if len(ru) and pd.notna(ru["spearman_diario"].iloc[0]) else np.nan)

    h_bar = 0.27
    ax0.barh(y - h_bar, u9_a, height=h_bar, color="#1D4ED8", alpha=0.88, label="Urbano-9 · anomalía horaria")
    ax0.barh(y, cer_a, height=h_bar, color="#0D9488", alpha=0.88, label="Cerrito · anomalía horaria")
    ax0.barh(y + h_bar, u9_d, height=h_bar, color="#D97706", alpha=0.85, label="Urbano-9 · promedio diario")
    ax0.axvline(0, color="black", lw=0.8)
    ax0.set_yticks(y)
    ax0.set_yticklabels([lbl for _, lbl in sel_vars])
    ax0.invert_yaxis()
    ax0.set_xlabel("Correlación de Spearman (ρ) en desarrollo_completo (2019-04 a 2020-04)")
    ax0.set_title("A. Asociaciones descriptivas PM₂,₅ vs. forzantes físicos")
    ax0.grid(axis="x", alpha=0.25)
    ax0.legend(loc="lower right", frameon=True)

    # Panel B: PM2.5 por sector HYSPLIT 500 m (-24 h)
    ax1 = fig.add_subplot(gs[0, 1])
    sectors = ["N", "NE", "E", "SE", "S", "SO", "O", "NO"]
    xs = np.arange(len(sectors))
    for grp, offset, col, lbl in [("nucleo_urbano_9", -0.18, "#1D4ED8", "Urbano-9 (P50 / P90)"),
                                  ("Cerrito", 0.18, "#0D9488", "Cerrito (P50 / P90)")]:
        sub = sec_pm[(sec_pm["grupo_pm25"] == grp) & (sec_pm["start_height_m"] == 500)]
        p50 = [float(sub[sub["sector_24h"] == s]["pm25_p50"].iloc[0]) for s in sectors]
        p90 = [float(sub[sub["sector_24h"] == s]["pm25_p90"].iloc[0]) for s in sectors]
        ax1.bar(xs + offset, p50, width=0.34, color=col, alpha=0.85, label=lbl)
        ax1.plot(xs + offset, p90, marker="o", ms=4, ls="--", lw=1.0, color=col)
    ax1.set_xticks(xs)
    ax1.set_xticklabels(sectors)
    ax1.set_ylabel("PM₂,₅ horario (µg m⁻³)")
    ax1.set_xlabel("Sector de procedencia HYSPLIT 500 m a −24 h")
    ax1.set_title("B. Mediana (barras) y P90 (puntos) de PM₂,₅ por sector de origen")
    ax1.grid(axis="y", alpha=0.25)
    ax1.legend(frameon=True)

    # Panel C: Spearman anomalias por banda de antiguedad y altura
    ax2 = fig.add_subplot(gs[1, 1])
    bands = [("0_12h", "0–12 h"), ("12_24h", "12–24 h"), ("24_48h", "24–48 h")]
    xb = np.arange(len(bands))
    cols_h = {100: "#0F766E", 500: "#2563EB", 1000: "#9333EA"}
    for i, h in enumerate([100, 500, 1000]):
        vals = []
        for bcode, _ in bands:
            r = corr[(corr["grupo_pm25"] == "nucleo_urbano_9") & (corr["variable"] == f"h{h}_c24_frp_r100_{bcode}")]
            vals.append(float(r["spearman_anomalia"].iloc[0]))
        ax2.bar(xb + (i - 1) * 0.25, vals, width=0.24, color=cols_h[h], alpha=0.88, label=f"{h} m AGL")
    ax2.set_xticks(xb)
    ax2.set_xticklabels([b[1] for b in bands])
    ax2.set_ylabel("Spearman ρ (anomalía horaria Urbano-9)")
    ax2.set_xlabel("Antigüedad de la retrotrayectoria HYSPLIT")
    ax2.set_title("C. Sensibilidad por altura y antigüedad de ruta (HYSPLIT × FIRMS causal)")
    ax2.grid(axis="y", alpha=0.25)
    ax2.legend(frameon=True)

    save_fig(fig, "fig03_acoplamiento_pm25_fisica_desarrollo")


def plot_fig04():
    df = pd.read_parquet(CACHE_DIR / "master_desarrollo_completo_hourly.parquet")
    df["datetime_utc"] = pd.to_datetime(df["datetime_utc"], utc=True)
    assert df["datetime_utc"].max() < DEV_END

    eps = pd.read_csv(TAB_DIR / "04_fichas_episodios_E01_E10_desarrollo.tsv", sep="\t")
    sub = df.dropna(subset=["pm25_urbano9", "era5_blh_m", "era5_wspd_ms", "h500_c24_wfrp_r100"]).copy()
    sub["vent_idx"] = sub["era5_blh_m"] * sub["era5_wspd_ms"]
    p75_fire = float(sub["h500_c24_wfrp_r100"].quantile(0.75))
    p25_vent = float(sub["vent_idx"].quantile(0.25))

    fig = plt.figure(figsize=(13.5, 9.0), constrained_layout=True)
    gs = fig.add_gridspec(2, 2, height_ratios=[1.05, 1.0])

    # Panel A: Cuadrantes fuego-ruta vs ventilacion
    ax0 = fig.add_subplot(gs[0, 0])
    x_f = np.log10(1.0 + sub["h500_c24_wfrp_r100"].to_numpy())
    y_v = np.log10(1.0 + sub["vent_idx"].to_numpy())
    c_pm = np.clip(sub["pm25_urbano9"].to_numpy(), 0, 60)
    sc = ax0.scatter(x_f, y_v, c=c_pm, s=4, alpha=0.45, cmap="magma_r", linewidths=0, rasterized=True)
    plt.colorbar(sc, ax=ax0, label="PM₂,₅ Urbano-9 (µg m⁻³, truncado a 60)")
    ax0.axvline(np.log10(1.0 + p75_fire), color="#DC2626", ls="--", lw=1.1, label="P75 fuego–ruta")
    ax0.axhline(np.log10(1.0 + p25_vent), color="#2563EB", ls="--", lw=1.1, label="P25 ventilación")
    ax0.set_xlabel("log₁₀(1 + Exposición HYSPLIT 500 m × FIRMS causal)")
    ax0.set_ylabel("log₁₀(1 + Índice ventilación BLH × v₁₀ [m² s⁻¹])")
    ax0.set_title("A. Cuadrantes físicos en desarrollo_completo (Urbano-9)")
    ax0.grid(alpha=0.2)
    ax0.legend(loc="lower right", frameon=True)

    # Seleccionar 3 episodios contrastantes dentro de E01-E10:
    # 1) E02 (ago 2019, humo regional intenso), 2) E01 (jul 2019, mezcla/invierno), 3) E06 (oct-nov 2019, contraste lluvia/fuego)
    chosen = [
        ("E02", "B. Episodio E02 (2019-08-19 a 08-29): humo regional intenso"),
        ("E01", "C. Episodio E01 (2019-07-19 a 07-26): episodio invernal"),
        ("E06", "D. Episodio E06 (2019-10-30 a 11-06): contraste primaveral / lluvia"),
    ]
    positions = [(0, 1), (1, 0), (1, 1)]
    for (eid, title), (r_i, c_i) in zip(chosen, positions):
        ax = fig.add_subplot(gs[r_i, c_i])
        erow = eps[eps["episodio"] == eid].iloc[0]
        t0 = pd.Timestamp(erow["inicio_utc"], tz="UTC")
        t1 = pd.Timestamp(erow["fin_exclusivo_utc"], tz="UTC")
        se = df[(df["datetime_utc"] >= t0) & (df["datetime_utc"] < t1)]
        ax.plot(se["datetime_utc"], se["pm25_urbano9"], color="#1D4ED8", lw=1.5, label="PM₂,₅ Urbano-9 (µg m⁻³)")
        ax.plot(se["datetime_utc"], se["pm25_cerrito"], color="#0D9488", lw=1.1, alpha=0.85, label="PM₂,₅ Cerrito (µg m⁻³)")
        ax_r = ax.twinx()
        ax_r.spines["top"].set_visible(False)
        ax_r.fill_between(se["datetime_utc"], 0, se["era5_blh_m"] / 1000.0, color="#CBD5E1", alpha=0.45, label="ERA5 BLH (km)")
        ax_r.plot(se["datetime_utc"], np.log10(1.0 + se["h500_c24_wfrp_r100"]), color="#DC2626", lw=1.1, ls=":", label="log₁₀(1+wFRP 500 m)")
        ax.set_ylabel("PM₂,₅ (µg m⁻³)", color="#1D4ED8")
        ax_r.set_ylabel("BLH (km) / log₁₀(1+wFRP)", color="#475569")
        ax.set_title(title)
        ax.xaxis.set_major_locator(mdates.DayLocator(interval=2))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%m-%d"))
        ax.grid(alpha=0.2)
        if eid == "E02":
            l1, lb1 = ax.get_legend_handles_labels()
            l2, lb2 = ax_r.get_legend_handles_labels()
            ax.legend(l1 + l2, lb1 + lb2, loc="upper left", fontsize=7.5, frameon=True)

    save_fig(fig, "fig04_regimenes_y_episodios_desarrollo")


def write_manifest_and_hashes():
    manifest = {
        "nombre": "FISICA_ATMOSFERICA_H1",
        "fecha_generacion_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "host": platform.node(),
        "python": sys.version.split()[0],
        "sello_prueba_2A": {
            "desarrollo_completo_inicio_utc": "2019-04-01T00:00:00Z",
            "desarrollo_completo_fin_exclusivo_utc": "2020-05-01T00:00:00Z",
            "asercion_verificada": "max(inicio_utc) < 2020-05-01T00:00:00Z y max(fin_utc) <= 2020-05-01T00:00:00Z; total cubre_6 = 96423 (nucleo_10 = 93523, Estacion1 = 2900)",
            "episodios_incluidos": ["E01", "E02", "E03", "E04", "E05", "E06", "E07", "E08", "E09", "E10"],
            "episodios_excluidos_prueba_principal": ["E11", "E12", "E13", "E14", "E15"],
        },
        "restricciones_cumplidas": {
            "pyrotrack_usado": False,
            "modelos_ml_usados": False,
            "prueba_principal_o_2021_leidos": False,
            "omp_num_threads": os.environ.get("OMP_NUM_THREADS", "8"),
        },
        "insumos": {
            "firms": "/home/dbaez/pm25_ml_experiment/03_data_curated/firms_viirs_snpp_curated.parquet",
            "gfas_dir": "/home/dbaez/pm25_ml_experiment/01_data_raw/fire_external/gfas/{2019,2020}/",
            "hysplit": "/home/dbaez/pm25_ml_experiment/03_data_curated/hysplit_asu_48h.parquet",
            "era5_blh": "/home/dbaez/pm25_ml_experiment/03_data_curated/era5_blh_asu_hourly.parquet",
            "era5_surface_dir": "/home/dbaez/tesis/data/era5/raw/surface/",
            "dinac_meteostat": "/home/dbaez/pm25_ml_experiment/03_data_curated/dinac_meteostat_asu_hourly.parquet",
            "fiuna_intermedio_D": "/home/dbaez/pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_intermedio_propio_v1/D/",
            "episodios_tsv": "/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/GFAS/OPENCODE/tablas/episodios_e01_e15.tsv",
        },
    }
    with open(OUT_BASE / "MANIFIESTO.json", "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    # Calcular SHA256SUMS.txt sobre scripts, tablas, figuras, INFORME.md (si existe) y MANIFIESTO.json
    lines = []
    for p in sorted(OUT_BASE.rglob("*")):
        if p.is_file() and p.name != "SHA256SUMS.txt" and "cache" not in p.parts:
            h = hashlib.sha256(p.read_bytes()).hexdigest()
            rel = p.relative_to(OUT_BASE)
            lines.append(f"{h}  {rel}")
    (OUT_BASE / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"  MANIFIESTO.json y SHA256SUMS.txt generados ({len(lines)} archivos).")


if __name__ == "__main__":
    print("[Bloque 5] Generando figuras...")
    plot_fig01()
    plot_fig02()
    plot_fig03()
    plot_fig04()
    write_manifest_and_hashes()
    print("Bloque 5 COMPLETADO.")
