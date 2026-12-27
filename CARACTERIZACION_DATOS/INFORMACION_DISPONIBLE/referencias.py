"""Soporte de las tres referencias y dependencia de los errores de persistencia."""

import itertools

import numpy as np
import pandas as pd

from insumos import GRID, HOUR, STATIONS

HORIZONS = (1, 3, 6, 12, 24)
LAGS = (24, 168)
ACF_STATION = (1, 3, 6, 12, 24, 48, 72, 168)
GROUPS = {
    "todas": np.arange(11),
    "desde_2019": np.arange(1, 11),
    **{f"estacion_{s}": np.array([s - 1]) for s in STATIONS},
}
REFERENCE_NAMES = ("persistencia", "dia_anterior", "ciclo_horario")


def block_key(index):
    return pd.MultiIndex.from_arrays(
        [index.month.isin(range(4, 10)), index.hour], names=["abril_septiembre", "hora"]
    )


def cycle_profile(pm, train):
    last = pm.loc[train].set_axis(block_key(GRID[train])).groupby(level=[0, 1]).median()
    values = last.reindex(block_key(GRID)).set_axis(GRID)
    pooled = (pm.loc[train, 2:10].set_axis(block_key(GRID[train]))
              .stack(future_stack=True).groupby(level=[0, 1]).median()
              .reindex(block_key(GRID)).set_axis(GRID))
    nonseasonal = pm.loc[train].groupby(GRID[train].hour).median().reindex(GRID.hour).set_axis(GRID)
    return (values.to_numpy(), values.fillna(nonseasonal).to_numpy(),
            values.apply(lambda column: column.fillna(pooled)).to_numpy())


def errors_table(errors, phase, horizon, dates, role_mask, output):
    month = dates.strftime("%Y-%m").to_numpy()
    month_masks = {"todos": role_mask, **{
        value: role_mask & (month == value) for value in np.unique(month[role_mask])
    }}
    community = np.isfinite(errors).all(axis=0)
    for when, times in month_masks.items():
        for group, stations in GROUPS.items():
            block = errors[:, times][:, :, stations]
            common = community[times][:, stations]
            for pos, name in enumerate(REFERENCE_NAMES):
                predicted = block[pos]
                own = np.isfinite(predicted)
                for mat, take in (("disponible", own), ("comun", common)):
                    difference = predicted[take]
                    pair = own & np.isfinite(block[0])
                    persistence = block[0][take] if mat == "comun" else block[0][pair]
                    mae, rmse, bias = metrics(difference)
                    paired_mae, _, _ = metrics(predicted[take] if mat == "comun" else predicted[pair])
                    ref_mae, _, _ = metrics(persistence)
                    improvement = 1 - paired_mae / ref_mae if ref_mae > 0 else np.nan
                    output.append((*phase, horizon, group, when, name, mat, len(difference),
                                   mae, rmse, bias, len(persistence), improvement))


def metrics(values):
    if not len(values):
        return np.nan, np.nan, np.nan
    return np.abs(values).mean(), np.sqrt(np.square(values).mean()), values.mean()


def corr_columns(a, b):
    paired = np.isfinite(a) & np.isfinite(b)
    n = paired.sum(axis=0)
    a, b = np.where(paired, a, 0.0), np.where(paired, b, 0.0)
    with np.errstate(divide="ignore", invalid="ignore"):
        center_a, center_b = a.sum(axis=0) / n, b.sum(axis=0) / n
        x, y = np.where(paired, a - center_a, 0.0), np.where(paired, b - center_b, 0.0)
        result = (x * y).sum(axis=0) / np.sqrt((x * x).sum(axis=0) * (y * y).sum(axis=0))
    return n, np.where(n >= 3, result, np.nan)


def dependence(errors, phase, h, acf, correlations, effective):
    # Trabajar en la retícula UTC original conserva huecos y separaciones.
    for i, j in itertools.combinations(range(len(STATIONS)), 2):
        n, rho = corr_columns(errors[:, i:i+1], errors[:, j:j+1])
        correlations.append((*phase, h, STATIONS[i], STATIONS[j], n[0], rho[0]))
    for lag in range(1, max(LAGS) + 1):
        n, rho = corr_columns(errors[:-lag], errors[lag:])
        has = np.isfinite(rho)
        sum_weights = n[has].sum()
        rho_pool = np.average(rho[has], weights=n[has]) if sum_weights else np.nan
        acf.append((*phase, h, "media_ponderada", lag, sum_weights, rho_pool))
        if lag in ACF_STATION:
            acf.extend((*phase, h, f"estacion_{i+1}", lag, n[i], rho[i]) for i in range(len(STATIONS)))

    effective_sizes(errors, phase, h, "firmado", effective)
    effective_sizes(np.abs(errors), phase, h, "absoluto", effective)


def effective_sizes(errors, phase, h, kind, output):
    values = errors[:, np.isfinite(errors).any(axis=0)]
    sigma = np.nanstd(values, axis=0)
    values = values[:, sigma > 0]
    nominal = np.isfinite(errors).sum()
    n = np.isfinite(values).sum()
    z = np.nan_to_num((values - np.nanmean(values, axis=0)) / np.nanstd(values, axis=0))
    total_by_hour = z.sum(axis=1)
    base = np.square(total_by_hour).sum()
    np.testing.assert_allclose(np.square(z).sum(), n, atol=1e-7, rtol=1e-12)
    spatial_lags = np.array([total_by_hour[:-k] @ total_by_hour[k:] for k in range(1, max(LAGS) + 1)])
    temporal_lags = np.array([np.sum(z[:-k] * z[k:]) for k in range(1, max(LAGS) + 1)])
    for limit in LAGS:
        bartlett = 1 - np.arange(1, limit + 1) / (limit + 1)
        for method, denominator in (
            ("espaciotemporal_bartlett", base + 2 * (spatial_lags[:limit] @ bartlett)),
            ("espaciotemporal_rectangular", base + 2 * spatial_lags[:limit].sum()),
            ("solo_temporal_bartlett", n + 2 * (temporal_lags[:limit] @ bartlett)),
        ):
            output.append((*phase, h, kind, method, limit, nominal, n, base / n,
                              n ** 2 / denominator if denominator > 0 else np.nan))


def diagnose(pm, fold, tables):
    train = fold.train_hours()
    cycle, nonseasonal_cycle, fallback_cycle = cycle_profile(pm, train)
    last = pm.ffill().shift(1).to_numpy()
    immediate = pm.shift(1).to_numpy()
    for h in HORIZONS:
        target = pm.shift(1 - h).to_numpy()
        dates = GRID + (h - 1) * HOUR
        day = pm.shift(25 - h).to_numpy()
        full_cycle = pd.DataFrame(cycle, index=GRID).shift(1 - h).to_numpy()
        nonseasonal = pd.DataFrame(nonseasonal_cycle, index=GRID).shift(1 - h).to_numpy()
        fallback = pd.DataFrame(fallback_cycle, index=GRID).shift(1 - h).to_numpy()
        for role in fold.roles():
            phase = (fold.name, role)
            time = fold.geometry(role, h)
            scores = np.stack((last, day, full_cycle)) - target
            scores[:, ~time] = np.nan
            with np.errstate(invalid="ignore"):
                common = np.isfinite(scores).all(axis=0)
            for group, stations in GROUPS.items():
                by_group = scores[:, :, stations]
                tables["casos"].append((*phase, h, group, time.sum(),
                    np.isfinite(target[time][:, stations]).sum(),
                    *np.isfinite(by_group).sum(axis=(1, 2)), common[:, stations].sum(),
                    (np.isfinite(immediate[time][:, stations]) & np.isfinite(target[time][:, stations])).sum()))
            errors_table(scores, phase, h, dates, time, tables["referencias"])

            for variant, preds, when in (
                ("persistencia_ultima_hora", np.stack((immediate, day, full_cycle)), time),
                ("ciclo_sin_bloque_si_falta", np.stack((last, day, nonseasonal)), time),
                ("ciclo_con_perfil_urbano_supletorio", np.stack((last, day, fallback)), time),
                ("origen_previo_permitido", np.stack((last, day, full_cycle)), fold.geometry(role, h, True)),
            ):
                if variant == "origen_previo_permitido" and role != "validacion":
                    continue
                if variant.startswith("ciclo_") and not (
                    np.isnan(full_cycle[time]) & np.isfinite(preds[2, time]) & np.isfinite(target[time])
                ).any():
                    continue
                months = dates[when].strftime("%Y-%m").to_numpy()
                alternate = preds[:, when] - target[when]
                month_masks = {"todos": np.ones(len(months), dtype=bool), **{
                    month: months == month for month in np.unique(months)
                }}
                for month, rows in month_masks.items():
                    for group, stations in GROUPS.items():
                        by_group = alternate[:, rows][:, :, stations]
                        same = np.isfinite(by_group).all(axis=0)
                        for i, name in enumerate(REFERENCE_NAMES):
                            avail = by_group[i][np.isfinite(by_group[i])]
                            tables["sensibilidad_referencias"].append(
                                (*phase, h, group, month, variant, name, len(avail), *metrics(avail),
                                 same.sum(), *metrics(by_group[i][same]))
                            )

            if not fold.secondary:
                depend = scores[0, time]
                dependence(depend, phase, h, tables["autocorrelacion"],
                           tables["correlacion_estaciones"], tables["casos_efectivos"])
