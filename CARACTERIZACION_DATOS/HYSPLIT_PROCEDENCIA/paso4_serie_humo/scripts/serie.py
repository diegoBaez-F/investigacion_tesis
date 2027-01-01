"""Serie horaria de humo estimado (misma configuración y cálculo del paso 3). No lee observaciones.

  serie.py --revisar   inventario de vientos y emisiones, sin correr nada
  serie.py --prueba    repite llegadas del paso 3 y compara
  serie.py             corre (reanudable) y arma la serie
"""
import datetime as dt
import fcntl
import hashlib
import multiprocessing as mp
import shutil
import subprocess
import sys
import time
from pathlib import Path

import eccodes as ec
import numpy as np

sys.dont_write_bytecode = True
import cdump  # noqa: E402

N = Path(__file__).resolve().parents[1]
P3 = Path("/home/dbaez/paso3_humo_20261227")
EXE = "/home/dbaez/simulations/engines/hysplit.v5.4.2_x86_64_public/exec/hycs_std"
MET = "/home/dbaez/tesis/data/gdas1/raw/"
GFAS = "/home/dbaez/pm25_ml_experiment/01_data_raw/fire_external/gfas/{0}/gfas_v1.2_{0}{1:02d}_south_america.grib"
T0, TF = dt.datetime(2019, 3, 30, 0), dt.datetime(2020, 12, 31, 23)
PROCESOS = 32
H1 = dt.timedelta(hours=1)
MESES = "jan feb mar apr may jun jul aug sep oct nov dec".split()

R = 6371000.0
PLAT = -10.15 - 0.1 * np.arange(265)
PLON = -73.95 + 0.1 * np.arange(310)
HLAT = -40.0 + 0.5 * np.arange(91)
HLON = -80.0 + 0.5 * np.arange(91)
NIVELES = [100, 500, 1000, 2000, 3000, 5000]
BASES = [0] + NIVELES[:-1]
W = {}  # emisión repartida en celdas y capas, por día UTC


def llegadas():
    return [T0 + i * H1 for i in range(int((TF - T0) / H1) + 1)]


# ---------------- HYSPLIT ----------------
def vientos(t):
    """Archivos semanales que cubren [t-120h, t] (datos cada 3 h)."""
    a = t - 120 * H1
    a -= (a.hour % 3) * H1
    b = t + (-t.hour % 3) * H1
    nombres = []
    while a <= b:
        n = f"gdas1.{MESES[a.month - 1]}{a.year % 100:02d}.w{(a.day - 1) // 7 + 1}"
        if n not in nombres:
            nombres.append(n)
        a += 3 * H1
    return nombres


def control(t):
    met = vientos(t)
    a, b = t.strftime("%y %m %d %H"), (t - 120 * H1).strftime("%y %m %d %H")
    lin = [a, "1", "-25.30 -57.63 10.0", "-120", "0", "10000.0", str(len(met))]
    for f in met:
        lin += [MET, f]
    lin += ["1", "SENS", "1.0", "1.0", a + " 00", "1", "-17.5 -57.5", "0.5 0.5", "45.0 45.0", "./", "cdump",
            "6", "100 500 1000 2000 3000 5000", a + " 00", b + " 00", "00 01 00",
            "1", "0.0 0.0 0.0", "0.0 0.0 0.0 0.0 0.0", "0.0 0.0 0.0", "0.0", "0.0"]
    return "\n".join(lin) + "\n"


def comprobar_cdump(ruta, t):
    lats, lons, niv, campos = cdump.leer(ruta)
    assert niv == NIVELES and np.allclose(lats, HLAT) and np.allclose(lons, HLON)
    assert sorted(c[0] for c in campos) == [t - k * H1 for k in range(120, 0, -1)]
    assert all(z - a == H1 for a, z, _ in campos)
    return campos


def correr(arg):
    t, base = arg
    d = base / t.strftime("%Y%m%d%H")
    if (d / "listo").exists():
        return t, "ya", ""
    if any(not Path(MET + f).exists() for f in vientos(t)):
        return t, "sin_vientos", " ".join(f for f in vientos(t) if not Path(MET + f).exists())
    try:
        if d.exists():
            shutil.rmtree(d)  # corrida incompleta de un intento anterior
        d.mkdir()
        (d / "CONTROL").write_text(control(t))
        (d / "SETUP.CFG").write_text(" &SETUP\n numpar = 1200,\n /\n")
        with open(d / "hycs_std.log", "w") as log:
            rc = subprocess.run(["/usr/bin/time", "-f", "%e %U %S %M", "-o", "time.txt", EXE],
                                cwd=d, stdout=log, stderr=subprocess.STDOUT, timeout=3600).returncode
        texto = (d / "hycs_std.log").read_text(errors="ignore")
        assert rc == 0 and "Complete Hysplit" in texto, f"rc={rc}"
        comprobar_cdump(d / "cdump", t)
        (d / "listo").write_text("ok\n")
        return t, "ok", ""
    except Exception as e:  # se anota y se sigue con las demás
        return t, "fallida", f"{type(e).__name__}: {e}"[:200]


# ---------------- emisiones y humo (igual que humo.py del paso 3) ----------------
def reparto(pix, celdas):
    p = np.round(pix * 100).astype(int)
    c = np.round(celdas * 100).astype(int)
    solape = np.minimum(p[None, :] + 5, c[:, None] + 25) - np.maximum(p[None, :] - 5, c[:, None] - 25)
    A = np.clip(solape, 0, None) / 10.0
    assert np.allclose(A.sum(axis=0), 1.0)
    return A


def cargar_emisiones(dias):
    """Llena W para los días pedidos; devuelve los días sin GFAS completo."""
    Alat, Alon = reparto(PLAT, HLAT), reparto(PLON, HLON)
    area = R ** 2 * np.radians(0.1) * (np.sin(np.radians(PLAT + 0.05)) - np.sin(np.radians(PLAT - 0.05)))
    area = np.broadcast_to(area[:, None], (265, 310))
    for anio, mes in sorted({(d.year, d.month) for d in dias}):
        ruta, leido = Path(GFAS.format(anio, mes)), {}
        if not ruta.exists():
            continue
        with open(ruta, "rb") as f:
            while (g := ec.codes_grib_new_from_file(f)) is not None:
                corto = ec.codes_get(g, "shortName")
                if corto in ("pm2p5fire", "apt"):
                    d = dt.datetime.strptime(str(ec.codes_get(g, "dataDate")), "%Y%m%d").date()
                    assert ec.codes_get(g, "Ni") == 310 and ec.codes_get(g, "Nj") == 265
                    assert abs(ec.codes_get(g, "latitudeOfFirstGridPointInDegrees") - PLAT[0]) < 1e-6
                    assert ec.codes_get(g, "jScansPositively") == 0 and ec.codes_get(g, "iScansNegatively") == 0
                    assert abs(ec.codes_get(g, "longitudeOfFirstGridPointInDegrees") % 360 - (PLON[0] % 360)) < 1e-6
                    unidad = ec.codes_get(g, "units")
                    assert unidad == ("m" if corto == "apt" else "kg m**-2 s**-1"), unidad
                    v = ec.codes_get_values(g).reshape(265, 310)
                    v[v == ec.codes_get(g, "missingValue")] = np.nan
                    assert (d, corto) not in leido
                    leido[(d, corto)] = v
                ec.codes_release(g)
        for d in dias:
            if (d, "pm2p5fire") in leido and (d, "apt") in leido:
                flujo = np.nan_to_num(leido[(d, "pm2p5fire")], nan=0.0)
                assert flujo.min() >= 0
                Q = flujo * area * 3600.0
                apt = leido[(d, "apt")]
                H = np.clip(np.where(np.isfinite(apt), apt, 0.0), 500.0, 5000.0)
                W[d] = np.stack([Alat @ (Q * np.clip(np.minimum(H, z) - b, 0, None) / H) @ Alon.T
                                 for b, z in zip(BASES, NIVELES)])
                assert np.isclose(W[d].sum(), Q.sum())
    return [d for d in dias if d not in W]


def dias_necesarios(ts):
    a, z = (min(ts) - 120 * H1).date(), (max(ts) - H1).date()
    return [a + dt.timedelta(days=i) for i in range((z - a).days + 1)]


def humo(arg):
    t, base = arg
    try:
        campos = comprobar_cdump(base / t.strftime("%Y%m%d%H") / "cdump", t)
        sin = sorted({a.date() for a, _, _ in campos if a.date() not in W})
        if sin:
            return t, None, "sin_emisiones " + " ".join(map(str, sin))
        h = 0.0
        for a, _, C in campos:
            h += float((W[a.date()] * C).sum())
        return t, 1e9 * h, ""
    except Exception as e:
        return t, None, f"error_lectura {type(e).__name__}: {e}"[:200]


# ---------------- modos ----------------
def revisar():
    ts = llegadas()
    sin_v = [t for t in ts if any(not Path(MET + f).exists() for f in vientos(t))]
    dias = dias_necesarios(ts)
    sin_e = cargar_emisiones(dias)
    print(f"llegadas pedidas {len(ts)} ({ts[0]:%F %H} a {ts[-1]:%F %H}) | sin vientos {len(sin_v)}: "
          f"{[f'{t:%F %H}' for t in sin_v[:5]]}")
    print(f"a correr {len(ts) - len(sin_v)} | archivos de viento distintos {len({f for t in ts for f in vientos(t)})} "
          f"| máx. por corrida {max(len(vientos(t)) for t in ts)}")
    print(f"días GFAS necesarios {len(dias)} ({dias[0]} a {dias[-1]}) | sin GFAS {len(sin_e)} {sin_e[:5]}")


def prueba():
    """Repite llegadas del paso 3 con la lista mínima de vientos y compara cdump y humo."""
    base = N / "pruebas" / "identidad"
    base.mkdir()
    (base / "bdyfiles").symlink_to((N / "runs" / "bdyfiles").resolve())
    muestra = [dt.datetime(2019, 9, d, h) for d, h in
               [(1, 0), (2, 1), (5, 12), (6, 23), (7, 21), (7, 22), (8, 0), (10, 12), (12, 23), (13, 1),
                (14, 22), (15, 0), (19, 23), (20, 1), (21, 21), (21, 23)]]
    with mp.Pool(PROCESOS) as p:
        res = p.map(correr, [(t, base) for t in muestra], chunksize=1)
    assert all(r[1] == "ok" for r in res), res
    assert not cargar_emisiones(dias_necesarios(muestra))
    ref = dict(l.split(",") for l in (P3 / "salidas" / "humo_horario.csv").read_text().split("\n")[1:] if l)
    n_campos = n_humo = 0
    for t in muestra:
        A = cdump.leer(P3 / "runs" / t.strftime("%Y%m%d%H") / "cdump")[3]
        B = cdump.leer(base / t.strftime("%Y%m%d%H") / "cdump")[3]
        igual = len(A) == len(B) and all(a[0] == b[0] and np.array_equal(a[2], b[2]) for a, b in zip(A, B))
        v = f"{humo((t, base))[1]:.6f}"
        n_campos += igual
        n_humo += v == ref[t.strftime("%Y-%m-%d %H:%M")]
        print(f"{t:%F %H}  vientos {len(vientos(t))}  cdump idéntico {igual}  humo {v} (paso 3: {ref[t.strftime('%Y-%m-%d %H:%M')]})")
    print(f"RESULTADO: cdump idénticos {n_campos}/{len(muestra)} | humo idéntico {n_humo}/{len(muestra)}")


def producir():
    candado = open(N / "logs" / "candado", "w")
    fcntl.flock(candado, fcntl.LOCK_EX | fcntl.LOCK_NB)  # una sola instancia
    base, ts, ini = N / "runs", llegadas(), time.time()
    estado = {}
    print(f"{dt.datetime.now():%F %T} inicio: {len(ts)} llegadas", flush=True)
    with mp.Pool(PROCESOS) as p:
        for i, (t, e, det) in enumerate(p.imap_unordered(correr, [(t, base) for t in ts], chunksize=1), 1):
            estado[t] = (e, det)
            if e in ("fallida", "sin_vientos"):
                print(f"  {t:%F %H} {e} {det}", flush=True)
            if i % 500 == 0 or i == len(ts):
                print(f"{dt.datetime.now():%F %T} {i}/{len(ts)} | {(time.time() - ini) / 3600:.2f} h", flush=True)
                if shutil.disk_usage(N).free < 50e9:
                    raise SystemExit("menos de 50 GB libres: se detiene")
    reloj = time.time() - ini

    listas = [t for t in ts if estado[t][0] in ("ok", "ya")]
    sin_e = cargar_emisiones(dias_necesarios(listas))
    print(f"{dt.datetime.now():%F %T} calculando humo; días sin GFAS: {len(sin_e)}", flush=True)
    with mp.get_context("fork").Pool(PROCESOS) as p:
        res = p.map(humo, [(t, base) for t in listas], chunksize=8)
    faltan = {t: f"{e} {det}".strip() for t, (e, det) in estado.items() if e not in ("ok", "ya")}
    faltan.update({t: det for t, v, det in res if v is None})
    serie = [(t, v) for t, v, _ in res if v is not None]
    assert len(serie) + len(faltan) == len(ts)

    S = N / "salidas"
    with open(S / "humo_horario.csv", "w") as f:
        f.write("llegada_utc,humo_ugm3\n")
        for t, v in serie:
            f.write(f"{t:%Y-%m-%d %H:%M},{v:.6f}\n")
    huella = hashlib.sha256((S / "humo_horario.csv").read_bytes()).hexdigest()
    (S / "humo_horario.sha256").write_text(f"{huella}  humo_horario.csv\n")
    with open(S / "faltantes.tsv", "w") as f:
        f.write("llegada_utc\tmotivo\n")
        for t in sorted(faltan):
            f.write(f"{t:%Y-%m-%d %H}\t{faltan[t]}\n")

    ref = dict(l.split(",") for l in (P3 / "salidas" / "humo_horario.csv").read_text().split("\n")[1:] if l)
    nuevo = {f"{t:%Y-%m-%d %H:%M}": f"{v:.6f}" for t, v in serie}
    comunes = [k for k in ref if k in nuevo]
    dif = max((abs(float(ref[k]) - float(nuevo[k])) for k in comunes), default=float("nan"))
    v = np.array([x for _, x in serie])
    resumen = (f"pedidas {len(ts)} | en la serie {len(serie)} | faltantes {len(faltan)}\n"
               f"reloj de HYSPLIT en esta ejecución {reloj / 3600:.2f} h | total {(time.time() - ini) / 3600:.2f} h\n"
               f"humo min {v.min():.3f} mediana {np.median(v):.3f} max {v.max():.3f} µg/m3\n"
               f"frente al paso 3: horas comunes {len(comunes)} de {len(ref)}, idénticas "
               f"{sum(ref[k] == nuevo[k] for k in comunes)}, dif. máx {dif:.6f}\n"
               f"sha256 {huella}\n")
    (S / "resumen.txt").write_text(resumen)
    print(resumen + f"{dt.datetime.now():%F %T} FIN", flush=True)


if __name__ == "__main__":
    {"--revisar": revisar, "--prueba": prueba}.get(sys.argv[1] if len(sys.argv) > 1 else "", producir)()
