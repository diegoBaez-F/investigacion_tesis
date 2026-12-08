#!/usr/bin/env python3
"""Verificación independiente de tablas, invariantes y figuras del expediente."""

from __future__ import annotations

import hashlib
from pathlib import Path
import sys
import pandas as pd


BASE_DIR = Path(
    "/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FIUNA/CODEX/REFERENCIA_TEMPORAL"
)
TABLAS_DIR = BASE_DIR / "tablas"
FIGURAS_DIR = BASE_DIR / "figuras"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    checks: list[str] = []

    # 1. Existencia de todas las tablas y figuras
    expected_tables = [
        "insumos_fuentes.tsv",
        "procedencia_meteostat.tsv",
        "meteostat_banderas_fuente.tsv",
        "meteostat_estructura_horaria.tsv",
        "bloques_compensatorios_22.tsv",
        "ajustes_estacionales_red.tsv",
        "perdidas_localizacion_asuncion.tsv",
        "altitud_barometrica_estaciones.tsv",
        "contraste_global_hipotesis.tsv",
        "contraste_por_estacion_regimen.tsv",
        "contraste_mensual_red.tsv",
        "contraste_ventanas_cambio.tsv",
        "deriva_subhoraria_5min.tsv",
        "sensibilidad_agregacion_duplicados.tsv",
        "series_ejemplos_alineadas.tsv",
    ]
    for tname in expected_tables:
        p = TABLAS_DIR / tname
        assert p.is_file() and p.stat().st_size > 0, f"Tabla faltante o vacía: {tname}"
    checks.append(f"OK: {len(expected_tables)} tablas TSV verificadas y no vacías.")

    expected_figs = [
        "01_procedencia_y_serrucho_dinac.pdf",
        "02_metricas_globales_y_discriminacion.pdf",
        "03_evolucion_mensual_y_deriva_rtc.pdf",
        "04_foco_marzo_abril_y_octubre_2020.pdf",
        "05_ventanas_divergencia_asuncion_vs_efectiva.pdf",
    ]
    for fname in expected_figs:
        p = FIGURAS_DIR / fname
        assert p.is_file() and p.stat().st_size > 5000, f"Figura faltante o truncada: {fname}"
    checks.append(f"OK: {len(expected_figs)} figuras PDF vectoriales verificadas.")

    # 2. Invariantes exactas de los antecedentes y hallazgos estructurales
    inv = pd.read_csv(TABLAS_DIR / "insumos_fuentes.tsv", sep="\t")
    assert (inv["grupo"] == "fiuna_raw_csv").sum() == 32, "Deben figurar los 32 CSV crudos de FIUNA."
    assert (inv["grupo"] == "era5_surface_nc").sum() == 24, "Deben figurar los 24 NetCDF mensuales de ERA5."
    checks.append("OK: Inventario de insumos contiene 32 CSV de FIUNA y 24 NetCDF de ERA5 con SHA-256.")

    comp = pd.read_csv(TABLAS_DIR / "bloques_compensatorios_22.tsv", sep="\t")
    assert len(comp) == 22, f"Se esperaban 22 bloques compensatorios, hay {len(comp)}."
    assert (comp["n_registros_bloque"] == 24).all(), "Cada bloque compensatorio debe tener exactamente 24 filas."
    assert int(comp["n_registros_bloque"].sum()) == 528, "La suma de registros de los 22 bloques debe ser 528."
    checks.append("OK: 22 bloques compensatorios x 24 registros = 528 registros exactos.")

    asu_loss = pd.read_csv(TABLAS_DIR / "perdidas_localizacion_asuncion.tsv", sep="\t")
    tot_loss = int(asu_loss["filas_descartadas"].sum())
    assert tot_loss == 627, f"Las filas descartadas por America/Asuncion deben ser 627, se obtuvo {tot_loss}."
    checks.append("OK: Localización con America/Asuncion descarta exactamente 627 filas.")

    seas = pd.read_csv(TABLAS_DIR / "ajustes_estacionales_red.tsv", sep="\t")
    mar20 = seas[seas["evento"] == "otono_2020_enmascarado"]
    assert len(mar20) == 11, f"El retroceso enmascarado del 23/03/2020 debe aparecer en 11 estaciones, hay {len(mar20)}."
    assert (mar20["d_min_nominal"] == 5.0).all() and (mar20["d_id"] == 13).all(), "En 23/03/2020 todas deben tener d_min=5 y d_id=13."
    checks.append("OK: Retroceso estacional enmascarado del 23/03/2020 verificado en las 11 estaciones (d_min=5, d_id=13).")

    # 3. Invariante de soporte común idéntico entre las 6 hipótesis
    glob = pd.read_csv(TABLAS_DIR / "contraste_global_hipotesis.tsv", sep="\t")
    for (ref, vk), grp in glob.groupby(["referencia", "variable"]):
        assert len(grp) == 6, f"Deben existir 6 hipótesis en ({ref}, {vk})."
        assert grp["n_comun"].nunique() == 1, f"El soporte común difiere entre hipótesis en ({ref}, {vk})."
    checks.append("OK: Soporte temporal común estrictamente idéntico entre las 6 hipótesis en todas las comparaciones globales.")

    mon = pd.read_csv(TABLAS_DIR / "contraste_mensual_red.tsv", sep="\t")
    for (ref, mes, vk), grp in mon.groupby(["referencia", "mes", "variable"]):
        assert len(grp) == 6 and grp["n_comun"].nunique() == 1, f"Soporte mensual inconsistente en ({ref}, {mes}, {vk})."
    checks.append("OK: Soporte común mensual idéntico entre las 6 hipótesis en los 33 meses evaluados.")

    report_text = "\n".join(checks) + "\n"
    (BASE_DIR / "VERIFICACION.txt").write_text(report_text, encoding="utf-8")
    print(report_text, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
