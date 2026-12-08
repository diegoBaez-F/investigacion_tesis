#!/usr/bin/env python3
"""Etapa 1 y auditoría estructural de relojes en los CSV originales de FIUNA.

Inspecciona en modo estrictamente de solo lectura:
1. Procedencia, metadatos, banderas de fuente (caché local Meteostat 1.6.8),
   estructura horaria SYNOP/METAR y cobertura efectiva de los archivos de
   DINAC/Meteostat y de ERA5 de superficie.
2. Huellas SHA-256 e inventario completo de fuentes crudas y scripts originales.
3. Eventos estructurales de reloj en los 32 CSV crudos de FIUNA (2019-2021):
   - Los 22 bloques compensatorios (08/03/2020 y 14/03/2021, 24 filas c/u = 528 filas).
   - Los 5 ajustes estacionales de toda la red, incluido el retroceso enmascarado
     del 23/03/2020 (d_min = +5 min con d_id = +13 en las 11 estaciones).
   - Las 627 filas descartadas por la localización con America/Asuncion.
   - Presión barométrica local por estación, diferencias de altitud/reducción al
     nivel del mar y valores físicamente fuera de rango.
"""

from __future__ import annotations

from datetime import datetime
import hashlib
from importlib.metadata import version
from pathlib import Path
import numpy as np
import pandas as pd
import pytz
from netCDF4 import Dataset
from meteostat import Hourly, Point, Stations
from meteostat.interface import meteodata, stations, timeseries


BASE_OUT = Path(
    "/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FIUNA/CODEX/REFERENCIA_TEMPORAL"
)
TABLAS_DIR = BASE_OUT / "tablas"

FIUNA_RAW_DIR = Path(
    "/home/dbaez/pm25_ml_experiment/01_data_raw/published/dib_mendeley_pm25_2019_2021/unzip/"
    "Metropolitan Asunción Air Quality Monitoring Proce/data/raw"
)
STATIONS_MASTER_CSV = Path(
    "/home/dbaez/pm25_ml_experiment/01_data_raw/stations_metadata/fiuna/stations_master.csv"
)
DINAC_2019_2020_CSV = Path(
    "/home/dbaez/tesis/data/dinac/raw/dinac_meteostat_asu_2019_2020_hourly.csv"
)
DINAC_2019_2025_CSV = Path(
    "/home/dbaez/tesis/data/dinac/raw/dinac_meteostat_asu_2019_2025_hourly.csv"
)
DINAC_EXPORT_XLSX = Path("/home/dbaez/tesis/data/dinac/raw/export.xlsx")
DINAC_UNTITLED_IPYNB = Path("/home/dbaez/tesis/data/dinac/raw/Untitled.ipynb")
METEOSTAT_86218_NO_MODEL = Path(
    "/home/dbaez/tesis/data/meteostat_2019_2020/estaciones/86218_2019_2020.csv.gz"
)
ERA5_SURFACE_DIR = Path("/home/dbaez/tesis/data/era5/raw/surface")
METEOSTAT_CACHE_DIR = Path("/home/dbaez/.meteostat/cache")

SCRIPT_DINAC_20 = Path("/home/dbaez/tesis/scripts/dinac/download_meteostat.py")
SCRIPT_DINAC_25 = Path(
    "/home/dbaez/pm25_ml_experiment/09_scripts/acquisition/download/download_meteostat_asu_hourly.py"
)
SCRIPT_DINAC_CURATE = Path(
    "/home/dbaez/pm25_ml_experiment/09_scripts/curation/curate_dinac_meteostat_asu_hourly.py"
)
SCRIPT_DINAC_DOMINIO = Path("/home/dbaez/tesis/scripts/dinac/download_meteostat_dominio.py")
SCRIPT_ERA5 = Path("/home/dbaez/tesis/scripts/era5/download_surface.py")

RAW_COLS = ["id", "date", "time", "pm1", "pm25", "pm10", "temp", "hum", "pres", "bat"]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r_earth = 6371.0088
    p1, p2 = np.radians(lat1), np.radians(lat2)
    dp = np.radians(lat2 - lat1)
    dl = np.radians(lon2 - lon1)
    a = np.sin(dp / 2.0) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dl / 2.0) ** 2
    return float(2.0 * r_earth * np.arcsin(np.sqrt(a)))


def resolve_fiuna_raw_dir() -> Path:
    if FIUNA_RAW_DIR.exists():
        return FIUNA_RAW_DIR
    return next(
        Path(
            "/home/dbaez/pm25_ml_experiment/01_data_raw/published/dib_mendeley_pm25_2019_2021/unzip"
        ).rglob("Datos 2020")
    ).parent


def read_fiuna_csv(path: Path, year: int) -> tuple[pd.DataFrame, int]:
    """Lee un CSV crudo de FIUNA sin alterar valores ni asignar zona horaria."""
    first_line = path.open("r", encoding="latin-1").readline()
    sep = ";" if ";" in first_line else ","
    df_all = pd.read_csv(
        path,
        sep=sep,
        header=None,
        names=RAW_COLS,
        dtype=str,
        encoding="latin-1",
        quotechar='"',
    )
    total_physical_rows = len(df_all)
    df_all["csv_line"] = np.arange(1, total_physical_rows + 1)
    for col in ["id", "date", "time", "temp", "hum", "pres"]:
        df_all[col] = df_all[col].str.strip().str.strip('"')

    valid = (
        df_all["date"].notna()
        & df_all["time"].notna()
        & (df_all["date"] != "")
        & (df_all["time"] != "")
    )
    empty_rows = int((~valid).sum())
    df = df_all[valid].copy().reset_index(drop=True)

    fmt = "%d-%m-%Y %H:%M" if year == 2019 else "%d/%m/%Y %H:%M"
    dt = pd.to_datetime(df["date"] + " " + df["time"], format=fmt, errors="coerce")
    if dt.isna().any():
        m = dt.isna()
        dt.loc[m] = pd.to_datetime(
            df.loc[m, "date"] + " " + df["time"].loc[m],
            dayfirst=True,
            errors="coerce",
        )
    df["dt_raw"] = dt
    df["id_num"] = pd.to_numeric(df["id"], errors="coerce")
    df["temp_num"] = pd.to_numeric(df["temp"], errors="coerce")
    df["hum_num"] = pd.to_numeric(df["hum"], errors="coerce")
    df["pres_num"] = pd.to_numeric(df["pres"], errors="coerce")
    return df, empty_rows


def audit_sources_inventory(raw_dir: Path) -> pd.DataFrame:
    rows = []
    # 32 FIUNA CSVs
    for yr in [2019, 2020, 2021]:
        for st_num in range(1, 12):
            p = raw_dir / f"Datos {yr}" / f"Estacion{st_num}.csv"
            if p.exists():
                rows.append(
                    {
                        "grupo": "fiuna_raw_csv",
                        "identificador": f"Estacion{st_num}_{yr}",
                        "ruta": str(p),
                        "bytes": p.stat().st_size,
                        "mtime_iso": datetime.fromtimestamp(p.stat().st_mtime).isoformat(timespec="seconds"),
                        "sha256": sha256_file(p),
                    }
                )
    # Metadatos, DINAC, Meteostat auxiliar y scripts
    extra_files = [
        ("fiuna_metadata", "stations_master", STATIONS_MASTER_CSV),
        ("dinac_meteostat_raw", "dinac_2019_2020_hourly", DINAC_2019_2020_CSV),
        ("dinac_meteostat_raw", "dinac_2019_2025_hourly", DINAC_2019_2025_CSV),
        ("dinac_meteostat_raw", "dinac_export_xlsx_diario", DINAC_EXPORT_XLSX),
        ("dinac_meteostat_raw", "dinac_untitled_ipynb", DINAC_UNTITLED_IPYNB),
        ("meteostat_sin_modelo", "86218_2019_2020_model_false", METEOSTAT_86218_NO_MODEL),
        ("codigo_adquisicion", "script_dinac_2019_2020", SCRIPT_DINAC_20),
        ("codigo_adquisicion", "script_dinac_2019_2025", SCRIPT_DINAC_25),
        ("codigo_adquisicion", "script_curado_dinac", SCRIPT_DINAC_CURATE),
        ("codigo_adquisicion", "script_meteostat_dominio", SCRIPT_DINAC_DOMINIO),
        ("codigo_adquisicion", "script_era5_surface", SCRIPT_ERA5),
    ]
    for grp, ident, p in extra_files:
        if p.exists():
            rows.append(
                {
                    "grupo": grp,
                    "identificador": ident,
                    "ruta": str(p),
                    "bytes": p.stat().st_size,
                    "mtime_iso": datetime.fromtimestamp(p.stat().st_mtime).isoformat(timespec="seconds"),
                    "sha256": sha256_file(p),
                }
            )
    # 24 ERA5 NetCDFs
    for nc_path in sorted(ERA5_SURFACE_DIR.glob("era5_surface_*.nc")):
        rows.append(
            {
                "grupo": "era5_surface_nc",
                "identificador": nc_path.stem,
                "ruta": str(nc_path),
                "bytes": nc_path.stat().st_size,
                "mtime_iso": datetime.fromtimestamp(nc_path.stat().st_mtime).isoformat(timespec="seconds"),
                "sha256": sha256_file(nc_path),
            }
        )
    return pd.DataFrame(rows)


def audit_meteostat_provenance() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Audita procedencia, banderas en caché local y estructura horaria SYNOP/METAR."""
    for mod in (meteodata, stations, timeseries):
        mod.file_in_cache = lambda p, _m: Path(p).is_file()
    for cls in (Hourly, Stations):
        cls.cache_dir = str(METEOSTAT_CACHE_DIR)
        cls.autoclean = False
        cls.max_age = 1

    pt = Point(-25.2399, -57.5191, 101)
    st_sel = pt.get_stations("daily", datetime(2019, 1, 1), datetime(2020, 12, 31, 23), True)
    st_row = st_sel.iloc[0]
    st_id = str(st_sel.index[0])

    df20 = pd.read_csv(DINAC_2019_2020_CSV)
    df25 = pd.read_csv(DINAC_2019_2025_CSV)
    df25_sub20 = df25[df25["time"] <= "2020-12-31 23:00:00"].reset_index(drop=True)
    df_nomodel = pd.read_csv(METEOSTAT_86218_NO_MODEL)

    # Reproducción offline con caché local
    h_point_cache = (
        Hourly(Point(-25.2399, -57.5191, 101), datetime(2019, 1, 1), datetime(2020, 12, 31, 23))
        .fetch()[["temp", "wspd", "wdir", "prcp", "pres"]]
        .reset_index()
    )
    diff_cache_vs_25 = int(
        ((h_point_cache["temp"] != df25_sub20["temp"]).sum())
        + ((h_point_cache["pres"] != df25_sub20["pres"]).sum())
    )
    diff_20_vs_25_temp = int((df20["temp"] != df25_sub20["temp"]).sum())
    diff_20_vs_25_pres = int((df20["pres"] != df25_sub20["pres"]).sum())

    # Banderas de fuente en caché 2019 y 2020
    hf_19 = Hourly(st_id, datetime(2019, 1, 1), datetime(2019, 12, 31, 23), model=True, flags=True).fetch()
    hf_20 = Hourly(st_id, datetime(2020, 1, 1), datetime(2020, 12, 31, 23), model=True, flags=True).fetch()

    flag_rows = []
    for yr, hf in [(2019, hf_19), (2020, hf_20)]:
        for col in ["temp", "pres", "wspd", "wdir", "prcp"]:
            vc = hf[f"{col}_flag"].value_counts(dropna=False).to_dict()
            flag_rows.append(
                {
                    "anio": yr,
                    "variable": col,
                    "total_horas": len(hf),
                    "no_nulos_con_modelo": int(hf[col].notna().sum()),
                    "flag_B_ISD_NOAA": int(vc.get("B", 0)),
                    "flag_D_DWD_SYNOP_METAR": int(vc.get("D", 0)),
                    "flag_E_modelo": int(vc.get("E", 0)),
                    "flag_NA": int(hf[f"{col}_flag"].isna().sum()),
                    "pct_modelo_E": round(100.0 * int(vc.get("E", 0)) / len(hf), 4),
                }
            )
    # 2021 sin caché de banderas local: documentar cobertura efectiva del CSV
    df25_dt = pd.to_datetime(df25["time"])
    sub21 = df25[df25_dt.dt.year == 2021]
    for col in ["temp", "pres", "wspd", "wdir", "prcp"]:
        flag_rows.append(
            {
                "anio": 2021,
                "variable": col,
                "total_horas": len(sub21),
                "no_nulos_con_modelo": int(sub21[col].notna().sum()),
                "flag_B_ISD_NOAA": -1,
                "flag_D_DWD_SYNOP_METAR": -1,
                "flag_E_modelo": -1,
                "flag_NA": -1,
                "pct_modelo_E": np.nan,
            }
        )
    flags_df = pd.DataFrame(flag_rows)

    # Estructura horaria SYNOP (cada 3h) vs METAR (intermedias) en 2019-2021
    d19_21 = df25[df25_dt.dt.year.isin([2019, 2020, 2021])].copy()
    d19_21["utc"] = pd.to_datetime(d19_21["time"])
    d19_21["hour_utc"] = d19_21["utc"].dt.hour
    d19_21["temp_decimal"] = (d19_21["temp"] % 1.0) != 0
    d19_21["pres_decimal"] = (d19_21["pres"] % 1.0) != 0

    hf_19_20 = pd.concat([hf_19, hf_20]).reset_index()
    hf_19_20["hour_utc"] = hf_19_20["time"].dt.hour

    hr_rows = []
    for h in range(24):
        sub_h = d19_21[d19_21["hour_utc"] == h]
        sub_f = hf_19_20[hf_19_20["hour_utc"] == h]
        hr_rows.append(
            {
                "hour_utc": h,
                "es_hora_sinoptica_3h": bool(h % 3 == 0),
                "n_2019_2021": len(sub_h),
                "media_temp_c": round(float(sub_h["temp"].mean()), 4),
                "media_pres_hpa": round(float(sub_h["pres"].mean()), 4),
                "pct_temp_con_decimal": round(100.0 * float(sub_h["temp_decimal"].mean()), 2),
                "pct_pres_con_decimal": round(100.0 * float(sub_h["pres_decimal"].mean()), 2),
                "flag_pres_B_19_20": int((sub_f["pres_flag"] == "B").sum()),
                "flag_pres_D_19_20": int((sub_f["pres_flag"] == "D").sum()),
                "flag_pres_E_19_20": int((sub_f["pres_flag"] == "E").sum()),
            }
        )
    hourly_struct_df = pd.DataFrame(hr_rows)

    # Tabla documentalmente confirmado vs inferido
    props = [
        (
            "script_2019_2020",
            "/home/dbaez/tesis/scripts/dinac/download_meteostat.py",
            "confirmado_documentalmente",
            "Escribe exactamente dinac_meteostat_asu_2019_2020_hourly.csv con columnas temp,wspd,wdir,prcp,pres.",
        ),
        (
            "script_2019_2025",
            "/home/dbaez/pm25_ml_experiment/09_scripts/acquisition/download/download_meteostat_asu_hourly.py",
            "confirmado_documentalmente",
            "Escribe exactamente dinac_meteostat_asu_2019_2025_hourly.csv; curado luego por curate_dinac_meteostat_asu_hourly.py.",
        ),
        (
            "punto_solicitado",
            "Point(-25.2399, -57.5191, 101)",
            "confirmado_documentalmente",
            "Coordenadas físicas del Aeropuerto Internacional Silvio Pettirossi y altitud 101 m en ambos scripts.",
        ),
        (
            "estacion_efectiva_meteostat",
            f"id={st_id} ({st_row['name']}, WMO={st_row['wmo']}, ICAO={st_row['icao']}, lat={st_row['latitude']}, lon={st_row['longitude']}, elev={st_row['elevation']} m, dist={st_row['distance']:.1f} m)",
            "confirmado_documentalmente",
            f"Única estación seleccionada por Point en radio 35 km; reproducción offline coincide en {len(h_point_cache) - diff_cache_vs_25}/{len(h_point_cache)} filas 2019-2020 con el CSV 2019-2025.",
        ),
        (
            "ajuste_termico_altitud",
            "0.0 °C (sin alteración por altitud)",
            "confirmado_documentalmente",
            "En Meteostat 1.6.8 adjust_temp suma 0.6*(elevation - alt)/100; como elevation=101.0 y alt=101, el ajuste es exactamente 0.",
        ),
        (
            "version_meteostat",
            f"1.6.8 en env_asu (reproducción exacta del CSV 2019-2025; {diff_20_vs_25_temp} difs temp y {diff_20_vs_25_pres} difs pres frente a CSV 2019-2020 en flag D)",
            "confirmado_en_entorno_e_inferido_en_corrida",
            "La versión instalada en env_asu es 1.6.8; las diferencias entre feb-2026 y jun-2026 recaen 100% en registros con flag D actualizados en el archivo maestro de Meteostat.",
        ),
        (
            "zona_horaria",
            "UTC (timezone=None en llamada a Hourly)",
            "confirmado_documentalmente",
            "En Meteostat 1.6.8 TimeSeries._load_data solo invoca localize() si timezone is not None; las marcas nativas son UTC.",
        ),
        (
            "uso_datos_modelo",
            "model=True por omisión (en 2019-2020: 138 h temp [0.79%] y 313 h pres [1.78%] con flag E)",
            "confirmado_2019_2020_inferido_conteo_2021",
            f"Confirmado por omisión de model=False, caché de banderas 2019-2020 y contraste con 86218_2019_2020.csv.gz (model=False: {int(df_nomodel['temp'].notna().sum())} temp, {int(df_nomodel['pres'].notna().sum())} pres); para 2021 falta pickle de flags en caché local.",
        ),
        (
            "unidades_y_tipo_presion",
            "temp [°C], pres [hPa reducida al nivel del mar: mezcla SYNOP QFF 0.1 hPa cada 3h + METAR QNH entero 1 hPa], wspd [km/h], wdir [grados], prcp [mm]",
            "confirmado_estructura_inferido_qff_qnh",
            "Unidades documentadas por Meteostat; la alternancia cada 3h entre decimales (flag B, ~83% con decimal) y enteros (flag D, ~97% enteros) con escalón medio ~0.8 hPa evidencia fusión SYNOP QFF / METAR QNH.",
        ),
        (
            "archivos_auxiliares_raw",
            "Untitled.ipynb vacío (72 B); export.xlsx es serie diaria (tavg,tmin,tmax,pres), no horaria",
            "confirmado_documentalmente",
            "Verificado por lectura directa en /home/dbaez/tesis/data/dinac/raw/.",
        ),
    ]
    prov_df = pd.DataFrame(
        props, columns=["propiedad", "valor_determinado", "estatus_epistemico", "evidencia"]
    )
    return prov_df, flags_df, hourly_struct_df


def audit_fiuna_clocks_and_altitudes(
    raw_dir: Path,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Audita bloques compensatorios, ajustes estacionales, pérdidas America/Asuncion y presión/altitud."""
    tz_asu = pytz.timezone("America/Asuncion")
    dinac = pd.read_csv(DINAC_2019_2025_CSV)
    dinac["utc"] = pd.to_datetime(dinac["time"])
    dinac = dinac.set_index("utc").sort_index()

    # Cargar ERA5 media 2019-2020 en sub-caja de Gran Asunción para altitud/presión superficial
    with Dataset(ERA5_SURFACE_DIR / "era5_surface_2020_01.nc") as nc0:
        all_lats = np.asarray(nc0.variables["latitude"][:])
        all_lons = np.asarray(nc0.variables["longitude"][:])
    lat_idx = np.where((all_lats <= -24.5) & (all_lats >= -25.75))[0]
    lon_idx = np.where((all_lons >= -58.0) & (all_lons <= -57.0))[0]
    era_lats = all_lats[lat_idx]
    era_lons = all_lons[lon_idx]

    era_sp_sum = np.zeros((len(era_lats), len(era_lons)), dtype=np.float64)
    era_t2m_sum = np.zeros((len(era_lats), len(era_lons)), dtype=np.float64)
    era_count = 0
    for nc_path in sorted(ERA5_SURFACE_DIR.glob("era5_surface_*.nc")):
        with Dataset(nc_path) as nc:
            sp_sub = np.asarray(
                nc.variables["sp"][:, lat_idx[0] : lat_idx[-1] + 1, lon_idx[0] : lon_idx[-1] + 1]
            )
            t2m_sub = np.asarray(
                nc.variables["t2m"][:, lat_idx[0] : lat_idx[-1] + 1, lon_idx[0] : lon_idx[-1] + 1]
            )
            era_sp_sum += np.mean(sp_sub, axis=0) / 100.0
            era_t2m_sum += np.mean(t2m_sub, axis=0) - 273.15
            era_count += 1
    era_sp_mean_grid = era_sp_sum / era_count
    era_t2m_mean_grid = era_t2m_sum / era_count

    st_meta = pd.read_csv(STATIONS_MASTER_CSV).set_index("station_id")

    comp_rows = []
    seasonal_rows = []
    asu_loss_rows = []
    alt_rows = []

    for st_num in range(1, 12):
        st_name = f"Estacion{st_num}"
        meta_r = st_meta.loc[st_name]
        lat, lon = float(meta_r["latitude"]), float(meta_r["longitude"])
        i_lat = int(np.argmin(np.abs(era_lats - lat)))
        i_lon = int(np.argmin(np.abs(era_lons - lon)))

        all_temp = []
        all_pres = []
        out_of_range_pres = 0
        out_of_range_detail = ""

        for yr in [2019, 2020, 2021]:
            f = raw_dir / f"Datos {yr}" / f"{st_name}.csv"
            if not f.exists():
                continue
            df, empty_n = read_fiuna_csv(f, yr)

            # 1. Pérdidas al localizar con America/Asuncion (vectorizado y exacto)
            loc_asu = df["dt_raw"].dt.tz_localize(tz_asu, ambiguous="NaT", nonexistent="NaT")
            lost_mask = df["dt_raw"].notna() & loc_asu.isna()
            if lost_mask.any():
                lost_dates = df.loc[lost_mask, "dt_raw"].dt.strftime("%Y-%m-%d")
                for d_key, cnt in lost_dates.value_counts().sort_index().items():
                    motivo = (
                        "hora_inexistente_primavera"
                        if "-10-" in d_key
                        else "hora_ambigua_otono"
                    )
                    asu_loss_rows.append(
                        {
                            "estacion": st_name,
                            "st_num": st_num,
                            "anio": yr,
                            "fecha_local": d_key,
                            "motivo": motivo,
                            "filas_descartadas": int(cnt),
                        }
                    )

            # 2. Transiciones en orden de archivo
            d_min = df["dt_raw"].diff().dt.total_seconds() / 60.0
            d_id = df["id_num"].diff()
            disc = d_min - 5.0 * d_id

            # Bloques compensatorios: 2020-03-08 y 2021-03-14
            for tdate in ["2020-03-08", "2021-03-14"]:
                if int(tdate[:4]) != yr:
                    continue
                fwd = df.index[(df["dt_raw"].dt.strftime("%Y-%m-%d") == tdate) & (d_min == 65.0)]
                bwd = df.index[(df["dt_raw"].dt.strftime("%Y-%m-%d") == tdate) & (d_min == -55.0)]
                if len(fwd) == 1 and len(bwd) == 1:
                    i0, i1 = int(fwd[0]), int(bwd[0])
                    blk = df.iloc[i0:i1]
                    comp_rows.append(
                        {
                            "estacion": st_name,
                            "st_num": st_num,
                            "anio": yr,
                            "fecha": tdate,
                            "csv_line_inicio": int(blk.iloc[0]["csv_line"]),
                            "csv_line_fin": int(blk.iloc[-1]["csv_line"]),
                            "n_registros_bloque": len(blk),
                            "marca_previa": str(df.iloc[i0 - 1]["dt_raw"]),
                            "primera_marca_bloque": str(blk.iloc[0]["dt_raw"]),
                            "ultima_marca_bloque": str(blk.iloc[-1]["dt_raw"]),
                            "marca_posterior": str(df.iloc[i1]["dt_raw"]),
                            "id_inicio": int(blk.iloc[0]["id_num"]),
                            "id_fin": int(blk.iloc[-1]["id_num"]),
                            "d_id_entrada": int(d_id.iloc[i0]),
                            "d_id_salida": int(d_id.iloc[i1]),
                        }
                    )

            # 5 Ajustes estacionales de red:
            # (a) Octubre 2019 (+65m, d_id=1 en 2019-10-08; en Est11 tomamos el primer salto neto)
            if yr == 2019:
                cand = df.index[
                    (df["dt_raw"].dt.strftime("%Y-%m-%d") == "2019-10-08") & (d_min == 65.0) & (d_id == 1)
                ]
                if len(cand) >= 1:
                    ix = int(cand[-1])  # En Est11 el salto definitivo es 10:45 -> 11:50 (línea 51213)
                    seasonal_rows.append(
                        _make_seasonal_row(st_name, st_num, yr, "primavera_2019", "+1h_reloj (-1h_offset_UTC)", df, ix, d_min, d_id, disc)
                    )
            # (b) Otoño 2020: retroceso enmascarado el 2020-03-23 (d_min=5, d_id=13, disc=-60)
            if yr == 2020:
                cand_mar = df.index[
                    (df["dt_raw"].dt.strftime("%Y-%m-%d") == "2020-03-23") & (d_min == 5.0) & (d_id == 13)
                ]
                if len(cand_mar) == 1:
                    ix = int(cand_mar[0])
                    seasonal_rows.append(
                        _make_seasonal_row(st_name, st_num, yr, "otono_2020_enmascarado", "-1h_reloj (+1h_offset_UTC)", df, ix, d_min, d_id, disc)
                    )
                # (c) Primavera 2020: +65m, d_id=1 entre 2020-10-02 y 2020-10-06
                cand_oct = df.index[
                    (df["dt_raw"] >= "2020-10-01")
                    & (df["dt_raw"] <= "2020-10-07")
                    & (d_min == 65.0)
                    & (d_id == 1)
                ]
                if len(cand_oct) == 1:
                    ix = int(cand_oct[0])
                    seasonal_rows.append(
                        _make_seasonal_row(st_name, st_num, yr, "primavera_2020", "+1h_reloj (-1h_offset_UTC)", df, ix, d_min, d_id, disc)
                    )
            if yr == 2021:
                # (d) Otoño 2021: 2021-03-29 (-55m, d_id=1)
                cand_m21 = df.index[
                    (df["dt_raw"].dt.strftime("%Y-%m-%d") == "2021-03-29") & (d_min == -55.0) & (d_id == 1)
                ]
                if len(cand_m21) == 1:
                    ix = int(cand_m21[0])
                    seasonal_rows.append(
                        _make_seasonal_row(st_name, st_num, yr, "otono_2021", "-1h_reloj (+1h_offset_UTC)", df, ix, d_min, d_id, disc)
                    )
                # (e) Primavera 2021: 2021-10-04 (+65m, d_id=1)
                cand_o21 = df.index[
                    (df["dt_raw"].dt.strftime("%Y-%m-%d") == "2021-10-04") & (d_min == 65.0) & (d_id == 1)
                ]
                if len(cand_o21) == 1:
                    ix = int(cand_o21[0])
                    seasonal_rows.append(
                        _make_seasonal_row(st_name, st_num, yr, "primavera_2021", "+1h_reloj (-1h_offset_UTC)", df, ix, d_min, d_id, disc)
                    )

            # Estadísticas de presión y valores fuera de rango [900, 1060] hPa
            p_ser = df["pres_num"].dropna()
            t_ser = df["temp_num"].dropna()
            bad_p = p_ser[(p_ser < 900.0) | (p_ser > 1060.0)]
            if len(bad_p) > 0:
                out_of_range_pres += len(bad_p)
                for b_idx in bad_p.index:
                    r_bad = df.loc[b_idx]
                    out_of_range_detail += (
                        f"{yr}:line={int(r_bad['csv_line'])},id={int(r_bad['id_num'])},"
                        f"dt={r_bad['dt_raw']},pres={r_bad['pres_num']}"
                    )
            all_pres.append(p_ser[(p_ser >= 900.0) & (p_ser <= 1060.0)])
            all_temp.append(t_ser)

        p_cat = pd.concat(all_pres) if all_pres else pd.Series(dtype=float)
        t_cat = pd.concat(all_temp) if all_temp else pd.Series(dtype=float)
        dinac_slp_mean = float(dinac.loc["2019-04-01":"2021-12-31", "pres"].mean())
        dinac_t_mean = float(dinac.loc["2019-04-01":"2021-12-31", "temp"].mean())

        if len(p_cat) > 0:
            p_med = float(p_cat.median())
            p_mean = float(p_cat.mean())
            t_mean = float(t_cat.mean())
            # Altitud barométrica implícita respecto del nivel del mar (ecuación hipsométrica)
            t_kelvin = 0.5 * (t_mean + dinac_t_mean) + 273.15
            z_baro_m = float((287.05 * t_kelvin / 9.80665) * np.log(dinac_slp_mean / p_mean))
            diff_vs_dinac_slp = round(p_mean - dinac_slp_mean, 3)
            diff_vs_era5_sp = round(p_mean - float(era_sp_mean_grid[i_lat, i_lon]), 3)
        else:
            p_med = np.nan
            p_mean = np.nan
            t_mean = np.nan
            z_baro_m = np.nan
            diff_vs_dinac_slp = np.nan
            diff_vs_era5_sp = np.nan

        alt_rows.append(
            {
                "estacion": st_name,
                "st_num": st_num,
                "nombre": str(meta_r["name"]),
                "region": str(meta_r["region"]),
                "latitud": round(lat, 6),
                "longitud": round(lon, 6),
                "dist_aeropuerto_sgas_km": round(haversine_km(lat, lon, -25.2399, -57.5191), 2),
                "era5_lat": float(era_lats[i_lat]),
                "era5_lon": float(era_lons[i_lon]),
                "n_pres_validas_900_1060": len(p_cat),
                "n_pres_fuera_rango": out_of_range_pres,
                "detalle_fuera_rango": out_of_range_detail,
                "pres_media_hpa": round(p_mean, 3) if pd.notna(p_mean) else np.nan,
                "pres_mediana_hpa": round(p_med, 3) if pd.notna(p_med) else np.nan,
                "temp_media_c": round(t_mean, 3) if pd.notna(t_mean) else np.nan,
                "dif_media_vs_dinac_slp_hpa": diff_vs_dinac_slp,
                "dif_media_vs_era5_sp_hpa": diff_vs_era5_sp,
                "altitud_barometrica_implicita_m": round(z_baro_m, 1) if pd.notna(z_baro_m) else np.nan,
            }
        )

    return (
        pd.DataFrame(comp_rows),
        pd.DataFrame(seasonal_rows),
        pd.DataFrame(asu_loss_rows),
        pd.DataFrame(alt_rows),
    )


def _make_seasonal_row(
    st_name: str,
    st_num: int,
    yr: int,
    evento: str,
    efecto: str,
    df: pd.DataFrame,
    ix: int,
    d_min: pd.Series,
    d_id: pd.Series,
    disc: pd.Series,
) -> dict[str, object]:
    prev_r = df.iloc[ix - 1]
    cur_r = df.iloc[ix]
    dp = (
        round(float(cur_r["pres_num"] - prev_r["pres_num"]), 2)
        if pd.notna(cur_r["pres_num"]) and pd.notna(prev_r["pres_num"])
        else np.nan
    )
    dt = (
        round(float(cur_r["temp_num"] - prev_r["temp_num"]), 2)
        if pd.notna(cur_r["temp_num"]) and pd.notna(prev_r["temp_num"])
        else np.nan
    )
    return {
        "estacion": st_name,
        "st_num": st_num,
        "anio": yr,
        "evento": evento,
        "efecto_reloj": efecto,
        "csv_line_previa": int(prev_r["csv_line"]),
        "csv_line_nueva": int(cur_r["csv_line"]),
        "marca_previa": str(prev_r["dt_raw"]),
        "marca_nueva": str(cur_r["dt_raw"]),
        "d_min_nominal": float(d_min.iloc[ix]),
        "id_previo": int(prev_r["id_num"]),
        "id_nuevo": int(cur_r["id_num"]),
        "d_id": int(d_id.iloc[ix]),
        "discrepancia_reloj_min": float(disc.iloc[ix]),
        "salto_pres_hpa": dp,
        "salto_temp_c": dt,
    }


def main() -> None:
    TABLAS_DIR.mkdir(parents=True, exist_ok=True)
    raw_dir = resolve_fiuna_raw_dir()

    print("1. Generando inventario y huellas SHA-256 de fuentes...")
    inv_df = audit_sources_inventory(raw_dir)
    inv_df.to_csv(TABLAS_DIR / "insumos_fuentes.tsv", sep="\t", index=False)

    print("2. Auditando procedencia de Meteostat/DINAC y estructura horaria...")
    prov_df, flags_df, hourly_struct_df = audit_meteostat_provenance()
    prov_df.to_csv(TABLAS_DIR / "procedencia_meteostat.tsv", sep="\t", index=False)
    flags_df.to_csv(TABLAS_DIR / "meteostat_banderas_fuente.tsv", sep="\t", index=False)
    hourly_struct_df.to_csv(TABLAS_DIR / "meteostat_estructura_horaria.tsv", sep="\t", index=False)

    print("3. Auditando eventos de reloj, pérdidas America/Asuncion y altitud barométrica...")
    comp_df, seasonal_df, asu_loss_df, alt_df = audit_fiuna_clocks_and_altitudes(raw_dir)
    comp_df.to_csv(TABLAS_DIR / "bloques_compensatorios_22.tsv", sep="\t", index=False)
    seasonal_df.to_csv(TABLAS_DIR / "ajustes_estacionales_red.tsv", sep="\t", index=False)
    asu_loss_df.to_csv(TABLAS_DIR / "perdidas_localizacion_asuncion.tsv", sep="\t", index=False)
    alt_df.to_csv(TABLAS_DIR / "altitud_barometrica_estaciones.tsv", sep="\t", index=False)

    print(
        f"Listo: insumos={len(inv_df)}, bloques_comp={len(comp_df)} (filas={comp_df['n_registros_bloque'].sum()}), "
        f"ajustes_estacionales={len(seasonal_df)}, perdidas_asu={asu_loss_df['filas_descartadas'].sum()}"
    )


if __name__ == "__main__":
    main()
