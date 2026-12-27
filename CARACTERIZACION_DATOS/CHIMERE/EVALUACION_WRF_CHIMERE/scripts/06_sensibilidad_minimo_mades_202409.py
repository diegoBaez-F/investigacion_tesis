#!/usr/bin/env python3
"""Compara mínimos de 1, 6 y 9 registros por hora en MADES, septiembre de 2024.

No modifica los productos vigentes; escribe tablas/09_mades_minimo_registros_202409.tsv.
El mínimo de 1 equivale a no filtrar.
"""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import netCDF4 as nc
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent


def load(name):
    spec = spec_from_file_location(name[:2], HERE / name)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


wind = load("01_evaluar_wrf_meteorologia.py")
chem = load("02_evaluar_chimere_E01_E10_y_202409.py")
pm = load("05_regenerar_pm25_mades_202409.py")

MINIMOS = (1, 6, 9)
COORDS = {2: (-25.272770, -57.611011), 3: (-25.376899, -57.584752), 4: (-25.333600, -57.513900),
          5: (-25.510050, -54.632652), 6: (-25.442667, -54.628304), 7: (-25.367102, -54.579906)}
RAW = Path("/home/dbaez/tesis/data/mades/raw")


def pm25_rows():
    archived = {}
    for station in range(1, 8):
        data = pd.read_csv(pm.LEGACY / f"mades_chimere_pm25_station_{station:02d}_202409.csv")
        data.index = pd.to_datetime(data["time_utc"], utc=True)
        archived[station] = data["modelled"]
    rows = []
    for minimum in MINIMOS:
        pairs = {s: pm.declared_hourly(s, minimum).to_frame().join(archived[s], how="inner").dropna()
                 for s in archived}
        for station, data in pairs.items():
            rows.append(("PM25", "01-22", f"estacion_{station:02d}", minimum,
                         chem.eval_metrics(data["modelled"].to_numpy(), data["observed"].to_numpy())))
        for window, cutoff in (("01-22", None), ("01-16", pd.Timestamp("2024-09-17", tz="UTC"))):
            for name, stations in (("Asuncion_Central_1_4", (1, 2, 3, 4)), ("CDE_Hernandarias_5_7", (5, 6, 7))):
                data = pd.concat([pairs[s] for s in stations])
                if cutoff is not None:
                    data = data[data.index < cutoff]
                data = data.groupby(level=0).mean()
                rows.append(("PM25", window, name, minimum,
                             chem.eval_metrics(data["modelled"].to_numpy(), data["observed"].to_numpy())))
    return rows


def wind_rows():
    model, cells = {s: [] for s in COORDS}, {}
    for path in sorted(wind.WRF_2024_DIR.glob("wrfout_d01_2024-09-*")):
        with nc.Dataset(path) as ds:
            if not cells:
                lat, lon = ds.variables["XLAT"][0], ds.variables["XLONG"][0]
                cells = {s: np.unravel_index(np.argmin((lat - a) ** 2 + (lon - b) ** 2), lat.shape)
                         for s, (a, b) in COORDS.items()}
            for station, (iy, ix) in cells.items():
                model[station].extend(wind.wrf_derived_point(ds, iy, ix))
    rows = []
    for station, values in model.items():
        wrf = pd.DataFrame(values)
        wrf.index = pd.to_datetime(wrf["datetime_utc"], utc=True)
        wrf = wrf[~wrf.index.duplicated()].sort_index()
        for minimum in MINIMOS:
            data = wind.mades_wind_declared_utc(RAW / str(station), minimum).join(
                wrf[["wspd_ms", "wdir_rot_deg"]], how="inner")
            metrics = wind.scalar_metrics(data["wspd_ms"].to_numpy(dtype=float), data["obs_wspd"].to_numpy(dtype=float))
            n_dir, mae_dir = wind.angular_mae(data["wdir_rot_deg"].to_numpy(dtype=float),
                                              data["obs_wdir"].to_numpy(dtype=float),
                                              data["obs_wspd"].to_numpy(dtype=float))
            metrics.update(n_dir=n_dir, mae_dir_deg=mae_dir)
            rows.append(("viento", "mes", f"estacion_{station:02d}", minimum, metrics))
    return rows


def main():
    table = pd.DataFrame([{"variable": v, "ventana": w, "ambito": a, "minimo_registros": k, **m}
                          for v, w, a, k, m in pm25_rows() + wind_rows()])
    table = table.sort_values(["variable", "ventana", "ambito", "minimo_registros"])
    base = table.groupby(["variable", "ventana", "ambito"])["n"].transform("max")
    table.insert(5, "horas_excluidas", base - table["n"])
    table["n_dir"] = table["n_dir"].astype("Int64")
    table.to_csv(wind.TAB_DIR / "09_mades_minimo_registros_202409.tsv", sep="\t", index=False)
    print(table.to_string(index=False))


if __name__ == "__main__":
    main()
