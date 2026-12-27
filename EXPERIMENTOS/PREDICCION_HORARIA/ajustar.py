#!/usr/bin/env python3
"""Selecciona hiperparámetros en las divisiones principales y ajusta en CPU."""

import argparse
from dataclasses import dataclass
import itertools
import json
import os
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import lightgbm as lgb
import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from sklearn.linear_model import Ridge

from preparar import config_guard, import_diagnostico


@dataclass(frozen=True)
class Case:
    train: dict[int, np.ndarray]
    eval: np.ndarray
    common: np.ndarray
    y: np.ndarray
    refs: dict[str, np.ndarray]


FAMILIES = ("cresta", "arboles", "arboles_absolutos")


def family_criterion(config, family):
    return next(spec for spec in config["criterios"].values() if family in spec["familias"])


def schedule_error(errors, metric):
    return np.sqrt(np.square(errors).mean()) if metric == "rmse" else np.abs(errors).mean()


def mean_profile(pm, train, block_key):
    trained = pm.loc[train]
    seasonal = trained.set_axis(block_key(trained.index)).groupby(level=[0, 1]).mean()
    fallback = trained.groupby(trained.index.hour).mean()
    full = seasonal.reindex(block_key(pm.index)).set_axis(pm.index)
    return full.fillna(fallback.reindex(pm.index.hour).set_axis(pm.index))


class Development:
    def __init__(self, repo, directory, config, digest):
        self.var, _, self.ref, self.episodes = import_diagnostico(repo)
        self.directory, self.config = directory, config
        proof = json.loads((directory / "control_temporal.json").read_text())
        assert proof["sha256_configuracion"] == digest and proof["verificacion"] == "correcta"
        self.grid = self.var.GRID
        self.pm = pd.read_parquet(directory / "pm_desarrollo.parquet")
        self.weather = pd.read_parquet(directory / "meteorologia_desarrollo.parquet").to_numpy(dtype=np.float32)
        self.fire = pd.read_parquet(directory / "incendios_desarrollo.parquet")
        assert self.pm.index.equals(self.grid) and self.fire.index.equals(self.grid)
        assert self.pm.notna().sum().sum() == 96423 and self.fire.notna().all().all()
        self.windows = config["ventanas_h"]
        self.history = {w: np.load(directory / f"historia_{w}.npy", mmap_mode="r").reshape(len(self.pm)*11, -1)
                        for w in self.windows}
        self.coverage = {w: np.load(directory / f"admisible_{w}.npy", mmap_mode="r")
                         for w in self.windows}
        for w in self.windows:
            count = np.isfinite(self.history[w][:, :w]).sum(axis=1).reshape(len(self.grid), 11)
            assert np.array_equal(self.coverage[w], count >= w * config["cobertura_minima_historia"])
        self.last = self.pm.ffill().shift(1).to_numpy()
        self.profiles = {}
        for fold in config["divisiones"]:
            train = self.grid < self.dates(fold)[0]
            self.profiles[fold] = {
                "ciclo_media": mean_profile(self.pm, train, self.ref.block_key),
                "ciclo_mediana": pd.DataFrame(self.ref.cycle_profile(self.pm, train)[1], index=self.grid),
            }

    def dates(self, fold):
        return tuple(pd.Timestamp(date, tz="UTC") for date in self.config["divisiones"][fold])

    def matrix(self, window, level, delay, ids):
        fields = [self.history[window][ids]]
        t = ids // 11
        if level != "N1":
            fields.append(self.weather[t])
        if level in ("N3", "N4"):
            names = [f"radio_{r}_l{delay}" for r in (100, 1000)]
            if level == "N4":
                names.extend(f"ruta_{z}_frp_l{delay}" for z in (100, 500, 1000))
            fields.append(self.fire[names].to_numpy(dtype=np.float32)[t])
        return np.concatenate(fields, axis=1)

    def case(self, fold, h):
        cutoff, end = self.dates(fold)
        date = self.grid + (h-1) * self.var.HOUR
        finish = date + self.var.HOUR
        y = self.pm.shift(1-h).to_numpy()
        day = self.pm.shift(25-h).to_numpy()
        cycles = {name: profile.shift(1-h).to_numpy() for name,profile in self.profiles[fold].items()}
        train = {w: np.flatnonzero((finish < cutoff)[:, None] & np.isfinite(y) & self.coverage[w])
                 for w in self.windows}
        eval_mask = (self.grid >= cutoff)[:, None] & (finish <= end)[:, None] & np.isfinite(y)
        for w in self.windows:
            eval_mask &= self.coverage[w]
        eval_mask &= np.isfinite(self.last)
        assert np.array_equal(np.isfinite(cycles["ciclo_media"]), np.isfinite(cycles["ciclo_mediana"]))
        common_mask = eval_mask & np.isfinite(day) & np.isfinite(cycles["ciclo_media"])
        eval_ids = np.flatnonzero(eval_mask)
        assert (self.grid[eval_ids//11] >= cutoff).all() and (date[eval_ids//11] < self.var.STOP).all()
        assert (finish[eval_ids//11] <= end).all()
        for ids in train.values():
            assert (finish[ids//11] < cutoff).all() and (date[ids//11] >= self.var.START).all()
        assert len(eval_ids) and common_mask.any()
        return Case(train, eval_ids, common_mask.ravel()[eval_ids], y.ravel(),
                    {"persistencia": self.last.ravel()[eval_ids], "dia_anterior": day.ravel()[eval_ids],
                     **{name: values.ravel()[eval_ids] for name,values in cycles.items()}})


def imputation(x_train, x_eval):
    usable = np.isfinite(x_train).any(axis=0)
    train, test = x_train[:, usable], x_eval[:, usable]
    med = np.nanmedian(train, axis=0)
    assert np.isfinite(med).all()
    return (np.where(np.isfinite(train), train, med), np.where(np.isfinite(test), test, med),
            np.flatnonzero(~usable).tolist())


def standardize(a, b):
    a, b = a.astype(float), b.astype(float)
    mu, scale = a.mean(axis=0), a.std(axis=0)
    scale[scale == 0] = 1
    return (a-mu)/scale, (b-mu)/scale


def tree_params(config, family):
    spec = config["arboles"]
    params = {k: v for k, v in spec.items() if k not in ("biblioteca", "max_arboles")}
    seed = config["semillas"]["arboles"]
    criterion = family_criterion(config, family)
    params.update(objective=criterion["objetivo"], metric=criterion["error"], verbosity=-1, seed=seed,
                  data_random_seed=seed, feature_fraction_seed=seed, bagging_seed=seed,
                  extra_seed=seed, feature_pre_filter=False)
    return params


def train_booster(x, y, config, family, rounds, valid=None):
    params = tree_params(config, family)
    training = lgb.Dataset(x, label=y)
    log = {}
    kwargs = {}
    if valid is not None:
        kwargs = {"valid_sets": [lgb.Dataset(valid[0], label=valid[1], reference=training)],
                  "valid_names": ["evaluacion"], "callbacks": [lgb.record_evaluation(log)]}
    booster = lgb.train(params, training, num_boost_round=rounds, **kwargs)
    expected = "rmse" if params["metric"] == "rmse" else "l1"
    if valid is not None and expected not in log["evaluacion"]:
        raise ValueError(f"La curva de {family} no contiene {expected}")
    return booster, np.asarray(log.get("evaluacion", {}).get(expected, []), dtype=float)


def tree_structure(booster, rounds, config):
    trees = booster.dump_model(num_iteration=rounds)["tree_info"]
    counts, depths = [], []
    for tree in trees:
        stack = [(tree["tree_structure"], 0)]
        while stack:
            node, depth = stack.pop()
            if "left_child" in node:
                stack.extend(((node["left_child"], depth+1), (node["right_child"], depth+1)))
            else:
                counts.append(node["leaf_count"])
                depths.append(depth)
    assert trees and min(counts) >= config["arboles"]["min_data_in_leaf"]
    assert max(depths) <= config["arboles"]["max_depth"]
    return len(trees), min(counts), max(depths)


_WORKERS = {}


def data_worker(repo, temp, config, digest):
    key = (str(repo), str(temp), digest)
    if key not in _WORKERS:
        _WORKERS[key] = Development(repo, temp, config, digest)
    return _WORKERS[key]


def grid_alpha(config):
    spec = config["cresta"]
    return np.geomspace(spec["lambda_min"], spec["lambda_max"], spec["n_logaritmicos"])


def tune_job(repo, temp, config, digest, fold, h, level, w):
    data = data_worker(repo, temp, config, digest)
    case = data.case(fold, h)
    ids = case.train[w]
    val = case.eval[case.common]
    delay = config["latencia_seleccion_h"]
    x, z, excluded = imputation(data.matrix(w, level, delay, ids), data.matrix(w, level, delay, val))
    y, target = case.y[ids], case.y[val]
    a, b = standardize(x, z)
    curves = {"cresta": []}
    for alpha in grid_alpha(config):
        model = Ridge(alpha=len(y)*alpha, solver="cholesky").fit(a, y)
        curves["cresta"].append(schedule_error(model.predict(b)-target, "rmse"))
    rounds = config["arboles"]["max_arboles"]
    for family in ("arboles", "arboles_absolutos"):
        booster, curve = train_booster(x, y, config, family, rounds, (z, target))
        if len(curve) < rounds:
            assert len(curve) and booster.current_iteration() == len(curve)
            curve = np.pad(curve, (0, rounds-len(curve)), mode="edge")
        curves[family] = curve
        booster.save_model(str(temp/"curvas"/f"{fold}_{h}_{level}_{w}_{family}.txt"))
    print(f"Selección · {fold}, {h} h, {level}, {w} h", flush=True)
    return fold, h, level, w, curves, len(target)


def choose(rows, config):
    result = {}
    detail = []
    for (h, level), group in itertools.groupby(sorted(rows, key=lambda r: (r[1],r[2],r[3],r[0])),
                                               key=lambda r: (r[1],r[2])):
        items = list(group)
        for fam in FAMILIES:
            possibilities = []
            for w, subset in itertools.groupby(items, key=lambda r: r[3]):
                selected = list(subset)
                assert len(selected) == 3
                avg = np.mean([r[4][fam] for r in selected], axis=0)
                j = (len(avg)-1-np.argmin(avg[::-1])) if fam == "cresta" else np.argmin(avg)
                possibilities.append((float(avg[j]), w, int(j), selected))
            loss, w, j, candidates = min(possibilities, key=lambda p: (p[0],p[1]))
            value = float(grid_alpha(config)[j]) if fam == "cresta" else j+1
            result[(h,level,fam)] = (w, value)
            detail.append((h, level, fam, family_criterion(config,fam)["error"], w, value, loss,
                           *[float(row[4][fam][j]) for row in candidates], *[row[5] for row in candidates]))
    return result, detail


def predict_job(repo, temp, config, digest, fold, h, level, delay, selection):
    data = data_worker(repo, temp, config, digest)
    case = data.case(fold, h)
    eval_ids = case.eval
    scores = {}
    support = []
    for family in FAMILIES:
        window, param = selection[(h,level,family)]
        ids = case.train[window]
        x, test, excluded = imputation(data.matrix(window,level,delay,ids),
                                       data.matrix(window,level,delay,eval_ids))
        y = case.y[ids]
        if family == "cresta":
            a, b = standardize(x, test)
            score = Ridge(alpha=len(y)*param, solver="cholesky").fit(a,y).predict(b)
            structure = ("NA",)*3
        else:
            if fold != "complementaria" and delay != 6:
                booster = lgb.Booster(model_file=str(temp/"curvas"/f"{fold}_{h}_{level}_{window}_{family}.txt"))
            else:
                booster, _ = train_booster(x,y,config,family,int(param))
            structure = tree_structure(booster,int(param),config)
            score = booster.predict(test,num_iteration=int(param),num_threads=2)
        assert len(score) == len(eval_ids) and np.isfinite(score).all()
        scores[family] = score
        support.append((fold,h,level,delay,family,window,param,len(ids),len(eval_ids),
                        int(case.common.sum()),",".join(str(i+1) for i in excluded) or "ninguna",*structure))
    target = temp/"pronosticos"/f"{fold}_{h}_{level}_{delay}.npz"
    np.savez_compressed(target, ids=eval_ids, **scores)
    return support


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[2])
    p.add_argument("--temporal", type=Path, required=True)
    p.add_argument("--salida", type=Path, required=True)
    p.add_argument("--procesos", type=int, default=12)
    args = p.parse_args()
    config, digest = config_guard(Path(__file__).with_name("configuracion.json"))
    folds = tuple(f for f in config["divisiones"] if f != "complementaria")
    args.salida.mkdir(parents=True, exist_ok=True)
    (args.temporal/"curvas").mkdir(exist_ok=True)
    (args.temporal/"pronosticos").mkdir(exist_ok=True)
    keys = itertools.product(folds,config["horizontes_h"],config["niveles"],config["ventanas_h"])
    common_args = (args.repo,args.temporal,config,digest)
    with Parallel(n_jobs=args.procesos, verbose=5) as pool:
        rows = pool(delayed(tune_job)(*common_args,*key) for key in keys)
        selection, detail = choose(rows,config)
        pd.DataFrame(detail, columns="horizonte nivel familia metrica ventana_h parametro error_promedio error_v1 error_v2 error_v3 n_v1 n_v2 n_v3".split()
                     ).to_csv(args.salida/"seleccion.tsv",sep="\t",index=False,float_format="%.9g")
        targets = [(fold,h,level,lag) for fold,h,level in itertools.product(
            config["divisiones"],config["horizontes_h"],config["niveles"])
                   for lag in (config["latencia_focos_h"] if level in ("N3","N4") else (0,))]
        support = pool(delayed(predict_job)(*common_args,*target,selection) for target in targets)
    cols = "division horizonte nivel retraso_h familia ventana_h parametro n_entrenamiento n_evaluables n_comunes columnas_excluidas n_arboles_reales min_casos_hoja max_profundidad".split()
    pd.DataFrame(list(itertools.chain.from_iterable(support)), columns=cols).to_csv(
        args.salida/"ajustes.tsv",sep="\t",index=False,float_format="%.9g")
    print("Ajuste y pronósticos de todas las configuraciones completados.",flush=True)


if __name__ == "__main__":
    main()
