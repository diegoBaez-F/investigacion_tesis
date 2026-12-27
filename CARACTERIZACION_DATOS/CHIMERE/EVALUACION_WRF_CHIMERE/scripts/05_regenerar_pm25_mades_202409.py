#!/usr/bin/env python3
"""Reconstruye PM2,5 MADES y conserva el soporte CHIMERE archivado de septiembre."""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = Path("/home/dbaez/tesis/data/mades/raw")
PROJECT = Path("/opt/apps/chimere/projects/paraguay_fire_2024")
LEGACY = (PROJECT / "argencon/export_debian_pm25_20240901_20240916_20261119"
          / "04_data_processed/validation/chemistry/pm25")
PRODUCTS = ROOT / "productos" / "202409"
START = pd.Timestamp("2024-09-01 00:00Z")
END = pd.Timestamp("2024-10-01 00:00Z")
# Registros mínimos por hora en series subhorarias. Las series horarias no se filtran.
MIN_REGISTROS = 6


def declared_hourly(station, minimum=MIN_REGISTROS):
    """Media horaria en UTC; `minimum` solo actúa sobre series subhorarias."""
    if station == 1:
        series = pd.read_excel(RAW / "PArque guasu 2024 (2).xlsx", header=None,
                               skiprows=3, usecols=[0, 5], index_col=0).iloc[:, 0]
        # El libro no tiene offset. Las marcas se interpretan como hora civil de
        # Paraguay, como en la exportación documentada (122 pares originales).
        index = pd.DatetimeIndex(series.index).tz_localize("America/Asuncion", ambiguous="NaT", nonexistent="NaT")
    else:
        series = pd.read_parquet(RAW / str(station) / "pm25_2024.parquet")["pm25"]
        index = pd.DatetimeIndex(series.index)
        if index.tz is None:
            raise ValueError(f"PM2,5 sin offset declarado en estación {station}")
    series.index = index.tz_convert("UTC")
    series = series[(series.index >= START) & (series.index < END)].dropna()
    if series.index.has_duplicates:
        raise ValueError(f"Marcas PM2,5 repetidas en septiembre, estación {station}")
    bins = series.sort_index().resample("h")
    hourly = bins.mean().dropna()
    if series.index.to_series().sort_values().diff().median() < pd.Timedelta(hours=1):
        hourly = hourly[bins.size().reindex(hourly.index) >= minimum]
    return hourly.rename("observed")


def main():
    paired_dir = PRODUCTS / "pm25_pares"
    paired_dir.mkdir(parents=True, exist_ok=True)
    all_obs = []
    coverage = []
    for station in range(1, 8):
        f = LEGACY / f"mades_chimere_pm25_station_{station:02d}_202409.csv"
        archived = pd.read_csv(f)
        archived.index = pd.to_datetime(archived["time_utc"], utc=True)
        if not archived.index.is_unique or not archived.index.equals(archived.index.floor("h")):
            raise ValueError(f"Serie CHIMERE archivada con marcas inválidas: {f}")
        unfiltered = declared_hourly(station, minimum=1)
        obs = declared_hourly(station)
        # El enlace por valor comprueba procedencia. El emparejamiento nuevo
        # usa solo los instantes de origen y no aplica esta diferencia.
        link = archived["observed"].copy()
        if station != 1:
            link.index = link.index - pd.Timedelta(hours=1)
        compatible = np.isclose(link, unfiltered.reindex(link.index), rtol=0, atol=1e-8)
        if not compatible.all():
            raise ValueError(f"No se reproduce la procedencia horaria de estación {station}")
        label = archived["station_name"].iloc[0]
        pairs = obs.to_frame().join(archived["modelled"], how="inner").dropna()
        unfiltered_pairs = unfiltered.to_frame().join(archived["modelled"], how="inner").dropna()
        pairs.insert(0, "variable", "PM25")
        pairs.insert(0, "station_name", label)
        pairs.insert(0, "station_code", station)
        pairs.to_csv(paired_dir / f.name, index_label="time_utc")
        all_obs.append(obs.to_frame().assign(station_code=station, station_name=label))
        coverage.append({"station_code": station, "observaciones_mes": len(obs),
                         "horas_modeladas_recuperadas": len(archived),
                         "pares_utc": len(pairs), "inicio_pares": pairs.index.min(),
                         "fin_pares": pairs.index.max(), "enlaces_archivados_verificados": int(compatible.sum()),
                         "horas_excluidas_mes": len(unfiltered) - len(obs),
                         "pares_excluidos": len(unfiltered_pairs) - len(pairs)})
    pd.concat(all_obs).to_csv(PRODUCTS / "mades_pm25_observado_horario_202409.csv", index_label="time_utc")
    pd.DataFrame(coverage).to_csv(ROOT / "tablas" / "08_pm25_cobertura_utc_202409.tsv", sep="\t", index=False)


if __name__ == "__main__":
    main()
