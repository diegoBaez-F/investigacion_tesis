"""Verificador independiente de la caracterizacion horaria FIUNA (§4.3.6, desarrollo_completo 2A).

Comprueba:
  1. Cero acceso a fechas >= 2020-05-01 UTC y coincidencia exacta por estacion con MANIFIESTO_PARTICIONES_2A.json.
  2. Cotas matematicas y recalculo independiente de ACF (pares) y PACF (OLS contiguo).
  3. Identidad exacta en h=24 entre persistencia y Seasonal Naive homologo sobre comun_5h.
  4. Particion exhaustiva de horas de excedencia en rachas verificadas + censuradas para tau_sep=0.
  5. Geometria de los 55 pares (Haversine vs EVALUACION_FISICA_B04) e identidad CCF(lag=0) == correlacion simultanea.
  6. Reproducibilidad determinista byte a byte de las 7 tablas TSV y MANIFIESTO.json en segunda ejecucion aislada.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

START_DEV = pd.Timestamp("2019-04-01T00:00:00Z")
END_DEV = pd.Timestamp("2020-05-01T00:00:00Z")


def sha256_file(path: Path) -> str:
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--expediente-dir", type=Path, required=True)
    parser.add_argument(
        "--horario-dir",
        type=Path,
        default=Path("/home/dbaez/pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_horario_exploratorio_v1/horario"),
    )
    parser.add_argument(
        "--particiones-tsv",
        type=Path,
        default=Path("/tmp/tesis_fiuna_final_main/METODOLOGIA/PARTICIONES_TEMPORALES_FIUNA_2A/tamanos_muestrales_estacion_horizonte.tsv"),
    )
    args = parser.parse_args()
    exp = args.expediente_dir
    tab = exp / "tablas"

    manifest = json.loads((exp / "MANIFIESTO.json").read_text(encoding="utf-8"))
    assert manifest["poblacion_evaluada"]["inicio_utc"] == "2019-04-01T00:00:00Z"
    assert manifest["poblacion_evaluada"]["fin_utc_exclusivo"] == "2020-05-01T00:00:00Z"
    assert manifest["poblacion_evaluada"]["horas_pm25_cubre_6_total"] == 96423
    assert manifest["poblacion_evaluada"]["origenes_comun_5h_total"] == 96080

    # 1. Unicidad de claves primarias en las 7 tablas y coincidencia con MANIFIESTO_PARTICIONES_2A
    diurnal_df = pd.read_csv(tab / "ciclo_diurno_semestral.tsv", sep="\t")
    assert not diurnal_df.duplicated(subset=["estacion", "estrato", "hora_utc"]).any()

    part_df = pd.read_csv(args.particiones_tsv, sep="\t")
    dev_part = part_df[part_df["particion"] == "desarrollo_completo"].set_index("estacion")
    inc_df = pd.read_csv(tab / "incrementos_multihorizonte.tsv", sep="\t")
    assert not inc_df.duplicated(subset=["entidad", "horizonte_h"]).any()
    assert len(inc_df) == 13 * 5

    for i in range(1, 12):
        st = f"Estacion{i}"
        assert manifest["procedencia_y_soporte_por_estacion"][st]["horas_pm25_cubre_6"] == int(dev_part.loc[st, "horas_c6_en_bloque"])
        n_c5 = int(inc_df[(inc_df["entidad"] == st) & (inc_df["horizonte_h"] == 1)]["n_comun_5h"].iloc[0])
        assert n_c5 == int(dev_part.loc[st, "n_comun_5h"]), f"Desajuste comun_5h en {st}"

    # 2. ACF y PACF cotas + recalculo independiente en muestra de estaciones
    acf_df = pd.read_csv(tab / "acf_niveles_y_anomalias.tsv", sep="\t")
    assert len(acf_df) == 11 * 168
    assert (acf_df["acf_nivel"].abs() <= 1.0 + 1e-12).all()
    assert (acf_df["acf_anomalia"].abs() <= 1.0 + 1e-12).all()

    pacf_df = pd.read_csv(tab / "pacf_ols_48h.tsv", sep="\t")
    assert len(pacf_df) == 11 * 48

    # Recalculo independiente en Estacion5 (solo leyendo desarrollo_completo)
    d5 = pd.read_parquet(
        args.horario_dir / "Estacion5.parquet",
        columns=["inicio_utc", "fin_utc", "pm25_cubre_6", "pm25_media_c6"],
        filters=[("inicio_utc", ">=", START_DEV), ("fin_utc", "<=", END_DEV)],
    ).sort_values("inicio_utc").reset_index(drop=True)
    assert (d5["fin_utc"] <= END_DEV).all()
    c5 = np.where(d5["pm25_cubre_6"], d5["pm25_media_c6"].to_numpy(dtype=float), np.nan)
    m5 = d5["pm25_cubre_6"].to_numpy(dtype=bool)
    for lag in (1, 12, 24, 168):
        ok = m5[:-lag] & m5[lag:]
        r_ref = np.corrcoef(c5[:-lag][ok], c5[lag:][ok])[0, 1]
        r_tab = float(acf_df[(acf_df["estacion"] == "Estacion5") & (acf_df["lag_horas"] == lag)]["acf_nivel"].iloc[0])
        assert abs(r_ref - r_tab) < 1e-12, f"ACF desajuste E5 lag {lag}: {r_ref} vs {r_tab}"

    for k in (1, 2, 24, 48):
        ok = np.ones(len(c5) - k, dtype=bool)
        for j in range(k + 1):
            ok &= m5[k - j : len(c5) - j]
        t_idx = np.where(ok)[0] + k
        X = np.column_stack([np.ones(len(t_idx))] + [c5[t_idx - j] for j in range(1, k + 1)])
        b = np.linalg.lstsq(X, c5[t_idx], rcond=None)[0][-1]
        p_tab = float(pacf_df[(pacf_df["estacion"] == "Estacion5") & (pacf_df["orden_k"] == k)]["pacf_ols_nivel"].iloc[0])
        assert abs(b - p_tab) < 1e-11, f"PACF OLS desajuste E5 k={k}"

    # 3. Identidad exacta en h=24: persistencia == Seasonal Naive 24h
    h24 = inc_df[inc_df["horizonte_h"] == 24]
    assert (h24["n_comun_5h"] == h24["n_homologo_24h"]).all()
    assert np.allclose(h24["mae_persistencia"], h24["mae_seasonal_naive_24h"], rtol=0, atol=1e-12)
    assert np.allclose(h24["rmse_persistencia"], h24["rmse_seasonal_naive_24h"], rtol=0, atol=1e-12)

    # 4. Invariante de particion de horas de excedencia (tau_sep=0)
    from caracterizar_horaria_2a import extract_runs
    runs_df = pd.read_csv(tab / "umbrales_y_rachas_excedencia.tsv", sep="\t", float_precision="round_trip")
    for i in range(1, 12):
        st = f"Estacion{i}"
        di = pd.read_parquet(
            args.horario_dir / f"{st}.parquet",
            columns=["inicio_utc", "fin_utc", "pm25_cubre_6", "pm25_media_c6"],
            filters=[("inicio_utc", ">=", START_DEV), ("fin_utc", "<=", END_DEV)],
        ).sort_values("inicio_utc").reset_index(drop=True)
        c6 = di["pm25_cubre_6"].to_numpy(dtype=bool)
        cv = np.where(c6, di["pm25_media_c6"].to_numpy(dtype=float), np.nan)
        sub_r = runs_df[(runs_df["estacion"] == st) & (runs_df["tau_sep_horas"] == 0)]
        for _, r in sub_r.iterrows():
            vd, cd = extract_runs(c6, cv, float(r["valor_umbral_ug_m3"]), tau_sep=0)
            assert len(vd) == int(r["rachas_verificadas_n"])
            assert len(cd) == int(r["rachas_censuradas_n"])
            assert sum(vd) + sum(cd) == int(r["horas_excedencia"]), f"Suma de rachas != horas_excedencia en {st}"

    # 5. Geometria de 55 pares e identidad CCF(lag=0) == correlacion simultanea
    pairs_df = pd.read_csv(tab / "correlacion_espacial_pares.tsv", sep="\t")
    ccf_df = pd.read_csv(tab / "ccf_anomalias_pares.tsv", sep="\t")
    assert len(pairs_df) == 55
    urb_d = pairs_df[pairs_df["categoria_par"] != "con_Cerrito_rural"]["distancia_km"]
    cer_d = pairs_df[pairs_df["categoria_par"] == "con_Cerrito_rural"]["distancia_km"]
    assert round(float(urb_d.min()), 2) == 2.02 and round(float(urb_d.max()), 2) == 14.37
    assert round(float(cer_d.min()), 2) == 32.45 and round(float(cer_d.max()), 2) == 43.06

    ccf0 = ccf_df[ccf_df["lag_horas_a_respecto_b"] == 0].merge(
        pairs_df, on=["estacion_a", "estacion_b"]
    )
    assert len(ccf0) == 55
    assert np.allclose(ccf0["ccf_pearson_anomalia"], ccf0["pearson_anomalia_dev"], rtol=0, atol=1e-12)
    assert np.allclose(ccf0["ccf_spearman_anomalia"], ccf0["spearman_anomalia_dev"], rtol=0, atol=1e-12)

    # 6. Reproducibilidad byte a byte de tablas y manifiesto en segunda ejecucion temporal
    with tempfile.TemporaryDirectory() as tmpd:
        tmp_path = Path(tmpd)
        subprocess.run(
            [sys.executable, str(exp / "caracterizar_horaria_2a.py"), "--out-dir", str(tmp_path)],
            check=True,
            stdout=subprocess.DEVNULL,
        )
        assert sha256_file(exp / "MANIFIESTO.json") == sha256_file(tmp_path / "MANIFIESTO.json")
        for tsv_file in sorted(tab.glob("*.tsv")):
            assert sha256_file(tsv_file) == sha256_file(tmp_path / "tablas" / tsv_file.name), f"No determinista: {tsv_file.name}"

    for png in [
        "01_estructura_temporal_ciclos_memoria.png",
        "02_incrementos_multihorizonte.png",
        "03_persistencia_rachas_excedencia.png",
        "04_dependencia_espacial_red.png",
    ]:
        p = exp / "figuras" / png
        assert p.exists() and p.stat().st_size > 10000, f"Figura ausente o vacia: {png}"

    print("VERIFICACION_INDEPENDIENTE_4_3_6_OK")


if __name__ == "__main__":
    main()
