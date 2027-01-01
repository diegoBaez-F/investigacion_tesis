"""Recorta de CHIMERE y WRF el recuadro de Asunción. Solo lee las salidas originales.

uso: extraer.py DESTINO [--wrf-raiz RUTA]  (procesa los días cuyos archivos estén en este nodo)
"""
import csv, datetime as dt, glob, os, sys
import multiprocessing as mp
import netCDF4 as nc
import numpy as np

P = "/opt/apps/chimere/projects/paraguay_fire_2024/"
CH = P + "08_chimere_runs_2019_2020/chim_paraguay_fnl_cams_gfas_{}00_24_{}.nc"
WRF = P + "06_wrf/WRF_EPISODIC_2019_2020"
J0, J1, I0, I1 = 72, 83, 114, 125          # celdas [J0:J1, I0:I1]
NA = 6.02214e23
MM = {"PPM_fin": 100.0, "OCAR_fin": 100.0, "BCAR_fin": 100.0, "H2SO4_fin": 96.0}
ESP_DEP = "BCAR DUST OCAR PPM AnA1D AnBmP BiA1D BiBmP ISOPA1 H2SO4 HNO3 NH3".split()
EPISODIOS = {  # inicio, fin exclusivo (E03 termina antes: el día 12 es el arranque de E04)
    "E01": ("2019-07-19", "2019-07-26"), "E02": ("2019-08-19", "2019-08-29"), "E03": ("2019-09-06", "2019-09-12"),
    "E04": ("2019-09-12", "2019-09-20"), "E05": ("2019-09-27", "2019-10-04"), "E06": ("2019-10-30", "2019-11-06"),
    "E07": ("2019-12-17", "2019-12-24"), "E08": ("2019-12-28", "2020-01-04"), "E09": ("2020-02-05", "2020-02-12"),
    "E10": ("2020-03-02", "2020-03-19"), "E11": ("2020-07-27", "2020-08-03"), "E12": ("2020-08-24", "2020-08-31"),
    "E13": ("2020-09-02", "2020-10-05"), "E14": ("2020-10-11", "2020-10-18"), "E15": ("2020-11-20", "2020-11-27"),
}


def dias(ep):
    a, z = (dt.date.fromisoformat(x) for x in EPISODIOS[ep])
    return [a + dt.timedelta(days=i) for i in range((z - a).days)]


def caja(v, extra_i=0, extra_j=0):
    return np.ma.filled(v[..., J0:J1 + extra_j, I0:I1 + extra_i], np.nan).astype("float32")


def tiempos(d):
    return np.array(["".join(c for c in b"".join(x).decode() if c.isdigit())[:10] for x in d["Times"][:]])


def chimere(ep, dia, destino):
    s = dia.strftime("%Y%m%d")
    o = nc.Dataset(CH.format(s, "out"))
    out = {"t": np.array(["".join(c for c in str(x) if c.isdigit())[:10] for x in
                          (o["Times"][:].astype("int64") if o["Times"].dtype.kind == "f" else o["Times"][:])]),
           "pm25": caja(o["PM25"]), "airm": caja(o["airm"]), "usta": caja(o["usta"]),
           "lat": caja(o["nav_lat"]), "lon": caja(o["nav_lon"]), "a": o["a_vcoord"][:], "b": o["b_vcoord"][:]}
    for nombre, tipo in (("e_antr", "aem"), ("e_inc", "fem")):
        d = nc.Dataset(CH.format(s, tipo))
        out[nombre] = sum(caja(d[sp]).sum(axis=1) * (mm / NA * 1e4) for sp, mm in MM.items() if sp in d.variables)  # g/m2/s
    d = nc.Dataset(CH.format(s, "dem"))
    out["e_polvo"] = caja(d["eDUST"])[:, :7].sum(axis=1)  # g/m2/s, tamaños hasta 2,5 um
    d = nc.Dataset(CH.format(s, "dep"))
    out["t_dep"] = np.array(["".join(c for c in str(int(x) if not isinstance(x, (str, bytes)) else x) if c.isdigit())[:10]
                             for x in d["Times"][:]])
    for clase in ("DRY", "WET"):
        out["dep_" + clase] = sum(caja(d[f"{sp}_aerbin{clase}"])[:, :7].sum(axis=1) for sp in ESP_DEP) * 1e4  # g/m2 en 6 h
    np.savez_compressed(f"{destino}/chim_{ep}_{s}.npz", **out)


def wrf(ep, dia, ruta, destino):
    d = nc.Dataset(ruta)
    t = np.array(["".join(c for c in b"".join(x).decode() if c.isdigit())[:10] for x in np.ma.filled(d["Times"][:], b"")])
    out = {"t": t, "p": caja(d["P"]) + caja(d["PB"]), "ps": caja(d["PSFC"]),
           "u": caja(d["U"], extra_i=1), "v": caja(d["V"], extra_j=1),
           "mx": caja(d["MAPFAC_M"]), "muy": caja(d["MAPFAC_UY"], extra_i=1), "mvx": caja(d["MAPFAC_VX"], extra_j=1),
           "lat": caja(d["XLAT"])[0], "lon": caja(d["XLONG"])[0], "dx": d.DX}
    np.savez_compressed(f"{destino}/wrf_{ep}_{dia:%Y%m%d}.npz", **out)


def tarea(a):
    try:
        (chimere if a[0] == "chim" else wrf)(*a[1:])
        return a[0], a[1], a[2], ""
    except Exception as e:
        return a[0], a[1], a[2], f"{type(e).__name__}: {e}"[:200]


if __name__ == "__main__":
    destino = sys.argv[1]
    raiz = sys.argv[sys.argv.index("--wrf-raiz") + 1] if "--wrf-raiz" in sys.argv else WRF
    procesos = int(os.environ.get("PROCESOS", "8"))
    trabajos = []
    for ep in EPISODIOS:
        D = dias(ep)
        for d in D:
            s = d.strftime("%Y%m%d")
            if os.path.exists(CH.format(s, "out")) and not os.path.exists(f"{destino}/chim_{ep}_{s}.npz"):
                trabajos.append(("chim", ep, d, destino))
        for d in D + [D[-1] + dt.timedelta(days=1)]:
            f = glob.glob(f"{raiz}/{ep}_*/run/wrfout_d01_{d:%Y-%m-%d}_00*00*00")
            if f and not os.path.exists(f"{destino}/wrf_{ep}_{d:%Y%m%d}.npz"):
                trabajos.append(("wrf", ep, d, f[0], destino))
    with mp.Pool(procesos) as p:
        res = p.map(tarea, trabajos, chunksize=1)
    mal = [r for r in res if r[3]]
    print(f"tareas {len(res)} | con error {len(mal)}")
    for r in mal[:20]:
        print("  ", r[0], r[1], r[2], r[3])
