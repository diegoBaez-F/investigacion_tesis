"""Rachas por estación, eventos regionales y señal de exposición en ruta."""

from dataclasses import dataclass
import numpy as np
import pandas as pd

from insumos import GRID, HEIGHTS, HOUR


@dataclass(frozen=True)
class Spell:
    start: int
    end: int
    station: int


def spells(pm, q90, hours):
    out = []
    for station in pm.columns:
        if pd.isna(q90[station]):
            continue
        flags = pm[station].gt(q90[station]).to_numpy() & hours
        edges = np.flatnonzero(np.diff(np.r_[False, flags, False].astype(np.int8)))
        out.extend(Spell(first, stop, station) for first, stop in zip(edges[::2], edges[1::2])
                   if stop - first >= 6)
    return sorted(out, key=lambda spell: (spell.start, spell.end, spell.station))


def regional_events(station_spells):
    end = -1
    events = []
    for item in station_spells:
        if item.start >= end:
            events.append([])
            end = item.end
        else:
            end = max(end, item.end)
        events[-1].append(item)
    return events


def stamp(index):
    return (GRID[0] + index * HOUR).isoformat()


def signal(window, threshold):
    if threshold is None or not np.isfinite(threshold):
        return "sin_datos"
    data = np.asarray(window)
    valid = np.isfinite(data)
    if (data[valid] > threshold).any():
        return "alta"
    return "no_alta" if valid.all() else "sin_datos"


def describe_events(pm, threshold, fire, fire_q, fold, role, tables, variant):
    hours = fold.role_hours(role)
    train_spells = spells(pm, threshold, hours)
    events = regional_events(train_spells)
    cases = []
    exposure = fire["ruta_500_ponderada_l3"].to_numpy()
    for index, members in enumerate(events, 1):
        start, end = members[0].start, max(s.end for s in members)
        simultaneous = np.zeros((end-start, len(pm.columns)), dtype=bool)
        for spell in members:
            simultaneous[spell.start-start:spell.end-start, spell.station-1] = True
        first_peak = np.argmax(simultaneous.sum(axis=1))
        stations = ",".join(str(s) for s in np.flatnonzero(simultaneous.any(axis=0)) + 1)
        peak_stations = ",".join(str(s) for s in np.flatnonzero(simultaneous[first_peak]) + 1)
        identifier = f"{fold.name}_{role}_{index:03d}"
        flags = ("recortado_izq" if any(
            s.start > 0 and not hours[s.start-1] and pm[s.station].iat[s.start-1] > threshold[s.station]
            for s in members) else "",
            "recortado_der" if any(
            s.end < len(GRID) and not hours[s.end] and pm[s.station].iat[s.end] > threshold[s.station]
            for s in members) else "")
        current = signal(exposure[start:end], fire_q["ruta_500_ponderada_l3"])
        onset = signal(exposure[start:start+1], fire_q["ruta_500_ponderada_l3"])
        unweighted = signal(fire["ruta_500_frp_l3"].iloc[start:end], fire_q["ruta_500_frp_l3"])
        other_heights = [signal(fire[f"ruta_{h}_ponderada_l3"].iloc[start:end],
                                fire_q[f"ruta_{h}_ponderada_l3"]) for h in HEIGHTS]
        multi = "alta" if "alta" in other_heights else (
            "sin_datos" if "sin_datos" in other_heights else "no_alta"
        )
        cases.append([current, onset, unweighted, multi])
        tables["eventos"].append((
            fold.name, role, variant, identifier, stamp(start), stamp(end), end-start,
            len(members), stations, len(np.flatnonzero(simultaneous.any(axis=0))),
            simultaneous[first_peak].sum(), stamp(start+first_peak), peak_stations, simultaneous.sum(),
            ",".join(filter(None, flags)) or "ninguna", np.nanmax(exposure[start:end]),
            current, onset, unweighted, multi,
        ))
        for spell in members:
            tables["rachas"].append((
                fold.name, role, variant, identifier, spell.station, float(threshold[spell.station]),
                stamp(spell.start), stamp(spell.end), spell.end-spell.start, stamp(spell.start+6),
                stamp(min(spell.end+6, np.flatnonzero(hours)[-1]+1)),
            ))
    for i, method in enumerate(("max_500_ponderada", "inicio_500_ponderada",
                                "max_500_sin_ponderar", "max_cualquiera_3_alturas")):
        status = [row[i] for row in cases]
        tables["resumen_eventos"].append(
            (fold.name, role, variant, method, len(train_spells), len(events),
             status.count("alta"), status.count("no_alta"), status.count("sin_datos"),
             sum(item.end - item.start for item in train_spells))
        )


def diagnose_events(pm, fire, fold, tables):
    train = fold.train_hours()
    q90 = pm.loc[train].quantile(0.9)
    fire_q = fire.loc[train].filter(regex=r"^ruta_.*_l3$").quantile(0.75)
    for s in pm.columns:
        tables["umbrales"].append((fold.name, "pm25_p90", f"estacion_{s}",
                                   pm.loc[train, s].count(), q90[s]))
    for name, value in fire_q.items():
        tables["umbrales"].append((fold.name, "exposicion_p75", name, fire.loc[train, name].count(), value))
    for role in fold.roles():
        describe_events(pm, q90, fire, fire_q, fold, role, tables, "estacion")
        active = pm.loc[fold.role_hours(role)].notna().any()
        if (active & q90.isna()).any():
            fallback = pm.loc[train, 2:10].stack().quantile(0.9)
            tables["umbrales"].append((fold.name, "pm25_p90_supletorio", "estaciones_2_a_10",
                                       pm.loc[train, 2:10].count().sum(), fallback))
            describe_events(pm, q90.fillna(fallback), fire, fire_q, fold, role, tables,
                            "p90_urbano_si_estacion_sin_entrenamiento")
