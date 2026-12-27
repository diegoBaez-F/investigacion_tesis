"""Construcción de entradas y espectro de cresta sin leer objetivos en el cálculo espectral."""

import numpy as np

from insumos import DELAYS, GRID, HEIGHTS, STATIONS
from referencias import HORIZONS

WINDOWS = (24, 48)
PENALTIES = (0, 1e-4, 1e-3, 1e-2, 0.1, 1, 10, 100, 1000)


def local_inputs(pm, window):
    lag = np.stack([pm.shift(i).to_numpy() for i in range(1, window + 1)], axis=-1)
    observed = np.isfinite(lag).sum(axis=-1)
    complete = observed == window
    optional = np.isfinite(lag[..., 0]) & (observed >= np.ceil(0.75 * window))
    means = []
    for k in (3, 6, 12, 24):
        short = lag[..., :k]
        count = np.isfinite(short).sum(axis=-1)
        short_sum = np.nansum(short, axis=-1)
        means.append(np.divide(short_sum, count, out=np.full_like(short_sum, np.nan), where=count > 0))
    deltas = [lag[..., 0] - lag[..., i] for i in (1, 3, 6, 12)]
    daily = 2 * np.pi * GRID.hour.to_numpy() / 24
    annual = (2 * np.pi * ((GRID.dayofyear - 1 + GRID.hour / 24) /
                         np.where(GRID.is_leap_year, 366, 365))).to_numpy()
    calendar = np.column_stack((np.sin(daily), np.cos(daily), np.sin(annual), np.cos(annual)))
    station = np.broadcast_to(np.eye(len(STATIONS)), (len(GRID), len(STATIONS), len(STATIONS)))
    model_inputs = np.concatenate((lag, np.stack([*means, *deltas], axis=-1),
                                   broadcast(calendar), station), axis=-1)
    return model_inputs, complete, optional


def broadcast(values):
    return np.broadcast_to(values[:, None, :], (len(GRID), len(STATIONS), values.shape[-1]))


def level_inputs(local, weather, fire, delay):
    n2 = np.concatenate((local, broadcast(weather.to_numpy())), axis=-1)
    radial = [f"radio_{r}_l{delay}" for r in (100, 1000)]
    n3 = np.concatenate((n2, broadcast(fire[radial].to_numpy())), axis=-1)
    route = [f"ruta_{z}_frp_l{delay}" for z in HEIGHTS]
    n4 = np.concatenate((n3, broadcast(fire[route].to_numpy())), axis=-1)
    return n2, n3, n4


def spectrum(matrix):
    """Autovalores positivos de X centrada y normalizada, divididos por n."""
    if not len(matrix):
        return np.array([]), 0
    finite = np.isfinite(matrix)
    if not finite.all():
        present = finite.any(axis=0)
        matrix = matrix[:, present]
        columns_with_gaps = np.flatnonzero(~finite[:, present].all(axis=0))
        for j in columns_with_gaps:
            missing = ~np.isfinite(matrix[:, j])
            matrix[missing, j] = np.nanmedian(matrix[:, j])
    scale = matrix.std(axis=0)
    keep = scale > 0
    values = matrix[:, keep]
    values -= values.mean(axis=0)
    values /= scale[keep]
    gram = (values.T @ values) / len(values)
    if not len(gram):
        return np.array([]), 0
    roots = np.linalg.eigvalsh(gram)
    tolerance = len(roots) * np.finfo(float).eps * max(roots[-1], 0)
    return roots[roots > tolerance], keep.sum()


def effective_df(candidate_inputs, origin_mask, coverage):
    # La máscara solo contiene fronteras del calendario y cobertura de X.
    mask = origin_mask[:, None] & coverage
    matrix = candidate_inputs[mask]
    eig, dimensionality = spectrum(matrix)
    return len(matrix), dimensionality, eig


def diagnose_inputs(pm, weather, fire, folds, tables):
    for w in WINDOWS:
        local, complete, optional = local_inputs(pm, w)
        n2, n3, n4 = level_inputs(local, weather, fire, 3)
        radial6 = [f"radio_{r}_l6" for r in (100, 1000)]
        route6 = [f"ruta_{z}_frp_l6" for z in HEIGHTS]
        n3_six = np.concatenate((n2, broadcast(fire[radial6].to_numpy())), axis=-1)
        n4_six = np.concatenate((n3_six, broadcast(fire[route6].to_numpy())), axis=-1)
        levels = [("N1", 0, local), ("N2", 0, n2), ("N3", 3, n3), ("N4", 3, n4),
                  ("N3", 6, n3_six), ("N4", 6, n4_six)]
        for level, delay, values in levels:
            strict = complete & np.isfinite(values).all(axis=-1)
            for cov_name, coverage in (("completa", strict), ("75pct_mediana", optional)):
                for fold in folds:
                    for h in HORIZONS:
                        train = fold.geometry("entrenamiento", h)
                        n, dim, eigen = effective_df(values, train, coverage)
                        for penalty in PENALTIES:
                            degrees = 1 + np.sum(eigen / (eigen + penalty)) if n else np.nan
                            tables["grados_libertad"].append((fold.name, h, w, level, delay, cov_name,
                                n, values.shape[-1], dim, len(eigen), penalty, degrees))
                        # Aquí se comprueba únicamente la existencia de la etiqueta futura.
                        # La máscara de etiquetas no interviene en la descomposición espectral.
                        y_valid = pm.shift(1 - h).notna().to_numpy()
                        for role in fold.roles():
                            geometry = fold.geometry(role, h)
                            eligible = geometry[:, None] & coverage
                            for group, cols in (("todas", slice(None)), ("desde_2019", slice(1, None)),
                                                ("estacion_11", slice(10, 11))):
                                tables["soporte_entradas"].append((
                                    fold.name, role, h, w, level, delay, cov_name, group,
                                    eligible[:, cols].sum(), (eligible & y_valid)[:, cols].sum()))
        del levels, local, n2, n3, n4, n3_six, n4_six
