"""Humo estimado = 1e9 x suma(Q x S). No lee ninguna observación."""
import datetime as dt
import sys
from pathlib import Path

import eccodes as ec
import numpy as np

sys.dont_write_bytecode = True
import cdump  # noqa: E402

N = Path(__file__).resolve().parents[1]
GFAS = "/home/dbaez/pm25_ml_experiment/01_data_raw/fire_external/gfas/2019/gfas_v1.2_2019{:02d}_south_america.grib"
R = 6371000.0
PLAT = -10.15 - 0.1 * np.arange(265)
PLON = -73.95 + 0.1 * np.arange(310)
HLAT = -40.0 + 0.5 * np.arange(91)
HLON = -80.0 + 0.5 * np.arange(91)
NIVELES = [100, 500, 1000, 2000, 3000, 5000]
BASES = [0] + NIVELES[:-1]
DIAS = [dt.date(2019, 8, 27) + dt.timedelta(days=i) for i in range(26)]  # 27/08 a 21/09


def reparto(pix, celdas):
    """Fracción de cada píxel (ancho 0.1) que cae en cada celda (ancho 0.5, centrada en el nodo)."""
    p = np.round(pix * 100).astype(int)
    c = np.round(celdas * 100).astype(int)
    solape = np.minimum(p[None, :] + 5, c[:, None] + 25) - np.maximum(p[None, :] - 5, c[:, None] - 25)
    A = np.clip(solape, 0, None) / 10.0
    assert np.allclose(A.sum(axis=0), 1.0)
    return A


def leer_gfas():
    out = {}
    for mes in (8, 9):
        with open(GFAS.format(mes), "rb") as f:
            while (g := ec.codes_grib_new_from_file(f)) is not None:
                corto = ec.codes_get(g, "shortName")
                if corto in ("pm2p5fire", "apt"):
                    d = dt.datetime.strptime(str(ec.codes_get(g, "dataDate")), "%Y%m%d").date()
                    if d in DIAS:
                        assert ec.codes_get(g, "Ni") == 310 and ec.codes_get(g, "Nj") == 265
                        assert abs(ec.codes_get(g, "latitudeOfFirstGridPointInDegrees") - PLAT[0]) < 1e-6
                        assert ec.codes_get(g, "jScansPositively") == 0 and ec.codes_get(g, "iScansNegatively") == 0
                        assert abs(ec.codes_get(g, "longitudeOfFirstGridPointInDegrees") % 360 - (PLON[0] % 360)) < 1e-6
                        unidad = ec.codes_get(g, "units")
                        assert unidad == ("m" if corto == "apt" else "kg m**-2 s**-1"), unidad
                        v = ec.codes_get_values(g).reshape(265, 310)
                        v[v == ec.codes_get(g, "missingValue")] = np.nan
                        assert (d, corto) not in out
                        out[(d, corto)] = v
                ec.codes_release(g)
    assert all((d, v) in out for d in DIAS for v in ("pm2p5fire", "apt"))
    return out


def main():
    gfas = leer_gfas()
    Alat, Alon = reparto(PLAT, HLAT), reparto(PLON, HLON)
    area = R ** 2 * np.radians(0.1) * (np.sin(np.radians(PLAT + 0.05)) - np.sin(np.radians(PLAT - 0.05)))
    area = np.broadcast_to(area[:, None], (265, 310))

    W, recorte = {}, []
    for d in DIAS:
        flujo = np.nan_to_num(gfas[(d, "pm2p5fire")], nan=0.0)
        assert flujo.min() >= 0
        Q = flujo * area * 3600.0  # kg por hora
        apt = gfas[(d, "apt")]
        H = np.clip(np.where(np.isfinite(apt), apt, 0.0), 500.0, 5000.0)
        W[d] = np.stack([Alat @ (Q * np.clip(np.minimum(H, z) - b, 0, None) / H) @ Alon.T
                         for b, z in zip(BASES, NIVELES)])
        assert np.isclose(W[d].sum(), Q.sum())  # la emisión se conserva al repartirla en celdas y capas
        e = Q > 0
        sin = e & (~np.isfinite(apt) | (apt == 0))
        bajo = e & np.isfinite(apt) & (apt > 0) & (apt < 500)
        alto = e & np.isfinite(apt) & (apt > 5000)
        recorte.append((d, int(e.sum()), int(sin.sum()), int(bajo.sum()), int(alto.sum()),
                        Q.sum() * 24 / 1e6, Q[sin].sum() * 24 / 1e6, Q[bajo].sum() * 24 / 1e6, Q[alto].sum() * 24 / 1e6))
    with open(N / "salidas" / "recorte_H.tsv", "w") as f:
        f.write("dia\tpixeles_emisores\tsin_apt\tbajo_500\tsobre_5000\tkt_total\tkt_sin\tkt_bajo\tkt_sobre\n")
        for r in recorte:
            f.write("\t".join([str(r[0])] + [str(x) if isinstance(x, int) else f"{x:.4f}" for x in r[1:]]) + "\n")

    vol = cdump.volumen(HLAT, NIVELES)
    cov = (Alat.sum(axis=1) * 0.2)[:, None] * (Alon.sum(axis=1) * 0.2)[None, :]  # fracción de celda con GFAS
    norte = np.clip((HLAT + 0.25 + 10.10) / 0.5, 0, 1)[:, None]  # fracción de celda al norte del borde GFAS
    filas, control = [], []
    t = dt.datetime(2019, 9, 1, 0)
    while t <= dt.datetime(2019, 9, 21, 23):
        lats, lons, niv, campos = cdump.leer(N / "runs" / t.strftime("%Y%m%d%H") / "cdump")
        assert niv == NIVELES and np.allclose(lats, HLAT) and np.allclose(lons, HLON)
        assert len(campos) == 120, (t, len(campos))
        horas = sorted(c[0] for c in campos)
        assert horas == [t - dt.timedelta(hours=k) for k in range(120, 0, -1)], t
        humo, masa, tot, fuera, fnorte, m1 = 0.0, [], 0.0, 0.0, 0.0, None
        for a, b, C in campos:
            assert b - a == dt.timedelta(hours=1)
            humo += float((W[a.date()] * C).sum())
            m = C * vol  # fracción de la unidad emitida que está en cada celda
            masa.append(m.sum())
            if a == t - dt.timedelta(hours=1):
                m1 = m.sum()
            col = m.sum(axis=0)
            tot += col.sum()
            fuera += (col * (1 - cov)).sum()
            fnorte += (col * norte).sum()
        filas.append((t, 1e9 * humo))
        control.append((t, max(masa), m1, fuera / tot, fnorte / tot))
        t += dt.timedelta(hours=1)

    with open(N / "salidas" / "humo_horario.csv", "w") as f:
        f.write("llegada_utc,humo_ugm3\n")
        for t, v in filas:
            f.write(f"{t:%Y-%m-%d %H:%M},{v:.6f}\n")
    with open(N / "salidas" / "control_masa.tsv", "w") as f:
        f.write("llegada_utc\tmasa_max_0_5000m\tmasa_1a_hora\tfraccion_fuera_gfas\tfraccion_al_norte\n")
        for r in control:
            f.write(f"{r[0]:%Y-%m-%d %H}\t" + "\t".join(f"{x:.4f}" for x in r[1:]) + "\n")
    v = np.array([x for _, x in filas])
    c = np.array([r[1:] for r in control])
    print(f"horas {len(v)} | humo min {v.min():.3f} mediana {np.median(v):.3f} max {v.max():.3f} µg/m3")
    print(f"masa máx. en la malla {c[:, 0].max():.4f} | mediana fuera de GFAS {np.median(c[:, 2]):.3f} | al norte de 10.15°S {np.median(c[:, 3]):.3f} (máx {c[:, 3].max():.3f})")


if __name__ == "__main__":
    main()
