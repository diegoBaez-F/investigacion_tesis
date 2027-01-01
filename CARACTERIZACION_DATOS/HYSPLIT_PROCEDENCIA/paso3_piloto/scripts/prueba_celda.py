"""¿En qué celda cuenta HYSPLIT cada partícula? Compara el volcado de partículas con la salida instantánea."""
import numpy as np, sys
sys.dont_write_bytecode = True
import cdump
base = "../pruebas/celda/"
lats, lons, niv, campos = cdump.leer(base + "cdump")
lin = open(base + "PARDUMP.txt").read().split("\n")[4:]
lin = [l.split() for l in lin if l.strip()]
# cada partícula: cabecera de registro, masa / posición / edad
filas = lin[1:]
assert len(filas) % 3 == 0
pos = np.array([[float(x) for x in filas[i][:3]] for i in range(1, len(filas), 3)])
print("partículas:", len(pos), "| lat", pos[:, 0].min(), pos[:, 0].max(), "| lon", pos[:, 1].min(), pos[:, 1].max(), "| z max", pos[:, 2].max())
V = cdump.volumen(lats, niv)
capa = np.searchsorted(niv, pos[:, 2], side="left")
for nombre, idx in [("centrada en el nodo", lambda x, x0: np.floor((x - x0) / 0.5 + 0.5)), ("nodo en la esquina SO", lambda x, x0: np.floor((x - x0) / 0.5))]:
    H = np.zeros((len(niv), len(lats), len(lons)))
    for (la, lo, z), k in zip(pos, capa):
        if k < len(niv):
            H[k, int(idx(la, lats[0])), int(idx(lo, lons[0]))] += 1
    for t0, t1, c in campos:
        n = c * V * len(pos)
        dif = np.abs(n - H).sum() / H.sum()
        if dif < 0.5 or t1 == max(x[1] for x in campos) or t0 == min(x[0] for x in campos):
            print(f"  {nombre:24s} campo {t0:%d %H}-{t1:%H}: dif. relativa {dif:.4f} | partículas en la malla (salida) {n.sum():.1f}, (volcado) {H.sum():.0f} | recuentos enteros: máx. desvío {np.abs(n-np.round(n)).max():.3f}")
