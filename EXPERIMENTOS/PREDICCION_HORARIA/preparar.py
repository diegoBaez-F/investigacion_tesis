#!/usr/bin/env python3
"""Prepara exclusivamente el desarrollo y prueba el corte temporal antes de ajustar."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
import pandas as pd


def import_diagnostico(repo):
    source = repo / "CARACTERIZACION_DATOS/INFORMACION_DISPONIBLE"
    sys.path.insert(0, str(source))
    import insumos
    import entradas
    import referencias
    import episodios
    return insumos, entradas, referencias, episodios


def config_guard(config_path):
    data = config_path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != "d851795a61c62c78042acb66c896f5fe62e5e3a7d58ec54a02725df144cc3e12":
        raise ValueError("La configuración no coincide con el registro previo al ajuste de la corrida 2")
    return json.loads(data), digest


def verify_source(repo, config):
    path = "CARACTERIZACION_DATOS/INFORMACION_DISPONIBLE"
    files = [f"{path}/{name}.py" for name in ("insumos", "entradas", "referencias", "episodios")]
    ref = config["insumos_diagnostico"].split("@", 1)[1]
    subprocess.run(["git", "-C", str(repo), "diff", "--quiet", ref, "--", *files], check=True)
    for name in files:
        source = subprocess.check_output(["git", "-C", str(repo), "show", f"{ref}:{name}"])
        assert (repo / name).read_bytes() == source


def check_cut(var, xmod, pm, weather, fire, config, repo):
    rng = np.random.default_rng(config["semillas"]["control_futuro"])
    origins = ["2019-04-03T12:00Z", "2019-09-01T00:00Z", "2019-10-29T00:00Z",
               "2020-01-01T04:00Z", "2020-03-01T00:00Z", "2020-04-29T12:00Z"]
    verified = 0
    for stamp in origins:
        t = pd.Timestamp(stamp)
        j = var.GRID.get_loc(t)
        changed_pm = pm.copy()
        changed_pm.iloc[j:] = rng.normal(-50000, 1000, changed_pm.iloc[j:].shape)
        changed_weather = weather.copy()
        changed_weather.iloc[j+1:] = -12345678
        changed_fire = fire.copy()
        changed_fire.iloc[j+1:] = 987654321
        last = var.bounded_parquet(repo / var.WEATHER_PATH, ["datetime_utc", "dinac_wspd_ms"],
                                   "datetime_utc", t-var.HOUR,
                                   [("datetime_utc", "<", t)])
        np.testing.assert_allclose(weather.loc[t, "viento"], last["dinac_wspd_ms"].iat[0])
        assert pm.iloc[j-1].name + var.HOUR == t and pm.iloc[j].name == t
        for w in config["ventanas_h"]:
            x = xmod.local_inputs(pm, w)[0]
            xp = xmod.local_inputs(changed_pm, w)[0]
            reference = pm.iloc[j-w:j].to_numpy()[::-1].T
            np.testing.assert_array_equal(x[j, :, :w], reference)
            np.testing.assert_array_equal(x[:j+1], xp[:j+1])
            assert not np.array_equal(x[j+1], xp[j+1], equal_nan=True)
            for delay in config["latencia_focos_h"]:
                for original, modified in zip(xmod.level_inputs(x, weather, fire, delay),
                                              xmod.level_inputs(xp, changed_weather, changed_fire, delay)):
                    np.testing.assert_array_equal(original[:j+1], modified[:j+1])
                    verified += 1

    # Los focos sintéticos están en la misma posición. Solo cambia el minuto exacto.
    t = pd.Timestamp(origins[2])
    fire_times = pd.DatetimeIndex([t-6*var.HOUR, t-6*var.HOUR+pd.Timedelta(minutes=1),
                                   t-3*var.HOUR, t-3*var.HOUR+pd.Timedelta(minutes=1)])
    dummy = pd.DataFrame({"datetime_utc": fire_times})
    coords = var.sphere(np.full(4, var.ASUNCION[0]), np.full(4, var.ASUNCION[1]))
    frp = np.array([1., 10., 100., 1000.])
    paths = pd.DataFrame({"t0": [t], "start_height_m": [500], "age_h": [-1.],
                          "datetime": [t-var.HOUR], "latitude": [var.ASUNCION[0]],
                          "longitude": [var.ASUNCION[1]]})
    route = var.route_exposure(paths, dummy, coords, frp)
    radial = var.cumulative_radial(fire_times.asi8, coords, frp)
    assert route.loc[t, "ruta_500_frp_l3"] == radial.loc[t, "radio_100_l3"] == 111
    assert route.loc[t, "ruta_500_frp_l6"] == radial.loc[t, "radio_100_l6"] == 1
    return {"origenes_perturbados": origins, "comparaciones_niveles_con_n1_aparte": verified,
            "casos_sinteticos_exclusion_por_minuto": 2, "registros_fiuna": int(pm.notna().sum().sum()),
            "ultima_hora_entrada_nominal": var.GRID[-1].isoformat(), "verificacion": "correcta"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--curados", type=Path, required=True)
    parser.add_argument("--temporal", type=Path, required=True)
    args = parser.parse_args()
    config, digest = config_guard(Path(__file__).with_name("configuracion.json"))
    verify_source(args.repo, config)
    var, xmod, _, _ = import_diagnostico(args.repo)
    assert var.START == pd.Timestamp(config["inicio_utc"]) and var.STOP == pd.Timestamp(config["fin_exclusivo_utc"])
    pm, humidity = var.load_fiuna(args.repo)
    weather = var.load_weather(args.repo, humidity)
    fire = var.build_fire_inputs(args.curados)
    evidence = check_cut(var, xmod, pm, weather, fire, config, args.repo)
    evidence["sha256_configuracion"] = digest
    args.temporal.mkdir(parents=True, exist_ok=True)
    pm.to_parquet(args.temporal / "pm_desarrollo.parquet")
    weather.to_parquet(args.temporal / "meteorologia_desarrollo.parquet")
    fire.to_parquet(args.temporal / "incendios_desarrollo.parquet")
    for w in config["ventanas_h"]:
        x, _, _ = xmod.local_inputs(pm, w)
        admissible = np.isfinite(x[..., :w]).sum(axis=-1) >= w * config["cobertura_minima_historia"]
        np.save(args.temporal / f"historia_{w}.npy", x.astype(np.float32))
        np.save(args.temporal / f"admisible_{w}.npy", admissible)
    (args.temporal / "control_temporal.json").write_text(json.dumps(evidence, indent=2) + "\n")
    print("Pruebas del corte temporal superadas.", flush=True)


if __name__ == "__main__":
    main()
