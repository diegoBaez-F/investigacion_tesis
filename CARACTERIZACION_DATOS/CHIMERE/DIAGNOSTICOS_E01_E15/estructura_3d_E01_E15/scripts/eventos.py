#!/usr/bin/env python3
"""Calmas, inversiones, frentes del sur y serie columnar horaria sobre Asunción.

uso: eventos.py EPISODIO
Hora civil: America/Asuncion (cambia entre UTC−4 y UTC−3 según la época del año).
"""
import csv
import datetime as dt
import glob
import sys
from pathlib import Path
from zoneinfo import ZoneInfo
import numpy as np

D = Path(__file__).resolve().parents[1]
JA, IA = 77, 119
TZ = ZoneInfo("America/Asuncion")


def a_local(u):
    return u.replace(tzinfo=dt.timezone.utc).astimezone(TZ)


def huso_str(tl):
    off = abs(int(tl.utcoffset().total_seconds() // 3600))
    return f"UTC−{off}"


def cargar(ep, nombres):
    fs = sorted(glob.glob(f"{D}/datos/{ep}_*.npz"))
    if not fs:
        raise FileNotFoundError(f"No hay archivos .npz para {ep} en {D}/datos/")
    L = {n: [] for n in nombres}
    for x in fs:
        with np.load(x) as d:
            for n in nombres:
                L[n].append(d[n])
    return {n: np.concatenate(v) for n, v in L.items()}


def frentes(v, ps, t2, n=6):
    """v, ps, t2 (hora, ...). True en la hora del cambio: v pasa de <0 a >0 y durante n horas seguidas
    v>0, presión mayor y temperatura menor que 24 h antes."""
    nt = v.shape[0]
    out = np.zeros(v.shape, bool)
    cambio = np.zeros(v.shape, bool)
    cuenta = np.zeros(v.shape, "int8")
    ok = np.zeros(v.shape, bool)
    ok[24:] = (ps[24:] > ps[:-24]) & (t2[24:] < t2[:-24])
    for h in range(1, nt - n + 1):
        cambio[h] = (v[h - 1] < 0) & (v[h:h + n] > 0).all(0)
        cuenta[h] = ok[h:h + n].sum(0)
        out[h] = cambio[h] & (cuenta[h] == n) & (h >= 24)
    return out, cambio, cuenta


def rachas(m):
    m = np.r_[False, m, False].astype(int)
    d = np.diff(m)
    return list(zip(np.where(d == 1)[0], np.where(d == -1)[0]))


def capas(z, T):
    r, k = [], 0
    while k < len(z) - 1:
        if T[k + 1] > T[k] and z[k] < 500:
            b = k
            while k < len(z) - 1 and T[k + 1] > T[k]:
                k += 1
            r.append((z[b], z[k] - z[b], T[k] - T[b]))
        else:
            k += 1
    return r


def masa_tramo(zi, pm, a, b):
    if np.isnan(pm).all():
        return np.nan
    dz = np.clip(np.minimum(zi[1:], b) - np.maximum(zi[:-1], a), 0.0, None)
    return float((pm * dz).sum() / 1e3)  # mg/m²


def num(x, n=1):
    return f"{x:.{n}f}".replace(".", ",")


def procesar_episodio(ep):
    S = D / "salidas" / ep
    S.mkdir(parents=True, exist_ok=True)
    d = cargar(ep, "t u10 v10 t2 psfc inv inv_niv asu_z asu_T asu_pm asu_zi".split())
    t = [dt.datetime.strptime(x, "%Y%m%d%H") for x in d["t"]]
    assert all(b - a == dt.timedelta(hours=1) for a, b in zip(t, t[1:]))
    tl = [a_local(x) for x in t]
    loc = [x.strftime("%d/%m %H:%M") for x in tl]
    ws = np.hypot(d["u10"], d["v10"])
    a = (slice(None), JA, IA)
    w, v, ps, t2 = ws[a], d["v10"][a], d["psfc"][a], d["t2"][a]
    u = d["u10"][a]
    dirv = (np.degrees(np.arctan2(-u, -v)) % 360)
    print(f"[{ep}] horas={len(t)} UTC {t[0]}..{t[-1]} | local {tl[0]:%Y-%m-%d %H:%M} ({huso_str(tl[0])})..{tl[-1]:%Y-%m-%d %H:%M} ({huso_str(tl[-1])})")

    filas = []
    for b, e in rachas(w < 1.5):
        filas.append(["calma", loc[b], loc[e - 1], int(e - b), f"viento mínimo {num(w[b:e].min())} m/s"])
    horas_calma = int((w < 1.5).sum())

    C = [capas(np.r_[2., d["asu_z"][h]], np.r_[t2[h], d["asu_T"][h]]) for h in range(len(t))]
    C0 = [capas(d["asu_z"][h], d["asu_T"][h]) for h in range(len(t))]
    horas_inv = sum(map(bool, C))
    horas_inv0 = sum(map(bool, C0))
    for b, e in rachas(np.array([bool(c) for c in C])):
        q = [(h, *max(C[h], key=lambda x: x[2])) for h in range(b, e)]
        m = max(q, key=lambda x: x[3])
        filas.append([
            "inversión", loc[b], loc[e - 1], int(e - b),
            f"máxima a las {loc[m[0]][-5:]}: base {m[1]:.0f} m, espesor {m[2]:.0f} m, intensidad {num(m[3])} °C"
        ])

    with open(S / "inversiones_asuncion_horarias.tsv", "w") as g:
        W = csv.writer(g, delimiter="\t")
        W.writerow("hora_utc hora_local huso capa base_m espesor_m intensidad_C sin_nivel_2m".split())
        for h, c in enumerate(C):
            for i, x in enumerate(c):
                W.writerow([
                    t[h].strftime("%Y-%m-%d %H:%M"), loc[h], huso_str(tl[h]),
                    i + 1, round(x[0]), round(x[1]), round(float(x[2]), 2),
                    "sí" if C0[h] else "no"
                ])

    F, cb, cu = frentes(d["v10"], d["psfc"], d["t2"])
    giros_detalle = []
    for h in np.where(cb[a])[0]:
        h = int(h)
        fin = next((b - 1 for b in range(h, len(t)) if v[b] <= 0), len(t) - 1)
        dur = fin - h + 1
        dp_int = float((ps[h + 5] - ps[h]) / 100.0)
        dt_int = float(t2[h + 5] - t2[h])
        if h < 24:
            # Comprobar si alguna de las 6 primeras horas alcanza h+j >= 24
            idx24 = [j for j in range(6) if h + j >= 24]
            if idx24:
                dp_par = np.array([(ps[h + j] - ps[h + j - 24]) / 100.0 for j in idx24])
                dt_par = np.array([t2[h + j] - t2[h + j - 24] for j in idx24])
                r = (f"no evaluable en las 6 h (sin día anterior completo; {len(idx24)}/6 h con −24 h: "
                     f"dP24 {num(dp_par.min())} a {num(dp_par.max())} hPa, dT24 {num(dt_par.min())} a {num(dt_par.max())} °C; "
                     f"cambio interno 6 h: ΔP {num(dp_int)} hPa, ΔT {num(dt_int)} °C)")
            else:
                r = f"no evaluable: sin día anterior (cambio interno 6 h: ΔP {num(dp_int)} hPa, ΔT {num(dt_int)} °C)"
        else:
            dp = (ps[h:h + 6] - ps[h - 24:h - 18]) / 100.0
            dT = t2[h:h + 6] - t2[h - 24:h - 18]
            r = (f"{'cumple' if F[a][h] else 'no cumple'}; horas que cumplen presión y temperatura {int(cu[a][h])}/6; "
                 f"dP {num(dp.min())} a {num(dp.max())} hPa; dT {num(dT.min())} a {num(dT.max())} °C")
        tipo = "frente del sur" if F[a][h] else "cambio N-S sin cumplir"
        filas.append([tipo, loc[h], loc[fin], dur, r])
        giros_detalle.append((tipo, tl[h], tl[fin], dur, r))

    with open(S / "eventos_asuncion.tsv", "w") as g:
        W = csv.writer(g, delimiter="\t")
        W.writerow("tipo inicio_local fin_local horas detalle".split())
        W.writerows(filas)

    # Serie horaria de superficie y masas columnares sobre Asunción
    with open(S / "serie_columna_asuncion.tsv", "w") as g:
        W = csv.writer(g, delimiter="\t")
        W.writerow([
            "hora_utc", "hora_local", "huso",
            "pm25_superficie_ug_m3", "masa_0_1km_mg_m2", "masa_1_2.5km_mg_m2", "masa_2.5_4km_mg_m2",
            "viento_10m_m_s", "u10_m_s", "v10_m_s", "direccion_grados",
            "t2_C", "psfc_hPa", "tiene_inversion", "base_inv_m", "espesor_inv_m", "intensidad_inv_C"
        ])
        for h in range(len(t)):
            pm = d["asu_pm"][h]
            zi = d["asu_zi"][h]
            pm_sfc = float(pm[0]) if not np.isnan(pm).all() else np.nan
            m01 = masa_tramo(zi, pm, 0.0, 1000.0)
            m125 = masa_tramo(zi, pm, 1000.0, 2500.0)
            m254 = masa_tramo(zi, pm, 2500.0, 4000.0)
            if C[h]:
                bm, em, im = max(C[h], key=lambda x: x[2])
            else:
                bm = em = im = np.nan
            W.writerow([
                t[h].strftime("%Y-%m-%d %H:%M"),
                tl[h].strftime("%Y-%m-%d %H:%M"),
                huso_str(tl[h]),
                "" if np.isnan(pm_sfc) else f"{pm_sfc:.3f}",
                "" if np.isnan(m01) else f"{m01:.3f}",
                "" if np.isnan(m125) else f"{m125:.3f}",
                "" if np.isnan(m254) else f"{m254:.3f}",
                f"{float(w[h]):.3f}",
                f"{float(u[h]):.3f}",
                f"{float(v[h]):.3f}",
                f"{float(dirv[h]):.1f}",
                f"{float(t2[h] - 273.15):.2f}",
                f"{float(ps[h] / 100.0):.2f}",
                1 if C[h] else 0,
                "" if np.isnan(bm) else f"{float(bm):.1f}",
                "" if np.isnan(em) else f"{float(em):.1f}",
                "" if np.isnan(im) else f"{float(im):.2f}",
            ])

    # Dominio horario
    inv = d["inv"][:, 2] > 0
    inv0 = d["inv_niv"][:, 2] > 0
    with open(S / "dominio_horario.tsv", "w") as g:
        W = csv.writer(g, delimiter="\t")
        W.writerow("hora_utc hora_local huso pct_calma pct_inversion pct_inversion_sin_2m base_mediana_m espesor_mediano_m intensidad_mediana_C celdas_llegada_frente".split())
        for h in range(len(t)):
            m = inv[h]
            meds = [round(float(np.median(d["inv"][h, k][m])), 1) if m.any() else np.nan for k in range(3)]
            W.writerow([
                t[h].strftime("%Y-%m-%d %H:%M"), loc[h], huso_str(tl[h]),
                round(100 * (ws[h] < 1.5).mean(), 1),
                round(100 * m.mean(), 1),
                round(100 * inv0[h].mean(), 1),
                *meds,
                int(F[h].sum())
            ])

    np.savez_compressed(S / "frentes_dominio.npz", F=F, t=d["t"])
    print(f"  -> {ep}: inv={horas_inv} h (sin 2m: {horas_inv0} h), calmas={horas_calma} h, giros>=6h={len(giros_detalle)} (frentes={int(F[a].sum())})")


if __name__ == "__main__":
    for ep in sys.argv[1:]:
        procesar_episodio(ep)
