#!/usr/bin/env python3
"""Extrae de WRF y CHIMERE los campos 3D de un episodio (E01–E15). Solo lee las salidas originales.

uso: extraer3d.py EPISODIO DESTINO
Alturas: geopotencial de WRF menos el terreno. Capas de CHIMERE: p = a*1e5 + b*PSFC, llevadas a altura con WRF.
Hora de CHIMERE: el registro r del archivo del día D corresponde a D + (r+1) h UTC.
El 12/09/2019 en CHIMERE pertenece a E04 y no se usa en E03 (sin empalme de archivos).
"""
import datetime as dt
import multiprocessing as mp
import os
import sys
import netCDF4 as nc
import numpy as np
from scipy.interpolate import griddata
from scipy.ndimage import map_coordinates

P_APPS = "/opt/apps/chimere/projects/paraguay_fire_2024/"
P_DATA = "/opt/data/chimere/paraguay_fire_2024/"

CH_CANDIDATES = (
    P_APPS + "08_chimere_runs_2019_2020/chim_paraguay_fnl_cams_gfas_{:%Y%m%d}00_24_out.nc",
    P_DATA + "08_chimere_runs_2019_2020/chim_paraguay_fnl_cams_gfas_{:%Y%m%d}00_24_out.nc",
)
WRF_CANDIDATES = (
    P_APPS + "06_wrf/WRF_EPISODIC_2019_2020/{}/run/wrfout_d01_{:%Y-%m-%d}_00:00:00",
    P_DATA + "06_wrf/WRF_EPISODIC_2019_2020/{}/run/wrfout_d01_{:%Y-%m-%d}_00:00:00",
    P_APPS + "06_wrf/WRF_EPISODIC_2019_2020/{}/rebuild/wrfout_d01_{:%Y-%m-%d}_00:00:00",
)

EP = {
    "E01": ("E01_20190719_20190726", dt.datetime(2019, 7, 19), dt.datetime(2019, 7, 26)),
    "E02": ("E02_20190819_20190829", dt.datetime(2019, 8, 19), dt.datetime(2019, 8, 29)),
    "E03": ("E03_20190906_20190913", dt.datetime(2019, 9, 6), dt.datetime(2019, 9, 13)),
    "E04": ("E04_20190912_20190920", dt.datetime(2019, 9, 12), dt.datetime(2019, 9, 20)),
    "E05": ("E05_20190927_20191004", dt.datetime(2019, 9, 27), dt.datetime(2019, 10, 4)),
    "E06": ("E06_20191030_20191106", dt.datetime(2019, 10, 30), dt.datetime(2019, 11, 6)),
    "E07": ("E07_20191217_20191224", dt.datetime(2019, 12, 17), dt.datetime(2019, 12, 24)),
    "E08": ("E08_20191228_20200104", dt.datetime(2019, 12, 28), dt.datetime(2020, 1, 4)),
    "E09": ("E09_20200205_20200212", dt.datetime(2020, 2, 5), dt.datetime(2020, 2, 12)),
    "E10": ("E10_20200302_20200319", dt.datetime(2020, 3, 2), dt.datetime(2020, 3, 19)),
    "E11": ("E11_20200727_20200803", dt.datetime(2020, 7, 27), dt.datetime(2020, 8, 3)),
    "E12": ("E12_20200824_20200831", dt.datetime(2020, 8, 24), dt.datetime(2020, 8, 31)),
    "E13": ("E13_20200902_20201005", dt.datetime(2020, 9, 2), dt.datetime(2020, 10, 5)),
    "E14": ("E14_20201011_20201018", dt.datetime(2020, 10, 11), dt.datetime(2020, 10, 18)),
    "E15": ("E15_20201120_20201127", dt.datetime(2020, 11, 20), dt.datetime(2020, 11, 27)),
}
FIN_PM = {"E03": dt.datetime(2019, 9, 12)}   # el archivo CHIMERE del 12/09 es del arranque de E04: no se usa
JA, IA = 77, 119                      # celda de Asunción
NIV = (500., 1500., 3000.)            # m sobre el terreno
NZ = 30                               # niveles de masa conservados (hasta ~7 km)
G = 9.81
STATIC = {}


def ruta_wrf(carpeta, dia):
    for pat in WRF_CANDIDATES:
        p = pat.format(carpeta, dia)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(f"No se encontró wrfout para {carpeta} {dia:%Y-%m-%d}")


def ruta_chim(dia):
    for pat in CH_CANDIDATES:
        p = pat.format(dia)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(f"No se encontró salida CHIMERE para {dia:%Y-%m-%d}")


def f(v, k):
    return np.ma.filled(v[k], np.nan).astype("float32")


def a_nivel(z, x, h):
    """Interpolación lineal en altura; z y x son (nivel, y, x)."""
    k = np.clip((z < h).sum(0), 1, z.shape[0] - 1)[None]
    z0, z1 = np.take_along_axis(z, k - 1, 0)[0], np.take_along_axis(z, k, 0)[0]
    x0, x1 = np.take_along_axis(x, k - 1, 0)[0], np.take_along_axis(x, k, 0)[0]
    r = x0 + (x1 - x0) * (h - z0) / (z1 - z0)
    return np.where((h < z[0]) | (h > z[-1]), np.nan, r).astype("float32")


def alturas_chimere(pi, p, z, ps):
    """Altura de cada interfaz de presión pi (n,y,x), lineal en ln p entre superficie y niveles de masa."""
    lp = np.concatenate([np.log(ps)[None], np.log(p)])
    zz = np.concatenate([np.zeros_like(ps)[None], z])
    out = np.empty_like(pi)
    for n in range(pi.shape[0]):
        l = np.log(pi[n])
        k = np.clip((lp > l).sum(0), 1, lp.shape[0] - 1)[None]
        l0, l1 = np.take_along_axis(lp, k - 1, 0)[0], np.take_along_axis(lp, k, 0)[0]
        z0, z1 = np.take_along_axis(zz, k - 1, 0)[0], np.take_along_axis(zz, k, 0)[0]
        out[n] = z0 + (z1 - z0) * (l - l0) / (l1 - l0)
    return out


def inversion(z, T):
    """Capa contigua con dT/dz>0 y base < 500 m. Devuelve la más intensa por celda: base, espesor, intensidad."""
    ny, nx = T.shape[1:]
    mejor = np.zeros((3, ny, nx), "float32")
    mejor[0] = np.nan
    dentro = np.zeros((ny, nx), bool)
    zb = np.zeros((ny, nx))
    Tb = np.zeros((ny, nx))
    for k in range(T.shape[0] - 1):
        sube = T[k + 1] > T[k]
        nuevo = sube & ~dentro & (z[k] < 500)
        zb = np.where(nuevo, z[k], zb)
        Tb = np.where(nuevo, T[k], Tb)
        dentro = (dentro & sube) | nuevo
        dT = np.where(dentro, T[k + 1] - Tb, 0)
        m = dT > mejor[2]
        mejor[0][m] = zb[m]
        mejor[1][m] = (z[k + 1] - zb)[m]
        mejor[2][m] = dT[m]
    return mejor


def malla_cortes(lat, lon):
    """Índices fraccionarios (j,i) sobre el meridiano y el paralelo de la celda de Asunción."""
    ny, nx = lat.shape
    J, I = np.mgrid[:ny, :nx]
    pts = np.c_[lat.ravel(), lon.ravel()]
    la0, lo0 = float(lat[JA, IA]), float(lon[JA, IA])
    yl = np.arange(-31.2, -15.1, .08)
    xl = np.arange(-68.7, -48.2, .08)
    ns = np.c_[yl, np.full(yl.size, lo0)]
    eo = np.c_[np.full(xl.size, la0), xl]
    return yl, xl, [np.array([griddata(pts, c.ravel().astype(float), q) for c in (J, I)]) for q in (ns, eo)]


def corte(x, ji):
    return np.stack([map_coordinates(c, ji, order=1, cval=np.nan, mode="constant") for c in np.asarray(x, "float64")]).astype("float32")


def tramo(a):
    ep, t0, destino = a
    out_fp = f"{destino}/{ep}_{t0:%Y%m%d%H}.npz"
    carpeta, ini, fin = EP[ep]
    dia = t0.replace(hour=0)
    horas = [t0 + dt.timedelta(hours=h) for h in range(6)]
    A, B = STATIC["A"], STATIC["B"]
    lat, lon, hgt = STATIC["lat"], STATIC["lon"], STATIC["hgt"]
    ca, sa = STATIC["ca"], STATIC["sa"]
    yl, xl, ji = STATIC["yl"], STATIC["xl"], STATIC["ji"]
    ns_hgt, eo_hgt = STATIC["ns_hgt"], STATIC["eo_hgt"]

    R = {"ns_hgt": ns_hgt, "eo_hgt": eo_hgt}
    def pon(n, x): R.setdefault(n, []).append(x)

    with nc.Dataset(ruta_wrf(carpeta, dia)) as w:
        for t in horas:
            k = t.hour
            assert w["Times"][k].tobytes().decode() == t.strftime("%Y-%m-%d_%H:00:00")
            zs = (f(w["PH"], k) + f(w["PHB"], k)) / G - hgt
            z = (.5 * (zs[1:] + zs[:-1]))[:NZ]
            th = f(w["T"], k)[:NZ] + 300
            p = f(w["P"], k) + f(w["PB"], k)
            ps = f(w["PSFC"], k)
            T = th * (p[:NZ] / 1e5) ** (287.04 / 1004.5)
            t2 = f(w["T2"], k)
            u10, v10 = f(w["U10"], k), f(w["V10"], k)
            pon("t", t.strftime("%Y%m%d%H"))
            pon("u10", u10 * ca - v10 * sa)
            pon("v10", v10 * ca + u10 * sa)
            pon("t2", t2)
            pon("psfc", ps)
            pon("inv", inversion(np.concatenate([np.full_like(ps, 2.)[None], z]), np.concatenate([t2[None], T])))
            pon("inv_niv", inversion(z, T))
            U, V = f(w["U"], k)[:NZ], f(w["V"], k)[:NZ]
            U = .5 * (U[..., 1:] + U[..., :-1])
            V = .5 * (V[:, 1:] + V[:, :-1])
            u, v = U * ca - V * sa, V * ca + U * sa
            W = f(w["W"], k)[:NZ + 1]
            W = .5 * (W[1:] + W[:-1])
            # CHIMERE
            c = t - dt.timedelta(hours=1)
            if ini <= c < FIN_PM.get(ep, fin):
                with nc.Dataset(ruta_chim(c)) as o:
                    r = c.hour
                    assert nc.num2date(o["time_instant"][r], o["time_instant"].units).strftime("%Y%m%d%H") == t.strftime("%Y%m%d%H")
                    pm = f(o["PM25"], r)
            else:
                pm = np.full((15,) + ps.shape, np.nan, "float32")
            pt = np.concatenate([ps[None], A[:, None, None] * 1e5 + B[:, None, None] * ps])
            zall = (.5 * (zs[1:] + zs[:-1]))
            zi = alturas_chimere(pt, p, zall, ps)
            zc = alturas_chimere(.5 * (pt[1:] + pt[:-1]), p, zall, ps)
            for n, x in (("z", z), ("T", T), ("th", th), ("u", u), ("v", v), ("w", W), ("pm", pm), ("zi", zi)):
                pon("asu_" + n, x[:, JA, IA])
            if k % 3 == 0:
                pon("t3", t.strftime("%Y%m%d%H"))
                pon("m_pm", np.stack([pm[0]] + [a_nivel(zc, pm, h) for h in NIV]))
                pon("m_u", np.stack([R["u10"][-1]] + [a_nivel(z, u, h) for h in NIV]))
                pon("m_v", np.stack([R["v10"][-1]] + [a_nivel(z, v, h) for h in NIV]))
                for s, q in zip(("ns", "eo"), ji):
                    for n, x in (("z", z), ("th", th), ("u", u), ("v", v), ("w", W), ("pm", pm), ("zi", zi)):
                        pon(f"{s}_{n}", corte(x, q))
    out = {n: (x if isinstance(x, np.ndarray) else np.array(x)) for n, x in R.items()}
    np.savez(out_fp, lat=lat, lon=lon, hgt=hgt, yl=yl, xl=xl, **out)
    return t0


def preparar_estaticos(ep):
    carpeta, ini, _ = EP[ep]
    with nc.Dataset(ruta_chim(ini)) as fijo:
        A = fijo["a_vcoord"][:].filled()
        B = fijo["b_vcoord"][:].filled()
    with nc.Dataset(ruta_wrf(carpeta, ini)) as w0:
        lat, lon, hgt = (f(w0[n], 0) for n in ("XLAT", "XLONG", "HGT"))
        ca, sa = f(w0["COSALPHA"], 0), f(w0["SINALPHA"], 0)
    yl, xl, ji = malla_cortes(lat, lon)
    STATIC.clear()
    STATIC.update(
        A=A, B=B, lat=lat, lon=lon, hgt=hgt, ca=ca, sa=sa,
        yl=yl, xl=xl, ji=ji,
        ns_hgt=corte(hgt[None], ji[0])[0],
        eo_hgt=corte(hgt[None], ji[1])[0],
    )


if __name__ == "__main__":
    ep, destino = sys.argv[1:3]
    os.makedirs(destino, exist_ok=True)
    preparar_estaticos(ep)
    ini, fin = EP[ep][1:]
    T0 = [ini + dt.timedelta(hours=6 * i) for i in range(int((fin - ini).total_seconds() // 21600))]
    npos = min(int(os.environ.get("PROCESOS", "24")), len(T0))
    with mp.get_context("fork").Pool(npos) as p:
        for r in p.imap_unordered(tramo, [(ep, t, destino) for t in T0], chunksize=1):
            print(ep, r.strftime("%Y-%m-%d %H:%M"), flush=True)
