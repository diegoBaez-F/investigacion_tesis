"""Lector del archivo binario de concentración de HYSPLIT (big-endian, registros Fortran)."""
import datetime as dt
import struct

import numpy as np


def _registros(ruta):
    with open(ruta, "rb") as f:
        datos = f.read()
    p = 0
    while p < len(datos):
        n = struct.unpack(">i", datos[p:p + 4])[0]
        yield datos[p + 4:p + 4 + n]
        assert struct.unpack(">i", datos[p + 4 + n:p + 8 + n])[0] == n, "registro corrupto"
        p += 8 + n


def _fecha(y, m, d, h, mi):
    return dt.datetime(2000 + y if y < 100 else y, m, d, h, mi)


def leer(ruta):
    """Devuelve (latitudes, longitudes, niveles, [(t_menor, t_mayor, conc[nivel, lat, lon])])."""
    r = _registros(ruta)
    cab = next(r)
    nloc, comprimido = struct.unpack(">2i", cab[24:32])
    for _ in range(nloc):
        next(r)
    nlat, nlon = struct.unpack(">2i", (b := next(r))[:8])
    dlat, dlon, lat0, lon0 = struct.unpack(">4f", b[8:24])
    b = next(r)
    nlev = struct.unpack(">i", b[:4])[0]
    niveles = list(struct.unpack(f">{nlev}i", b[4:4 + 4 * nlev]))
    npol = struct.unpack(">i", next(r)[:4])[0]
    assert npol == 1
    campos = []
    for ini in r:
        fin = next(r)
        a = _fecha(*struct.unpack(">5i", ini[:20]))
        z = _fecha(*struct.unpack(">5i", fin[:20]))
        conc = np.zeros((nlev, nlat, nlon))
        for k in range(nlev):
            b = next(r)
            assert struct.unpack(">i", b[4:8])[0] == niveles[k]
            if comprimido:
                n = struct.unpack(">i", b[8:12])[0]
                if n:
                    x = np.frombuffer(b[12:12 + 8 * n], dtype=np.dtype([("i", ">i2"), ("j", ">i2"), ("c", ">f4")]))
                    conc[k, x["j"].astype(int) - 1, x["i"].astype(int) - 1] = x["c"]
            else:
                conc[k] = np.frombuffer(b[8:], dtype=">f4").reshape(nlat, nlon)
        campos.append((min(a, z), max(a, z), conc))
    lats = lat0 + dlat * np.arange(nlat)
    lons = lon0 + dlon * np.arange(nlon)
    return lats, lons, niveles, campos


def volumen(lats, niveles, dlat=0.5, dlon=0.5, radio=6371200.0):
    """Volumen de cada celda (centrada en el nodo) por capa, en m3: [nivel, lat, 1]."""
    area = radio ** 2 * np.radians(dlon) * (np.sin(np.radians(lats + dlat / 2)) - np.sin(np.radians(lats - dlat / 2)))
    espesor = np.diff([0] + list(niveles))
    return espesor[:, None, None] * area[None, :, None]
