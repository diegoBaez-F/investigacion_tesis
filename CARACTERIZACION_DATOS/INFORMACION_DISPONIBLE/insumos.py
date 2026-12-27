"""Lectura acotada al desarrollo y reconstrucción de la exposición con latencia nominal."""

from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
from scipy.spatial import cKDTree

START = pd.Timestamp("2019-04-01T00:00:00Z")
STOP = pd.Timestamp("2020-05-01T00:00:00Z")
HOUR = pd.Timedelta(hours=1)
GRID = pd.date_range(START, STOP, freq="h", inclusive="left", name="utc")
STATIONS = list(range(1, 12))
HEIGHTS = (100, 500, 1000)
DELAYS = (3, 6)
EARTH_KM = 6371.0088
ASUNCION = (-25.30, -57.63)
FIRMS_FIELDS = ["datetime_utc", "latitude", "longitude", "frp", "type", "daynight", "bright_ti4"]
PM_PATH = Path("CARACTERIZACION_DATOS/FIUNA/CARACTERIZACION_OBSERVACIONAL_MULTIFRACCION_DESARROLLO_2A/productos/horario_desarrollo_2A.parquet")
WEATHER_PATH = Path("CARACTERIZACION_DATOS/FISICA_ATMOSFERICA_H1/cache/meteo_era5_dinac_hourly_2019_2020.parquet")


def bounded_parquet(path, columns, time, start=START, conditions=()):
    if time not in columns:
        raise ValueError("La columna de tiempo debe poder verificarse tras la lectura")
    filters = [(time, ">=", start), (time, "<", STOP), *conditions]
    result = pq.read_table(path, columns=columns, filters=filters).to_pandas()
    if result.empty or not result[time].between(start, STOP, inclusive="left").all():
        raise ValueError(f"Datos vacíos o fuera del período permitido: {path}")
    return result


def load_fiuna(repo):
    path = repo / PM_PATH
    metadata = pq.ParquetFile(path).metadata
    if not metadata.num_rows:
        raise ValueError("El producto de desarrollo está vacío")
    for i in range(metadata.num_row_groups):
        group = metadata.row_group(i)
        limits = {group.column(j).path_in_schema: group.column(j).statistics
                  for j in range(group.num_columns)}
        if not (limits["inicio_utc"].min >= START and limits["inicio_utc"].max < STOP
                and limits["fin_utc"].max <= STOP):
            raise ValueError("El parquet de FIUNA debe contener solo el período de desarrollo")
    fields = ["inicio_utc", "fin_utc", "estacion", "pm25", "pm25_n", "hum", "hum_n"]
    hourly = bounded_parquet(path, fields, "inicio_utc")
    assert hourly["fin_utc"].eq(hourly["inicio_utc"] + HOUR).all()
    assert not hourly.duplicated(["estacion", "inicio_utc"]).any()
    assert len(hourly) == len(GRID) * len(STATIONS)
    pm = hourly["pm25"].where(hourly["pm25_n"].ge(6) & np.isfinite(hourly["pm25"]))
    humidity = hourly["hum"].where(hourly["hum_n"].ge(6) & np.isfinite(hourly["hum"]))
    pivot = hourly.assign(pm25=pm, hum=humidity).pivot(index="inicio_utc", columns="estacion")
    pm = pivot["pm25"].reindex(index=GRID, columns=STATIONS)
    assert pm.notna().sum().sum() == 96423 and pm[1].count() == 2900
    humidity = pivot["hum"].loc[:, 2:10].median(axis=1).reindex(GRID)
    return pm, humidity


def load_weather(repo, humidity):
    fields = ["datetime_utc", "dinac_wspd_ms", "wind_direction_deg",
              "has_missing_wind_direction", "temperature_c", "pressure_hpa", "era5_blh_m"]
    weather = bounded_parquet(repo / WEATHER_PATH, fields, "datetime_utc")
    weather = weather.set_index("datetime_utc", verify_integrity=True).reindex(GRID)
    speed = weather["dinac_wspd_ms"]
    direction = weather["wind_direction_deg"].mask(weather["has_missing_wind_direction"].fillna(True))
    angle = np.deg2rad(direction)
    return pd.DataFrame({
        "viento": speed,
        "direccion_sen": np.sin(angle).mask(speed.eq(0), 0.0),
        "direccion_cos": np.cos(angle).mask(speed.eq(0), 0.0),
        "temperatura": weather["temperature_c"],
        "presion": weather["pressure_hpa"],
        "humedad": humidity,
        "capa_limite": weather["era5_blh_m"],
    }, index=GRID).shift(1)


def sphere(lat, lon):
    lat, lon = np.deg2rad(lat), np.deg2rad(lon)
    return np.column_stack((np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)))


def distance(a, b):
    return 2 * EARTH_KM * np.arcsin(np.clip(np.linalg.norm(a - b, axis=-1) / 2, 0, 1))


def cumulative_radial(times, xyz, power):
    receptor = sphere(*ASUNCION)[0]
    km = distance(xyz, receptor)
    result = pd.DataFrame(index=GRID)
    left = np.searchsorted(times, (GRID - 24 * HOUR).asi8, side="left")
    for radius in (100, 1000):
        integral = np.r_[0.0, np.cumsum(np.where(km < radius, power, 0.0))]
        for delay in DELAYS:
            right = np.searchsorted(times, (GRID - delay * HOUR).asi8, side="right")
            result[f"radio_{radius}_l{delay}"] = integral[right] - integral[left]
    return result


def route_exposure(paths, fires, xyz, power):
    positions = sphere(paths["latitude"], paths["longitude"])
    from_arrival = paths["age_h"].abs().to_numpy()
    detections = pd.DatetimeIndex(fires["datetime_utc"]).asi8
    detection_hour = pd.DatetimeIndex(fires["datetime_utc"].dt.floor("h")).asi8
    passage = pd.DatetimeIndex(paths["datetime"]).asi8
    arrivals = pd.DatetimeIndex(paths["t0"]).asi8
    by_fire_day = fires.groupby(fires["datetime_utc"].dt.floor("D")).indices
    point_sums = {f"{kind}_l{delay}": np.zeros(len(paths))
                  for delay in DELAYS for kind in ("frp", "ponderada")}
    radius = 2 * np.sin(100 / (2 * EARTH_KM))
    for day, rows in paths.groupby(paths["datetime"].dt.floor("D")).indices.items():
        day_indices = [by_fire_day[d] for d in (day - pd.Timedelta(days=1), day) if d in by_fire_day]
        if not day_indices:
            continue
        candidates = np.concatenate(day_indices)
        tree = cKDTree(xyz[candidates])
        neighbors = tree.query_ball_point(positions[rows], radius, workers=2)
        lengths = np.fromiter(map(len, neighbors), int, count=len(rows))
        if not lengths.sum():
            continue
        point = np.repeat(np.arange(len(rows)), lengths)
        detection = candidates[np.concatenate([np.asarray(ids, dtype=int) for ids in neighbors if len(ids)])]
        step = rows[point]
        in_passage_window = ((detection_hour[detection] >= passage[step] - 24 * HOUR.value)
                             & (detection_hour[detection] <= passage[step]))
        point, detection, step = point[in_passage_window], detection[in_passage_window], step[in_passage_window]
        km = distance(positions[step], xyz[detection])
        weights = np.exp(-km / 50 - from_arrival[step] / 24)
        for delay in DELAYS:
            use = detections[detection] <= arrivals[step] - delay * HOUR.value
            for kind, values in (("frp", power[detection]), ("ponderada", power[detection] * weights)):
                point_sums[f"{kind}_l{delay}"][rows] = np.bincount(
                    point[use], weights=values[use], minlength=len(rows)
                )

    data = paths[["t0", "start_height_m"]].assign(**point_sums)
    result = data.groupby(["t0", "start_height_m"])[list(point_sums)].sum().unstack()
    result.columns = [f"ruta_{int(height)}_{kind}" for kind, height in result.columns]
    return result.reindex(GRID)


def verify_one_route(paths, fires, xyz, power, route, origin, height):
    """Cotejo directo sin índice espacial en una hora de actividad ígnea."""
    arrival = pd.Timestamp(origin)
    selection = paths.loc[paths["t0"].eq(arrival) & paths["start_height_m"].eq(height)]
    assert len(selection) == 49
    for delay in DELAYS:
        pool = (fires["datetime_utc"].ge(arrival - 72 * HOUR)
                & fires["datetime_utc"].le(arrival - delay * HOUR)).to_numpy()
        times = fires.loc[pool, "datetime_utc"].dt.floor("h")
        energies, coordinates = power[pool], xyz[pool]
        total, weighted = 0.0, 0.0
        for step in selection.itertuples(index=False):
            km = distance(sphere(step.latitude, step.longitude), coordinates)
            use = times.between(step.datetime - 24 * HOUR, step.datetime).to_numpy() & (km <= 100)
            total += energies[use].sum()
            weighted += np.sum(energies[use] * np.exp(-km[use] / 50 - abs(step.age_h) / 24))
        np.testing.assert_allclose(route.loc[arrival, [f"ruta_{height}_frp_l{delay}",
                                                      f"ruta_{height}_ponderada_l{delay}"]],
                                   [total, weighted], rtol=1e-12, atol=1e-10)


def build_fire_inputs(curated):
    # Las 72 h previas son contexto de las primeras rutas. Ninguna lectura
    # devuelve registros del período reservado, ni siquiera de meteorología o focos.
    fires = bounded_parquet(curated / "firms_viirs_snpp_curated.parquet", FIRMS_FIELDS,
                            "datetime_utc", START - 72 * HOUR, [("type", "=", 0)])
    fires = fires.drop_duplicates().sort_values("datetime_utc").reset_index(drop=True)
    if not np.isfinite(fires[["latitude", "longitude", "frp"]]).all().all() or fires["frp"].lt(0).any():
        raise ValueError("FIRMS contiene posiciones o potencias no admisibles")
    xyz = sphere(fires["latitude"], fires["longitude"])
    power = fires["frp"].to_numpy()
    routes = bounded_parquet(
        curated / "hysplit_asu_48h.parquet",
        ["t0", "start_height_m", "age_h", "datetime", "latitude", "longitude"], "t0",
    ).reset_index(drop=True)
    assert routes["datetime"].eq(routes["t0"] + pd.to_timedelta(routes["age_h"], unit="h")).all()
    assert routes["age_h"].between(-48, 0).all() and routes["age_h"].mod(1).eq(0).all()
    assert not routes.duplicated(["t0", "start_height_m", "age_h"]).any()
    assert len(routes) == len(GRID) * len(HEIGHTS) * 49
    assert set(routes["start_height_m"]) == set(HEIGHTS)

    radial = cumulative_radial(pd.DatetimeIndex(fires["datetime_utc"]).asi8, xyz, power)
    exposure = route_exposure(routes, fires, xyz, power)
    verify_one_route(routes, fires, xyz, power, exposure, "2019-09-07T18:00:00Z", 500)
    result = radial.join(exposure)
    assert result.notna().all().all() and result.ge(0).all().all()
    for col in result.filter(regex=r"_l3$"):
        assert result[col].ge(result[col.replace("_l3", "_l6")] - 1e-7).all()
    print(f"FIRMS: {len(fires):,} detecciones de vegetación dentro del corte; "
          f"HYSPLIT: {len(routes):,} posiciones. Cotejo directo de ruta completado.", flush=True)
    return result
