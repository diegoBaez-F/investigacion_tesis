#!/usr/bin/env python3
"""Diagnóstico de soporte del diseño horario sin ajustar modelos predictivos."""

import argparse
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

from insumos import GRID, HOUR, START, STOP, build_fire_inputs, load_fiuna, load_weather
from referencias import diagnose
from episodios import diagnose_events
from entradas import diagnose_inputs


@dataclass(frozen=True)
class Fold:
    name: str
    train_end: pd.Timestamp
    eval_end: pd.Timestamp | None
    secondary: bool = False

    def roles(self):
        return ("entrenamiento", "validacion") if self.eval_end is not None else ("entrenamiento",)

    def train_hours(self):
        return GRID < self.train_end

    def role_hours(self, role):
        if role == "entrenamiento":
            return self.train_hours()
        return (GRID >= self.train_end) & (GRID < self.eval_end)

    def geometry(self, role, h, early=False):
        target_start = GRID + (h - 1) * HOUR
        target_end = target_start + HOUR
        if role == "entrenamiento":
            keep = target_end < self.train_end
        else:
            keep = (target_start >= self.train_end) & (target_end <= self.eval_end)
            if not early:
                keep &= GRID >= self.train_end
        assert (GRID[keep] < STOP).all() and (target_start[keep] < STOP).all()
        assert (target_end[keep] <= STOP).all()
        return keep


def ts(date):
    return pd.Timestamp(date, tz="UTC")


FOLDS = (
    Fold("division_1", ts("2019-10-29"), ts("2020-01-01")),
    Fold("division_2", ts("2020-01-01"), ts("2020-03-01")),
    Fold("division_3", ts("2020-03-01"), STOP),
    Fold("desarrollo", STOP, None),
    Fold("secundaria", ts("2019-09-01"), ts("2019-11-01"), True),
)

COLUMNS = {
    "casos": "division fase horizonte grupo n_origenes_calendario n_con_objetivo n_persistencia n_dia_anterior n_ciclo n_comunes n_persistencia_ultima_hora",
    "referencias": "division fase horizonte grupo mes_objetivo referencia casos n mae rmse sesgo n_pareados_persistencia reduccion_mae",
    "sensibilidad_referencias": "division fase horizonte grupo mes_objetivo alternativa referencia n mae rmse sesgo n_comun mae_comun rmse_comun sesgo_comun",
    "autocorrelacion": "division fase horizonte serie rezago_h n_pares pearson",
    "correlacion_estaciones": "division fase horizonte estacion_a estacion_b n_pares pearson",
    "casos_efectivos": "division fase horizonte error metodo truncamiento_h n_nominal n_estimable factor_espacial_k0 n_efectivo",
    "eventos": "division fase umbral_pm evento inicio_utc fin_exclusivo_utc duracion_h n_rachas estaciones n_estaciones max_simultaneas utc_primer_max_simultaneo estaciones_primer_max estaciones_hora marcas_borde max_exposicion_500 estado_exposicion estado_inicio_500 estado_500_sin_ponderar estado_cualquiera_altura",
    "rachas": "division fase umbral_pm evento estacion p90_pm25 inicio_utc fin_exclusivo_utc duracion_h fin_inicio_utc fin_disipacion_en_particion_utc",
    "resumen_eventos": "division fase umbral_pm criterio_exposicion n_rachas n_eventos exposicion_alta exposicion_no_alta exposicion_sin_datos estaciones_hora",
    "umbrales": "division estadistico serie n_entrenamiento umbral",
    "grados_libertad": "division horizonte ventana_h nivel retraso_h cobertura n_entradas n_columnas n_columnas_no_constantes rango lambda grados_libertad",
    "soporte_entradas": "division fase horizonte ventana_h nivel retraso_h cobertura grupo n_entradas n_con_objetivo",
    "cobertura_insumos": "variable hora_inicio_utc hora_fin_exclusivo_utc n_horas n_disponibles",
}


def checks(tables):
    counts = tables["casos"]
    assert (counts["n_comunes"] <= counts[["n_persistencia", "n_dia_anterior", "n_ciclo"]].min(axis=1)).all()
    assert (counts["n_persistencia"] <= counts["n_con_objetivo"]).all()
    assert (counts["n_persistencia_ultima_hora"] <= counts["n_persistencia"]).all()
    common = tables["referencias"].query("mes_objetivo == 'todos' and casos == 'comun'")
    joined = common.merge(counts, on=["division", "fase", "horizonte", "grupo"], validate="many_to_one")
    assert (joined["n"] == joined["n_comunes"]).all()
    monthly = tables["referencias"].query("mes_objetivo != 'todos'").groupby(
        ["division", "fase", "horizonte", "grupo", "referencia", "casos"]
    )["n"].sum()
    total = tables["referencias"].query("mes_objetivo == 'todos'").set_index(monthly.index.names)["n"]
    assert monthly.equals(total.sort_index())
    events = tables["eventos"]
    summaries = tables["resumen_eventos"]
    assert (summaries[["exposicion_alta", "exposicion_no_alta", "exposicion_sin_datos"]].sum(axis=1)
            == summaries["n_eventos"]).all()
    for _, sample in events.groupby(["division", "fase", "umbral_pm"]):
        assert (sample["inicio_utc"].iloc[1:].to_numpy() >= sample["fin_exclusivo_utc"].iloc[:-1].to_numpy()).all()
        assert pd.to_datetime(sample["fin_exclusivo_utc"]).le(STOP).all()
    fractions = tables["grados_libertad"].groupby(
        ["division", "horizonte", "ventana_h", "nivel", "retraso_h", "cobertura"]
    )
    assert all(np.all(np.diff(series["grados_libertad"]) <= 1e-10) for _, series in fractions)
    df = tables["grados_libertad"]
    df0 = df.loc[df["lambda"].eq(0)]
    assert np.array_equal(df0["grados_libertad"], 1 + df0["rango"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[2],
                        help="Raíz de investigacion_tesis")
    parser.add_argument("--curados", type=Path, required=True,
                        help="Directorio con los parquet FIRMS y HYSPLIT")
    parser.add_argument("--salida", type=Path, default=Path(__file__).resolve().parent / "tablas")
    args = parser.parse_args()

    pm, humidity = load_fiuna(args.repo)
    weather = load_weather(args.repo, humidity)
    raw = {name: [] for name in COLUMNS}
    fire = build_fire_inputs(args.curados)
    for name, data in pd.concat([weather, fire], axis=1).items():
        raw["cobertura_insumos"].append((name, START.isoformat(), STOP.isoformat(),
                                        len(GRID), data.count()))
    for fold in FOLDS:
        print(f"Referencias y eventos · {fold.name}", flush=True)
        diagnose(pm, fold, raw)
        diagnose_events(pm, fire, fold, raw)
    print("Espectro y cobertura de entradas", flush=True)
    diagnose_inputs(pm, weather, fire, [fold for fold in FOLDS if not fold.secondary], raw)
    tables = {name: pd.DataFrame(rows, columns=COLUMNS[name].split()) for name, rows in raw.items()}
    checks(tables)
    args.salida.mkdir(parents=True, exist_ok=True)
    for name, frame in tables.items():
        frame.to_csv(args.salida / f"{name}.tsv", sep="\t", index=False, float_format="%.9g", na_rep="NA")
    print("Verificaciones internas y escritura completadas.", flush=True)


if __name__ == "__main__":
    main()
