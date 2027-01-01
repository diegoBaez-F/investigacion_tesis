#!/usr/bin/env python3
"""Extracción de prueba del PM2,5 superficial de CHIMERE en las estaciones MADES.

Reutiliza las funciones del procedimiento original (celdas a 15 km o la más
próxima, nivel 0, asignación a la hora inicial). Lee solo las copias de ../nc.

Además de los registros indexados, lee el registro que cada archivo cortado
contiene en disco pero no declara: su posición se toma de un archivo completo
con la misma disposición. No se interpola.
"""
import importlib.util
import sys
from pathlib import Path

import h5py
import numpy as np
import pandas as pd
import xarray as xr

sys.dont_write_bytecode = True
T = Path(__file__).resolve().parents[1]
NC, OUT = T / "nc", T / "salidas"
ORIG = Path("/opt/apps/chimere/projects/paraguay_fire_2024/10_scripts/chimere/validation/plot_mades_chimere_timeseries.py")

spec = importlib.util.spec_from_file_location("orig", ORIG)
orig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(orig)

PREFIX = "chim_paraguay_fnl_cams_gfas_"
CONTINUACIONES = ["2024090320_4", "2024090404_20", "2024090502_22", "2024090612_12", "2024091906_18"]
CORTADOS = ["2024090400_24", "2024090500_24", "2024090600_24", "2024091900_24"]
PLANTILLA = "2024090200_24"  # día completo, sin cortes


def ruta(tag):
    return NC / f"{PREFIX}{tag}_out.nc"


def mascaras(ds):
    estaciones = pd.read_csv(orig.STATIONS_FILE)
    lat, lon = np.asarray(ds["latitude"].values, float), np.asarray(ds["longitude"].values, float)
    res = {}
    for r in estaciones.itertuples(index=False):
        d = orig.haversine_grid_km(lat, lon, float(r.lat), float(r.lon))
        m = np.isfinite(d) & (d <= orig.RADIUS_KM)
        if not m.any():
            m = np.zeros_like(d, dtype=bool)
            m[np.unravel_index(int(np.nanargmin(d)), d.shape)] = True
        res[int(r.code)] = m
    return res


def serie(pm25, tiempos, masks, tag, origen):
    filas = []
    for code, m in masks.items():
        v = pm25.where(xr.DataArray(m, dims=("y", "x"))).mean(dim=("y", "x"), skipna=True).values
        filas.append(pd.DataFrame({"time_utc": tiempos, "station_code": code, "modelled": v,
                                   "tramo": tag, "registro": origen}))
    return pd.concat(filas)


def chunks(path, var):
    with h5py.File(path, "r") as f:
        i = f[var].id
        info = [i.get_chunk_info(j) for j in range(i.get_num_chunks())]
        return {c.chunk_offset[0]: (c.byte_offset, c.size) for c in info}, f[var].dtype, f[var].shape


def leer_en(path, offset, size, dtype):
    with open(path, "rb") as fh:
        fh.seek(offset)
        b = fh.read(size)
    assert len(b) == size, "registro fuera del archivo"
    return np.frombuffer(b, dtype=dtype)


def registro_no_declarado(tag, var, plantilla=PLANTILLA):
    """Devuelve (índice, matriz 3D) del registro escrito pero no indexado."""
    propios, dtype, shape = chunks(ruta(tag), var)
    molde, dtype_m, _ = chunks(ruta(plantilla), var)
    n = shape[0]
    assert dtype == dtype_m and all(propios[k] == molde[k] for k in range(n)), f"disposición distinta: {tag} {var}"
    marcas, dt, _ = chunks(ruta(plantilla), "time_counter")
    with h5py.File(ruta(tag), "r") as f:
        declaradas = f["time_counter"][:]
    assert len(declaradas) == n and leer_en(ruta(tag), *marcas[n], dt)[0] == declaradas[-1] + 3600, f"marca temporal inesperada: {tag}"
    off, size = molde[n]
    return n, leer_en(ruta(tag), off, size, dtype).reshape(shape[1:])


def main():
    OUT.mkdir(exist_ok=True)
    originales = sorted(p for p in NC.glob(f"{PREFIX}202409??00_24_out.nc") if p.name[len(PREFIX):][:8] <= "20240922")
    tags = [p.name[len(PREFIX):-len("_out.nc")] for p in originales] + CONTINUACIONES
    masks, partes = None, []
    for tag in tags:
        ds = orig.open_chimere([str(ruta(tag))])
        if masks is None:
            masks = mascaras(ds)
        t = pd.DatetimeIndex(pd.to_datetime(ds["time"].values)).floor("h")
        partes.append(serie(ds["PM25"].load(), t, masks, tag, "indexado"))
        if tag in CORTADOS:
            n, datos = registro_no_declarado(tag, "PM25")
            sup = xr.DataArray(datos[0][None], dims=("time", "y", "x"))
            siguiente = pd.DatetimeIndex([t[-1] + pd.Timedelta(hours=1)])
            assert len(t) == n
            partes.append(serie(sup, siguiente, masks, tag, "no declarado"))
        ds.close()
        print("leído", tag, flush=True)
    res = pd.concat(partes).sort_values(["station_code", "time_utc"])
    dup = res.duplicated(["station_code", "time_utc"]).sum()
    assert dup == 0, f"horas repetidas: {dup}"
    res.to_csv(OUT / "modelo_horario_estaciones.csv", index=False)
    print("filas", len(res), "| horas por estación", res.groupby("station_code").size().to_dict())


if __name__ == "__main__":
    main()
