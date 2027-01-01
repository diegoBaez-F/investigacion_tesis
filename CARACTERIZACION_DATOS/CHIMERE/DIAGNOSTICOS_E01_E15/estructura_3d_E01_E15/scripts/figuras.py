#!/usr/bin/env python3
"""Cuadros cada 3 h, animaciones MP4 y figuras resumen por episodio (E01–E15).

uso: figuras.py EPISODIO [prueba]
Escalas fijas comunes a E01–E15; alturas sobre el terreno y hora civil America/Asuncion.
"""
import datetime as dt
import glob
import multiprocessing as mp
import os
import subprocess
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.collections import LineCollection
from matplotlib.colors import BoundaryNorm, LinearSegmentedColormap
from matplotlib.ticker import MultipleLocator
import numpy as np
import shapefile

sys.path.insert(0, str(Path(__file__).parent))
from eventos import cargar, frentes, JA, IA, TZ, a_local

D = Path(__file__).resolve().parents[1]
MG = "/usr/share/magics/10m/"
AZ = ["#ffffff", "#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e", "#081f42"]
SEQ = LinearSegmentedColormap.from_list("az", AZ)
DIV = LinearSegmentedColormap.from_list("div", ["#0e3d7e", "#338ced", "#b6d5f8", "#efefef", "#f7c1bd", "#e0463f", "#7d1512"])
L_PM = [0, 2.5, 5, 7.5, 10, 15, 25, 50, 100, 250, 500]
L_W = [-1, -.5, -.2, -.1, -.05, -.02, .02, .05, .1, .2, .5, 1]
L_INV = {
    "Base (m)": [0, 25, 50, 100, 150, 200, 300, 400, 500],
    "Espesor (m)": [0, 50, 100, 200, 300, 400, 600, 800, 1000],
    "Intensidad (°C)": [0, .5, 1, 2, 3, 4, 6, 8, 10],
}
SIN_PM = {"E03": "Sin PM2,5 de E03 para esta hora"}
SIN_PM_DEF = "Sin PM2,5 guardada para esta hora"
N_PM, N_W = BoundaryNorm(L_PM, 256, extend="max"), BoundaryNorm(L_W, 256, extend="both")
SEQ.set_bad("#d9d9d9")
SEQ_INV = LinearSegmentedColormap.from_list("inv", AZ[1:])
SEQ_INV.set_bad("#d9d9d9")
TIN, GR = "#222222", "#6b6b6b"
plt.rcParams.update({
    "font.size": 9, "axes.edgecolor": "#999999", "axes.linewidth": .6,
    "text.color": TIN, "axes.labelcolor": TIN, "xtick.color": GR, "ytick.color": GR, "axes.titlesize": 10
})
G = {}


def lineas():
    out = []
    for n in ("ne_10m_admin_0_boundary_lines_land", "ne_10m_land"):
        r = shapefile.Reader(MG + n + ".shp")
        for s in (r.shape(i) for i in range(len(r))):
            if s.shapeType == 0 or s.bbox[2] < -70 or s.bbox[0] > -47 or s.bbox[3] < -33 or s.bbox[1] > -14:
                continue
            p = np.array(s.points)
            c = list(s.parts) + [len(p)]
            for a, b in zip(c[:-1], c[1:]):
                q = p[a:b]
                m = (q[:, 0] > -70) & (q[:, 0] < -47) & (q[:, 1] > -33) & (q[:, 1] < -14)
                for i, j in zip(*[np.where(np.diff(np.r_[0, m, 0]) == v)[0] for v in (1, -1)]):
                    if j - i > 1:
                        out.append(q[i:j])
    return out


def hora(t):
    tl = a_local(t)
    off = abs(int(tl.utcoffset().total_seconds() // 3600))
    return f"{tl:%d/%m/%Y %H:%M} hora local (UTC−{off})"


def mapa(ax, tit):
    ax.add_collection(LineCollection(G["lin"], colors="#444444", linewidths=.6, zorder=3))
    ax.plot(G["lon"][JA, IA], G["lat"][JA, IA], "o", ms=5, mfc="#f5c400", mec="black", mew=.8, zorder=6)
    ax.set(xlim=(-68.6, -48.3), ylim=(-31.3, -15.2))
    ax.set_title(tit, loc="left")
    ax.set_aspect(1 / np.cos(np.radians(23.5)))
    ax.xaxis.set_major_formatter(lambda v, _: f"{abs(v):.0f}° O")
    ax.yaxis.set_major_formatter(lambda v, _: f"{abs(v):.0f}° S")
    ax.set_xticks(range(-67, -47, 4))
    ax.set_yticks(range(-30, -15, 3))


def barra(fig, m, ax, lab, lev, **k):
    c = fig.colorbar(m, ax=ax, ticks=lev, **k)
    c.set_label(lab)
    c.ax.yaxis.set_major_formatter(lambda v, _: f"{v:g}".replace(".", ",").replace("-", "−"))
    c.outline.set_linewidth(.4)
    return c


def cuadro_mapas(i):
    t = G["t3"][i]
    fig, axs = plt.subplots(2, 2, figsize=(12.8, 10.4), layout="constrained")
    niveles_tit = (
        "Superficie (PM2,5 de la primera capa, viento a 10 m)",
        "500 m sobre el terreno",
        "1,5 km sobre el terreno",
        "3 km sobre el terreno",
    )
    txt_sin = SIN_PM.get(G["ep"], SIN_PM_DEF)
    for k, (ax, n) in enumerate(zip(axs.flat, niveles_tit)):
        pm = G["m_pm"][i, k]
        mapa(ax, n)
        m = ax.pcolormesh(G["lon"], G["lat"], np.ma.masked_invalid(pm), cmap=SEQ, norm=N_PM, rasterized=True)
        s = (slice(5, None, 11),) * 2
        q = ax.quiver(G["lon"][s], G["lat"][s], G["m_u"][i, k][s], G["m_v"][i, k][s], scale=330, width=.0019, color="#111111", zorder=4)
        ax.quiverkey(q, .88, 1.03, 10, "10 m/s", labelpos="E", fontproperties={"size": 8})
        if np.isnan(pm).all():
            ax.text(.5, .5, txt_sin, transform=ax.transAxes, ha="center", bbox=dict(fc="white", ec="none"), zorder=7)
    barra(fig, m, axs, "PM2,5 (µg/m³)", L_PM, extend="max", shrink=.7, aspect=35)
    fig.suptitle(f"{G['ep']} · {hora(t)}", fontsize=13)
    fig.savefig(G["tmp"] / f"mapas_{i:03d}.png", dpi=100)
    plt.close(fig)


def bordes(x):
    return np.concatenate([[1.5 * x[0] - .5 * x[1]], .5 * (x[1:] + x[:-1]), [1.5 * x[-1] - .5 * x[-2]]])


def cuadro_cortes(i):
    t = G["t3"][i]
    fig, axs = plt.subplots(3, 2, figsize=(14.4, 9.6), layout="constrained", height_ratios=[5, 5, 1.1], sharex="col")
    txt_sin = SIN_PM.get(G["ep"], SIN_PM_DEF)
    cortes_cfg = (
        ("ns", G["yl"], "v", "Corte norte–sur por Asunción", G["lat"][JA, IA]),
        ("eo", G["xl"], "u", "Corte este–oeste por Asunción", G["lon"][JA, IA]),
    )
    for c, (s, x, comp, tit, x0) in enumerate(cortes_cfg):
        g = lambda n: G[f"{s}_{n}"][i]
        ok = np.isfinite(g("z")[0])
        X = x[ok]
        z = g("z")[:, ok] / 1e3
        zi = g("zi")[:, ok] / 1e3
        XX = np.broadcast_to(X, z.shape)
        XB = bordes(X)
        ZB = np.array([bordes(r) for r in zi])
        for f in (0, 1):
            ax = axs[f, c]
            if f == 0:
                mp_ = ax.pcolormesh(np.broadcast_to(XB, ZB.shape), ZB, np.ma.masked_invalid(g("pm")[:, ok]), cmap=SEQ, norm=N_PM, rasterized=True)
                zz = np.arange(.25, 5, .5)
                xs = np.arange(4, X.size, 9)
                uu = np.array([np.interp(zz, z[:, j], g(comp)[:, ok][:, j]) for j in xs]).T
                q = ax.quiver(X[xs], zz, uu, np.zeros_like(uu), scale=260, width=.0019, color="#111111", zorder=4)
                ax.quiverkey(q, .87, 1.035, 10, "10 m/s", labelpos="E", fontproperties={"size": 8})
                if np.isnan(g("pm")[:, ok]).all():
                    ax.text(.5, .5, txt_sin, transform=ax.transAxes, ha="center", bbox=dict(fc="white", ec="none"), zorder=7)
                ax.set_title(tit + ": PM2,5, viento en el plano y θ", loc="left")
            else:
                mw = ax.pcolormesh(XX, z, g("w")[:, ok], cmap=DIV, norm=N_W, shading="nearest", rasterized=True)
                ax.set_title("Velocidad vertical y θ", loc="left")
            cs = ax.contour(XX, z, g("th")[:, ok], levels=np.arange(273, 361, 3), colors="#7a4a00", linewidths=.7)
            ax.clabel(cs, cs.levels[::2], fmt="%d", fontsize=7)
            ax.contour(XX, z, g("v")[:, ok], levels=[0], colors="#c2187a", linewidths=1.6)
            ax.axvline(x0, color="black", lw=.8, ls=":")
            ax.set_ylim(0, 5)
            if c == 0:
                ax.set_ylabel("Altura sobre el terreno (km)")
        ax = axs[2, c]
        ax.fill_between(X, 0, G[f"{s}_hgt"][ok] / 1e3, color="#a8a29a", lw=0)
        ax.axvline(x0, color="black", lw=.8, ls=":")
        ax.set_ylim(0, 5 if c else 1)
        ax.set_xlim(X[0], X[-1])
        if c == 0:
            ax.set_ylabel("Terreno (km)")
        ax.xaxis.set_major_locator(MultipleLocator(2))
        ax.xaxis.set_major_formatter(lambda v, _, c=c: f"{abs(v):.0f}° {'O' if c else 'S'}")
        ax.text(x0, ax.get_ylim()[1] * .97, " Asunción", va="top", fontsize=8)
    barra(fig, mp_, axs[0], "PM2,5 (µg/m³)", L_PM, extend="max", aspect=25)
    barra(fig, mw, axs[1], "Velocidad vertical (m/s)", L_W, extend="both", aspect=25)
    fig.suptitle(f"{G['ep']} · {hora(t)}", fontsize=13)
    fig.supxlabel("Marrón: temperatura potencial (K, cada 3 K). Magenta: límite entre viento de componente norte y sur. Flechas: solo la componente horizontal en el plano.", fontsize=8.5, color=GR)
    fig.savefig(G["tmp"] / f"cortes_{i:03d}.png", dpi=100)
    plt.close(fig)


def cuadro_inv(i):
    t = G["t3"][i]
    h = 3 * i
    fig, axs = plt.subplots(1, 3, figsize=(16, 4.9), layout="constrained")
    F = G["F"][max(0, h - 2):h + 1].any(0)
    for k, (ax, (n, lev)) in enumerate(zip(axs, L_INV.items())):
        x = np.ma.masked_where(G["inv"][h, 2] <= 0, G["inv"][h, k])
        mapa(ax, n)
        m = ax.pcolormesh(G["lon"], G["lat"], x, cmap=SEQ_INV, norm=BoundaryNorm(lev, 256, extend="neither" if k == 0 else "max"), rasterized=True)
        ax.scatter(G["lon"][F], G["lat"][F], s=3, c="#c2187a", lw=0, zorder=5)
        barra(fig, m, ax, n, lev, shrink=.8)
    fig.suptitle(f"{G['ep']} · {hora(t)} · capa de inversión más intensa con base bajo 500 m", fontsize=13)
    fig.supxlabel("Gris: sin inversión. Magenta: celdas donde el criterio de frente del sur se inicia en esta hora o en las dos anteriores.", fontsize=8.5, color=GR)
    fig.savefig(G["tmp"] / f"inversiones_{i:03d}.png", dpi=100)
    plt.close(fig)


def resumen_frentes(_):
    F = G["F"]
    tl = [a_local(x) for x in G["t"]]
    dia_key = np.array([x.strftime("%Y-%m-%d") for x in tl])
    dia_lbl = {x.strftime("%Y-%m-%d"): x.strftime("%d/%m") for x in tl}
    dd = [q for q in dict.fromkeys(dia_key) if F[dia_key == q].any()]
    lev = np.arange(0, 25, 3)
    if not dd:
        fig, ax = plt.subplots(1, 1, figsize=(5.2, 4.4), layout="constrained")
        mapa(ax, "0 % del dominio")
        ax.text(.5, .5, "Ninguna celda cumple el criterio de frente del sur", transform=ax.transAxes, ha="center", bbox=dict(fc="white", ec="none"), zorder=7)
        fig.suptitle(f"{G['ep']} · Celdas que cumplen el criterio de frente del sur, por día local", fontsize=13)
        fig.savefig(G["sal"] / "frentes_por_dia.png", dpi=130)
        plt.close(fig)
        return
    if len(dd) <= 12:
        nrows = 2 if len(dd) > 1 else 1
        ncols = -(-len(dd) // nrows)
    else:
        ncols = 6
        nrows = -(-len(dd) // ncols)
    fig, axs = plt.subplots(nrows, ncols, figsize=(3.7 * ncols + 1, 3.8 * nrows), layout="constrained", squeeze=False)
    for a in axs.flat[len(dd):]:
        a.axis("off")
    for ax, q in zip(axs.flat, dd):
        m = dia_key == q
        hh = np.array([tl[idx].hour for idx in np.where(m)[0]])
        f = F[m]
        mapa(ax, f"{dia_lbl[q]} · {100 * f.any(0).mean():.0f} % del dominio")
        x = np.ma.masked_where(~f.any(0), hh[f.argmax(0)] + .5)
        p = ax.pcolormesh(G["lon"], G["lat"], x, cmap=SEQ_INV, norm=BoundaryNorm(lev, 256), rasterized=True)
    barra(fig, p, axs, "Hora local del cambio de viento", lev, shrink=.7)
    fig.suptitle(f"{G['ep']} · Celdas que cumplen el criterio de frente del sur, por día local", fontsize=13)
    fig.savefig(G["sal"] / "frentes_por_dia.png", dpi=130)
    plt.close(fig)


def resumen_asu(_):
    tl = [a_local(x) for x in G["t"]]
    offs = sorted({abs(int(x.utcoffset().total_seconds() // 3600)) for x in tl}, reverse=True)
    huso_txt = " / ".join(f"UTC−{o}" for o in offs)
    tnum = mdates.date2num(tl)
    z = G["asu_z"] / 1e3
    TT = np.broadcast_to(tnum[:, None], z.shape)
    fig, axs = plt.subplots(4, 1, figsize=(14, 12), layout="constrained", sharex=True, height_ratios=[3, 3, 1.3, 1.3])
    zi = G["asu_zi"] / 1e3
    tb = bordes(tnum)
    ZB = np.array([bordes(c) for c in zi.T])
    m = axs[0].pcolormesh(np.broadcast_to(tb, ZB.shape), ZB, np.ma.masked_invalid(G["asu_pm"].T), cmap=SEQ, norm=N_PM, rasterized=True)
    axs[0].set_title("PM2,5 y temperatura potencial (K)", loc="left")
    barra(fig, m, axs[0], "µg/m³", L_PM, extend="max")
    c = axs[0].contour(TT, z, G["asu_th"], levels=np.arange(273, 361, 3), colors="#7a4a00", linewidths=.7)
    axs[0].clabel(c, fmt="%d", fontsize=7)
    axs[0].set_ylim(0, 5)
    lt = np.arange(0, 41, 4)
    z2 = np.c_[np.full(len(tl), .002), z]
    T2 = np.c_[G["t2"][:, JA, IA], G["asu_T"]]
    m = axs[1].contourf(np.broadcast_to(TT[:, :1], z2.shape), z2, T2 - 273.15, levels=lt, cmap=SEQ_INV, extend="both")
    axs[1].set_title("Temperatura; en naranja, espesor de la inversión más intensa", loc="left")
    barra(fig, m, axs[1], "°C", lt)
    I = G["inv"][:, :, JA, IA]
    k = I[:, 2] > 0
    axs[1].vlines(tnum[k], I[k, 0] / 1e3, (I[k, 0] + I[k, 1]) / 1e3, color="#eb6834", lw=2.2)
    axs[1].set_ylim(0, 1.5)
    axs[1].yaxis.set_major_formatter(lambda v, _: f"{v:.1f}".replace(".", ","))
    ws = np.hypot(G["u10"], G["v10"])[:, JA, IA]
    axs[2].plot(tnum, ws, color="#2370cd", lw=1.6)
    axs[2].axhline(1.5, color=GR, lw=.8, ls="--")
    axs[2].set_title("Viento a 10 m (m/s); línea discontinua: umbral de calma", loc="left")
    axs[2].set_ylim(0)
    axs[3].plot(tnum, G["v10"][:, JA, IA], color="#2370cd", lw=1.6)
    axs[3].axhline(0, color=GR, lw=.8)
    axs[3].set_title("Componente meridional a 10 m (m/s); positiva: viento del sur", loc="left")
    for a in axs[:2]:
        a.set_ylabel("Altura sobre\nel terreno (km)")
    step = 2 if (len(tl) / 24.0) > 20 else 1
    axs[3].xaxis.set_major_locator(mdates.DayLocator(interval=step, tz=TZ))
    if step > 1:
        axs[3].xaxis.set_minor_locator(mdates.DayLocator(interval=1, tz=TZ))
    axs[3].xaxis.set_major_formatter(mdates.DateFormatter("%d/%m", tz=TZ))
    axs[3].set_xlabel(f"Hora local ({huso_txt}); las marcas indican las 00:00")
    axs[3].set_xlim(tnum[0], tnum[-1])
    fig.suptitle(f"{G['ep']} · Asunción", fontsize=13)
    fig.savefig(G["sal"] / "asuncion_tiempo_altura.png", dpi=120)
    plt.close(fig)


def hacer(a):
    globals()[a[0]](a[1])


def render_episodio(ep, prueba=False, lin_cache=None):
    G.clear()
    campos = (
        ["t", "u10", "v10", "t2", "psfc", "inv", "t3", "m_pm", "m_u", "m_v",
         "asu_z", "asu_T", "asu_th", "asu_pm", "asu_zi"]
        + [f"{s}_{n}" for s in ("ns", "eo") for n in ("z", "th", "u", "v", "w", "pm", "zi")]
    )
    G.update(cargar(ep, campos))
    with np.load(sorted(glob.glob(f"{D}/datos/{ep}_*.npz"))[0]) as d0:
        for n in ("lat", "lon", "yl", "xl", "ns_hgt", "eo_hgt"):
            G[n] = d0[n]
    for n in ("t", "t3"):
        G[n] = np.array([dt.datetime.strptime(x, "%Y%m%d%H") for x in G[n]])
    G["F"] = frentes(G["v10"], G["psfc"], G["t2"])[0]
    G["ep"] = ep
    G["lin"] = lin_cache if lin_cache is not None else lineas()
    G["sal"] = D / "salidas" / ep
    G["tmp"] = D / "salidas" / ep / "cuadros"
    G["tmp"].mkdir(parents=True, exist_ok=True)
    n = len(G["t3"])
    I = [0, min(21, n - 1), n - 1] if prueba else range(n)
    T = [("resumen_frentes", 0), ("resumen_asu", 0)] + [(k, i) for i in I for k in ("cuadro_mapas", "cuadro_cortes", "cuadro_inv")]
    nproc = min(int(os.environ.get("PROCESOS_FIG", "32")), len(T))
    with mp.get_context("fork").Pool(nproc) as p:
        list(p.imap_unordered(hacer, T, chunksize=2))
    if not prueba:
        P = [
            subprocess.Popen([
                "ffmpeg", "-y", "-loglevel", "error", "-framerate", "3",
                "-i", str(G["tmp"] / f"{k}_%03d.png"),
                "-vf", "pad=ceil(iw/2)*2:ceil(ih/2)*2",
                "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                str(G["sal"] / f"{ep}_{k}.mp4")
            ])
            for k in ("mapas", "cortes", "inversiones")
        ]
        rcs = [q.wait() for q in P]
        assert all(rc == 0 for rc in rcs), f"Error ffmpeg en {ep}: {rcs}"
        print(f"  -> {ep} figuras y animaciones listas ({n} cuadros cada 3 h)", flush=True)


if __name__ == "__main__":
    eps = [a for a in sys.argv[1:] if a != "prueba"]
    prueba = "prueba" in sys.argv[1:]
    lin = lineas()
    for ep in eps:
        render_episodio(ep, prueba=prueba, lin_cache=lin)
