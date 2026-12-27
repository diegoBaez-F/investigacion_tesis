#!/usr/bin/env python3
"""Reproduce y coteja la Tabla 13; genera el panel de revisión sin modificar el expediente."""
import argparse
import hashlib
import io
from pathlib import Path
import runpy
import subprocess

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

OUTPUT = Path(__file__).resolve().parent
ROOT = OUTPUT.parents[1]
DOSSIER = ROOT / "CARACTERIZACION_DATOS/MADES/CARACTERIZACION_2022_2026"
TABLE = Path("tablas/13_api_asociaciones_gases_meteo.tsv")
PUBLISHED = "e02a1cb9a0afbc68700d169f15ca84881fd8a8e2"

DRY = "Est. seca (jul.-oct.)"
REST = "Resto del año (nov.-jun.)"
SEPTEMBER = "Septiembre 2024"
BEFORE = ", pre-cambio CO)"
VARIABLES = ["co", "no", "no2", "o3", "so2", "temperature", "relative_humidity", "pressure", "wind_speed"]
LABELS = ["CO", "NO", "NO₂", "O₃", "SO₂", "Temp.", "HR", "Presión", "Viento"]
GROUPS = [("Oizom", SEPTEMBER), ("Oizom", DRY), ("Oizom", REST),
          ("Kunak AirPro", DRY), ("Kunak AirPro", REST),
          ("Thermo Fisher", DRY), ("Thermo Fisher", REST)]
ROW_LABELS = ["Oizom · Sep. 2024", "Oizom · Jul.–oct.", "Oizom · Nov.–jun.",
              "Kunak · Jul.–oct.", "Kunak · Nov.–jun.", "Referencia · Jul.–oct.", "Referencia · Nov.–jun."]
KEY = ["station_id", "covariable", "regimen"]
METRICS = ["n_horas", "spearman_pm25", "pearson_pm25", "p50_covariable", "p90_covariable"]


def git_show(path):
    relative = (DOSSIER / path).relative_to(ROOT)
    return subprocess.check_output(["git", "show", f"{PUBLISHED}:{relative}"], cwd=ROOT)


def sha256(content):
    return hashlib.sha256(content).hexdigest()


def expected_hash(manifest):
    return next(line.split()[0] for line in manifest.decode().splitlines()
                if line.split(maxsplit=1)[1].lstrip("*./") == TABLE.as_posix())


def reproduce(hourly, source):
    window = hourly.loc[hourly.hour_utc.ge("2024-01-01") & hourly.variable.isin(["pm25", *VARIABLES])]
    zero_runs = source["flag_zero_flatlines"]
    rows = []
    for station, series in window.groupby("station_id"):
        wide = series.pivot(index="hour_utc", columns="variable", values="val").sort_index()
        pm = wide["pm25"]
        if station in (1, 2):
            pm = pm.mask(zero_runs(pm.dropna()).reindex(pm.index, fill_value=False))
        if station == 1:
            pm = pm.mask(pm.lt(0))
        dry = wide.index.month.isin([7, 8, 9, 10])
        september = wide.index.strftime("%Y-%m") == "2024-09"
        for variable in VARIABLES:
            if variable not in wide:
                continue
            step = source["OIZOM_CO_STEP_UTC"].get(station) if variable == "co" else None
            regimes = {DRY: dry, REST: ~dry, "Todo (2024-2026)": np.ones(len(wide), dtype=bool)}
            if step is not None:
                pre = wide.index < step
                regimes = {DRY[:-1] + BEFORE: dry & pre, REST[:-1] + BEFORE: ~dry & pre,
                           "Todo (pre-cambio CO)": pre, "Post-cambio CO (2025-2026)": ~pre}
            regimes[SEPTEMBER] = september
            for regime, mask in regimes.items():
                pair = pd.concat([pm, wide[variable]], axis=1).loc[mask].dropna()
                if station == 2 and variable in VARIABLES[:5]:
                    pair = pair.loc[~zero_runs(pair[variable])]
                if len(pair) < 100:
                    continue
                rows.append([station, variable, regime, len(pair),
                             round(pair.pm25.corr(pair[variable], method="spearman"), 4),
                             round(pair.pm25.corr(pair[variable]), 4),
                             round(float(pair[variable].median()), 3), round(float(pair[variable].quantile(.9)), 3),
                             pair.index.min(), pair.index.max(),
                             ",".join(map(str, sorted(set(pair.index.year))))])
    return pd.DataFrame(rows, columns=KEY + METRICS + ["inicio_utc", "fin_utc", "anios_con_pares"])


def summarize(current, published):
    rows = []
    for row_id, (family, regime) in enumerate(GROUPS):
        for variable in VARIABLES:
            exact = regime
            if family == "Oizom" and variable == "co" and regime in (DRY, REST):
                exact = regime[:-1] + BEFORE
            selected = []
            for data in (current, published):
                selected.append(data.loc[data.tecnologia.eq(family) & data.regimen.eq(exact)
                                         & data.covariable.eq(variable) & data.spearman_pm25.notna()])
            now, old = selected
            assert now.station_id.is_unique and old.station_id.is_unique
            stats = now.spearman_pm25
            med, prior = stats.median(), old.spearman_pm25.median()
            rows.append([row_id, family, regime, exact, variable, med, prior, med - prior,
                         stats.min(), stats.max(), now.pearson_pm25.median(), len(now), len(old),
                         ",".join(map(str, now.station_id)), ",".join(map(str, old.station_id)),
                         now.n_horas.min(), now.n_horas.max(), int(now.n_horas.sum()),
                         int(old.n_horas.sum())])
    columns = ["fila", "tecnologia", "regimen_figura", "regimen_tabla_13", "covariable",
               "rho_vigente", "rho_publicado", "delta_rho", "rho_min", "rho_max", "pearson_mediano",
               "n_estaciones", "n_estaciones_publicado", "estaciones", "estaciones_publicado",
               "horas_min_estacion", "horas_max_estacion", "horas_estacion_vigente", "horas_estacion_publicado"]
    return pd.DataFrame(rows, columns=columns)


def figure(summary, thesis_path=None):
    matrix = summary.pivot(index="fila", columns="covariable", values="rho_vigente")[VARIABLES].values
    plt.rcParams.update({"font.family": "DejaVu Sans", "pdf.fonttype": 42})
    thesis = thesis_path is not None
    fig = plt.figure(figsize=(160/25.4, 2.25 if thesis else 3.20))
    ax = fig.add_axes([.252, .135, .642, .77] if thesis else [.252, .245, .65, .56])
    palette = plt.get_cmap("RdBu_r").with_extremes(bad="#e5e6e8")
    image = ax.imshow(matrix, cmap=palette, vmin=-.75, vmax=.75, aspect="auto", interpolation="nearest")
    ax.set_xticks(range(9), LABELS, fontsize=8.2)
    ax.set_yticks(range(7), ROW_LABELS, fontsize=8.5)
    ax.tick_params(axis="both", length=0, pad=4)
    for spine in ax.spines.values():
        spine.set_visible(False)
    for i, j in np.ndindex(matrix.shape):
        value = matrix[i, j]
        label = f"{value:.2f}".replace(".", ",").replace("-", "−") if np.isfinite(value) else "—"
        ax.text(j, i, label, ha="center", va="center", fontsize=8.4,
                color="white" if abs(value) > .47 else "#151515")
    for divider in (2.5, 4.5):
        ax.axhline(divider, color="white", lw=1.2)
    ax.axvline(4.5, color="white", lw=1.3)
    ax.text(2, 1.027, "Gases", ha="center", transform=ax.get_xaxis_transform(), fontsize=8.5, weight="bold")
    ax.text(6.5, 1.027, "Meteorología local", ha="center", transform=ax.get_xaxis_transform(), fontsize=8.5, weight="bold")
    bar_position = [.909, .135, .022, .77] if thesis else [.919, .245, .022, .56]
    bar = fig.colorbar(image, cax=fig.add_axes(bar_position), ticks=[-.75, -.5, 0, .5, .75])
    bar.ax.set_yticklabels(["−0,75", "−0,50", "0", "0,50", "0,75"], fontsize=7.3)
    bar.ax.tick_params(length=2, pad=2)
    if thesis:
        bar.ax.set_title("ρ", fontsize=9, pad=3)
    else:
        fig.text(.025, .935, "Asociaciones horarias de PM₂,₅ por régimen", fontweight="bold", fontsize=11)
        fig.text(.025, .871, "Mediana de Spearman entre estaciones de cada familia · UTC declarado", fontsize=8.8)
        fig.text(.025, .092, "CO en Oizom: tramos previos al cambio de escala.  —  Sin coeficiente disponible.",
                 fontsize=8)
        fig.text(.025, .037, "Gases Kunak: solo Parque Guasú. Referencia: estación de Parque Guasú.", fontsize=8)
    fig.savefig(thesis_path or OUTPUT / "fig_mades_asociaciones_pm25.pdf")
    plt.close(fig)


def main():
    source = runpy.run_path(str(DOSSIER / "scripts/03_bloques_c_d_e_analisis_api.py"))
    cache = source["CACHE_DIR"] / "api_hourly.parquet"
    current_bytes, published_bytes = (DOSSIER / TABLE).read_bytes(), git_show(TABLE)
    assert sha256(current_bytes) == expected_hash((DOSSIER / "SHA256SUMS.txt").read_bytes())
    assert sha256(published_bytes) == expected_hash(git_show("SHA256SUMS.txt"))
    current, published = [pd.read_csv(io.BytesIO(blob), sep="\t") for blob in (current_bytes, published_bytes)]
    hourly = pd.read_parquet(cache)
    hourly["hour_utc"] = pd.to_datetime(hourly.hour_utc, utc=True)
    derived = reproduce(hourly, source)
    pd.testing.assert_frame_equal(current.set_index(KEY)[METRICS].sort_index(),
                                  derived.set_index(KEY)[METRICS].sort_index(),
                                  check_exact=True)
    support = derived[KEY + ["inicio_utc", "fin_utc", "anios_con_pares"]]
    detail = current.merge(support, on=KEY, validate="one_to_one").merge(
        published[KEY + METRICS], on=KEY, how="outer", suffixes=("_vigente", "_publicado"),
        indicator="disponibilidad", validate="one_to_one")
    detail["delta_rho"] = detail.spearman_pm25_vigente - detail.spearman_pm25_publicado
    detail["delta_horas"] = detail.n_horas_vigente - detail.n_horas_publicado
    summary = summarize(current, published)
    detail.to_csv(OUTPUT / "comparacion_por_estacion.tsv", sep="\t", index=False, float_format="%.4f")
    summary.to_csv(OUTPUT / "asociaciones_por_regimen.tsv", sep="\t", index=False, float_format="%.5f")
    figure(summary)
    print(f"Tabla 13 vigente SHA-256: {sha256(current_bytes)}")
    print(f"Tabla 13 publicada SHA-256: {sha256(published_bytes)}")
    print(f"Panel horario SHA-256: {sha256(cache.read_bytes())}")
    print(f"Filas reproducidas: {len(derived)}. Filas comparadas: {len(detail)}. Celdas con rho: {summary.rho_vigente.count()}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figura-tesis", type=Path, help="Genera la versión para el manuscrito desde la tabla verificada.")
    args = parser.parse_args()
    if args.figura_tesis:
        figure(pd.read_csv(OUTPUT / "asociaciones_por_regimen.tsv", sep="\t"), args.figura_tesis)
    else:
        main()
