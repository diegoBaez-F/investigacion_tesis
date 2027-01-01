"""Balance de masa de PM2,5 en columna sobre Asunción, reconstruido de salidas guardadas.

d(Masa)/dt = Entrada - Salida + Emisión - Depósito + Resto
Entrada y salida: flujo horizontal por las caras del recinto (concentración de CHIMERE x viento de WRF).
"""
import datetime as dt
import sys
from pathlib import Path

import numpy as np

N = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(N / "scripts"))
sys.dont_write_bytecode = True
from extraer import EPISODIOS, I0, J0, dias  # noqa: E402

C = N / "cortes"
G, NA, MAIRE = 9.80665, 6.02214e23, 0.0289647
H1 = dt.timedelta(hours=1)
RECINTOS = {  # celdas (j, i) de la malla de 9 km
    "ciudad": [(77, 118), (77, 119), (77, 120), (76, 119)],                # urbanas en el uso de suelo del modelo
    "gran_asuncion": [(j, i) for j in range(75, 80) for i in range(117, 122)],  # 45 x 45 km
}


def fecha(s):
    return dt.datetime.strptime(str(s), "%Y%m%d%H")


def cargar(ep):
    ch, wr, dep = {}, {}, {}
    fijo = None
    for d in dias(ep):
        f = np.load(C / f"chim_{ep}_{d:%Y%m%d}.npz")
        v = {k: f[k] for k in ("pm25", "airm", "usta", "e_antr", "e_inc", "e_polvo")}
        for n, t in enumerate(f["t"]):
            ch[fecha(t)] = {k: x[n] for k, x in v.items()}
        sec, hum = f["dep_DRY"], f["dep_WET"]
        for n, t in enumerate(f["t_dep"]):
            dep[fecha(t)] = (sec[n], hum[n])
        fijo = (f["a"], f["b"])
    D = dias(ep)
    for d in D + [D[-1] + dt.timedelta(days=1)]:
        f = np.load(C / f"wrf_{ep}_{d:%Y%m%d}.npz")
        v = {k: f[k] for k in ("p", "ps", "u", "v")}
        for n, t in enumerate(f["t"]):
            wr[fecha(t)] = {k: x[n] for k, x in v.items()}
        geo = {k: f[k][0] for k in ("mx", "muy", "mvx")}  # factores de escala (fijos en el tiempo)
        geo["dx"] = float(f["dx"])
    return ch, wr, dep, fijo, geo


def caras(celdas):
    """Caras del contorno: (celda, vecina, componente, índice j, índice i de la cara, signo hacia adentro)."""
    s = set(celdas)
    out = []
    for j, i in celdas:
        for (dj, di, comp, fj, fi, signo) in ((0, -1, "u", j, i, 1), (0, 1, "u", j, i + 1, -1),
                                              (-1, 0, "v", j, i, 1), (1, 0, "v", j + 1, i, -1)):
            if (j + dj, i + di) not in s:
                out.append(((j - J0, i - I0), (j + dj - J0, i + di - I0), comp, fj - J0, fi - I0, signo))
    return out


def hora(ch, w, fijo, geo, celdas, borde, esquema):
    """Masa (t), entrada y salida (t/h) en un instante."""
    a, b = fijo
    ps = w["ps"]
    top = a[:, None, None] * 1e5 + b[:, None, None] * ps[None]          # techo de cada capa de CHIMERE (Pa)
    fondo = np.concatenate([ps[None], top[:-1]])
    q = ch["pm25"] / (ch["airm"] * 1e6 / NA * MAIRE)                    # ug/kg
    area = (geo["dx"] / geo["mx"]) ** 2
    col = (q * (fondo - top) / G).sum(axis=0)                           # ug/m2
    M = sum(col[j - J0, i - I0] * area[j - J0, i - I0] for j, i in celdas) * 1e-12
    ent = sal = aire_ent = 0.0
    for c, n, comp, fj, fi, signo in borde:
        # como CHIMERE: viento en el centro de cada celda y promedio de las dos celdas en la cara
        if comp == "u":
            viento = 0.25 * signo * sum(w["u"][:, x, y + k] for x, y in (c, n) for k in (0, 1))
        else:
            viento = 0.25 * signo * sum(w["v"][:, x + k, y] for x, y in (c, n) for k in (0, 1))
        long = geo["dx"] / (geo["muy"][fj, fi] if comp == "u" else geo["mvx"][fj, fi])
        pm = 0.5 * (w["p"][:, c[0], c[1]] + w["p"][:, n[0], n[1]])
        psf = 0.5 * (ps[c] + ps[n])
        pw = np.concatenate([[psf], 0.5 * (pm[1:] + pm[:-1]), [pm[-1]]])   # interfaces de las capas WRF
        pt = a * 1e5 + b * psf
        pb = np.concatenate([[psf], pt[:-1]])
        solape = np.clip(np.minimum(pw[None, :-1], pb[:, None]) - np.maximum(pw[None, 1:], pt[:, None]), 0, None)
        u_dp = solape @ viento                                            # Pa m/s por capa CHIMERE
        qc, qn = q[:, c[0], c[1]], q[:, n[0], n[1]]
        qf = 0.5 * (qc + qn) if esquema == "centrado" else np.where(u_dp > 0, qn, qc)
        f = qf * u_dp / G * long * 1e-12 * 3600                           # t/h, positivo hacia adentro
        ent += f[f > 0].sum()
        sal -= f[f < 0].sum()
        aire_ent += (u_dp[u_dp > 0] / G * long).sum() * 3600                # kg/h
    return M, ent, sal, aire_ent


def episodio(ep, recinto, esquema):
    ch, wr, dep, fijo, geo = cargar(ep)
    celdas = RECINTOS[recinto]
    idx = tuple(np.array([(j - J0, i - I0) for j, i in celdas]).T)
    borde = caras(celdas)
    area = ((geo["dx"] / geo["mx"]) ** 2)[idx]
    horas = sorted(ch)
    serie = {}
    for t in horas:
        M, ent, sal, aire = hora(ch[t], wr[t], fijo, geo, celdas, borde, esquema)
        serie[t] = {"M": M, "ent": ent, "sal": sal, "aire": aire, "col": M / area.sum() * 1e9,   # mg/m2
                    "sup": float(np.average(ch[t]["pm25"][0][idx], weights=area)),
                    **{k: float((ch[t][k][idx] * area).sum() * 3600e-6) for k in ("e_antr", "e_inc", "e_polvo")},  # t en la hora
                    "resus": float((ch[t]["usta"][idx] ** 1.43 * 600 / 20 * area).sum() * 1e-12)}  # t/h, cota superior
    filas = []
    D = dias(ep)
    t0 = dt.datetime.combine(D[0], dt.time(0))
    fin = dt.datetime.combine(D[-1], dt.time(0)) + dt.timedelta(days=1)
    while t0 < fin:
        t1 = t0 + 6 * H1
        hs = [t0 + k * H1 for k in range(7)]
        if all(h in serie for h in hs) and t1 in dep:
            peso = np.array([0.5, 1, 1, 1, 1, 1, 0.5])
            r = {"ep": ep, "t0": t0, "M0": serie[t0]["M"], "M1": serie[t1]["M"],
                 "ent": float(peso @ [serie[h]["ent"] for h in hs]), "sal": float(peso @ [serie[h]["sal"] for h in hs])}
            r["aire"] = float(peso @ [serie[h]["aire"] for h in hs])                # kg de aire que entran
            r["c_ent"] = r["ent"] / r["aire"] * 1e12                                # ug por kg de aire entrante
            r["sup0"], r["sup1"] = serie[t0]["sup"], serie[t1]["sup"]
            for k in ("e_antr", "e_inc", "e_polvo", "resus"):
                r[k] = sum(serie[h][k] for h in hs[1:])
            r["emi"] = r["e_antr"] + r["e_inc"] + r["e_polvo"]
            r["dseco"] = float((dep[t1][0][idx] * area).sum() * 1e-6)
            r["dhum"] = float((dep[t1][1][idx] * area).sum() * 1e-6)
            r["dep"] = r["dseco"] + r["dhum"]
            r["dM"] = r["M1"] - r["M0"]
            r["resto"] = r["dM"] - (r["ent"] - r["sal"] + r["emi"] - r["dep"])
            filas.append(r)
        t0 = t1
    return filas, serie


def cierre(filas, texto):
    v = {k: np.array([r[k] for r in filas]) for k in ("dM", "ent", "sal", "emi", "dep", "resto", "M0")}
    print(f"{texto}: n={len(filas)} | mediana M {np.median(v['M0']):.3f} t | entrada {np.median(v['ent']):.3f} | salida {np.median(v['sal']):.3f} "
          f"| emisión {np.median(v['emi']):.4f} | depósito {np.median(v['dep']):.4f} | |dM| {np.median(np.abs(v['dM'])):.3f} "
          f"| |resto| {np.median(np.abs(v['resto'])):.3f} | resto medio {v['resto'].mean():+.3f} | |resto|/|dM| mediana {np.median(np.abs(v['resto']) / np.abs(v['dM'])):.2f} "
          f"| signo de dM explicado {100 * np.mean(np.sign(v['dM'] - v['resto']) == np.sign(v['dM'])):.0f}%")


if __name__ == "__main__" and "--probar" in sys.argv:
    for rec in RECINTOS:
        for esq in ("centrado", "aguas_arriba"):
            cierre(episodio("E10", rec, esq)[0], f"E10 {rec:14s} {esq}")
