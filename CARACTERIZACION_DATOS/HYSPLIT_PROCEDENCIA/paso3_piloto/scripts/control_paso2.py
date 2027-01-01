"""Control: capa 0-100 m de la llegada 2019-09-10 12 frente a la corrida del paso 2."""
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
import cdump  # noqa: E402

N = Path(__file__).resolve().parents[1]
EXE = "/home/dbaez/simulations/engines/hysplit.v5.4.2_x86_64_public/exec/"
P2 = "/home/dbaez/prueba_hysplit_costo_20261227/run/cdump_asu_20190910_12_bwd120"
NUEVA = N / "runs" / "2019091012"


def capa(ruta):
    lats, lons, niv, campos = cdump.leer(ruta)
    assert niv[0] == 100
    return lats, lons, {a: c[0] for a, b, c in campos}


def comparar(titulo, ruta, tol):
    a_lat, a_lon, A = capa(P2)
    b_lat, b_lon, B = capa(ruta)
    ij = [int(np.argmin(np.abs(b_lat - x))) for x in a_lat]
    ii = [int(np.argmin(np.abs(b_lon - x))) for x in a_lon]
    desf = max(np.abs(b_lat[ij] - a_lat).max(), np.abs(b_lon[ii] - a_lon).max())
    assert desf <= tol, desf
    horas = sorted(A)
    assert horas == sorted(B)
    a = np.stack([A[h] for h in horas])
    b = np.stack([B[h][np.ix_(ij, ii)] for h in horas])
    print(f"== {titulo}\n   celdas comunes {len(ij)}x{len(ii)}, horas {len(horas)}, desfase máx. entre nodos {desf:.3f}°")
    nz = (a > 0) | (b > 0)
    r = np.corrcoef(a[nz], b[nz])[0, 1]
    print(f"   suma paso 3 / suma paso 2 = {b.sum() / a.sum():.4f} | r (celdas-hora no nulas) = {r:.4f}")
    print(f"   máx |dif| = {np.abs(a - b).max():.3e} (máx paso 2 = {a.max():.3e}) | celdas-hora idénticas: {100 * np.isclose(a[nz], b[nz], rtol=1e-5, atol=0).mean():.1f}%")
    A2, B2 = a.sum(axis=0), b.sum(axis=0)
    print(f"   huella acumulada de 120 h: r = {np.corrcoef(A2.ravel(), B2.ravel())[0, 1]:.4f}")


def alineada():
    """Corrida de diagnóstico: misma configuración del paso 3 con nodos de latitud iguales a los del paso 2."""
    d = N / "pruebas" / "alineada"
    d.mkdir()
    lin = (NUEVA / "CONTROL").read_text().split("\n")
    i = lin.index("-17.5 -57.5")
    lin[i] = "-17.605 -57.5"
    (d / "CONTROL").write_text("\n".join(lin))
    (d / "SETUP.CFG").write_text((NUEVA / "SETUP.CFG").read_text())
    with open(d / "hycs_std.log", "w") as log:
        subprocess.run([EXE + "hycs_std"], cwd=d, stdout=log, stderr=subprocess.STDOUT, check=True)
    return d / "cdump"


def validar_lector():
    d = N / "pruebas" / "con2asc"
    d.mkdir()
    subprocess.run([EXE + "con2asc", f"-i{NUEVA / 'cdump'}", "-s", "-d"], cwd=d, capture_output=True, check=True)
    archivos = [p for p in d.iterdir() if p.is_file()]
    txt = max(archivos, key=lambda p: p.stat().st_size)
    lin = txt.read_text().split("\n")
    print("== lector propio frente a con2asc\n   cabecera:", lin[0].strip()[:120])
    lats, lons, niv, campos = cdump.leer(NUEVA / "cdump")
    total_txt = np.zeros(len(niv))
    for l in lin[1:]:
        if l.strip():
            total_txt += np.array([float(x) for x in l.replace(",", " ").split()[-len(niv):]])
    total_mio = np.stack([c for _, _, c in campos]).sum(axis=(0, 2, 3))
    print("   suma por nivel, cociente propio/con2asc:", np.round(total_mio / total_txt, 5))


if __name__ == "__main__":
    comparar("como se pidió: celda más cercana (mallas del paso 2 y 3)", NUEVA / "cdump", 0.106)
    comparar("diagnóstico: nodos alineados", alineada(), 1e-3)
    validar_lector()
