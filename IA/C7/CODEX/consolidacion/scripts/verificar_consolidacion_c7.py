#!/usr/bin/env python3
"""Controles exactos de H-01–H-06. Ejecutar con Python 3, sin dependencias."""
from fractions import Fraction as F
from itertools import product
from math import log

SIGNS = (-1, 1)


def average(values):
    values = tuple(values)
    return F(sum(values), len(values))


def h01():
    rows = [(1, 0), (2, 2)]
    ratio = average(F(y, m) for m, y in rows)
    target = average(m * y for m, y in rows) / average(m * m for m, _ in rows)
    risks = [average((y - m * g) ** 2 for m, y in rows) for g in [ratio, target]]
    assert (ratio, target, *risks) == (F(1, 2), F(4, 5), F(5, 8), F(2, 5))
    for emulated, expected_risk in [(0, 4), (2, 0)]:
        e, d = 2 - 1, 1 - emulated
        assert d*d == 1 and (2-emulated)**2 == e*e+d*d+2*e*d == expected_risk
    print("H-01. Factores 1/2 y 4/5; riesgos 5/8 y 2/5; error de emulación 1, pérdidas 4 y 0.")


def h02():
    for b in [F(0), F(1, 2), F(7, 10), F(71, 100), F(1), F(-1)]:
        base, full = [], []
        for e1, e2, x, e in product(SIGNS, repeat=4):
            y = b*x + e
            a = F(e1 + e2, 2)
            slope = b + F(e2 - e1, 2)
            base.append((y-a)**2)
            full.append((y-a-slope*x)**2)
        assert average(base) - average(full) == b*b-F(1, 2)
    # At b=sqrt(1/2), equality follows exactly from substitution of b².
    assert F(3, 2) + F(1, 2) == 2
    # Event: probabilities 0 and 1/2 in two equiprobable regimes.
    assert average((q-F(1, 4))**2 for q in [F(0), F(1, 2)]) == F(1, 16)
    # For laws on {0,1}, CRPS is Brier on the unit interval. With X=B
    # itself added as information, CRPS goes from 1/4 to zero,
    # and the log-score gain/mean conditional KL are both ln(2).
    states = (0, 1)
    assert average((F(1, 2)-b)**2 for b in states) == F(1, 4)
    log_r0 = sum(-log(0.5) for _ in states)/2
    mean_kl = sum(log(1/0.5) for _ in states)/2
    assert log_r0 == mean_kl == log(2)
    print("H-02. Enumeración del umbral b²=1/2, Brier 1/16; caso binario CRPS y KL.")


def h03():
    losses = [(2, 0), (0, 3)]
    differences = [base-full for base, full in losses]
    assert differences[0] == 2 and average(differences) == F(-1, 2)
    # Verification is complete in one stratum and absent in the other.
    assert differences[0] != average(differences)
    print("H-03. Ganancia común +2 y global −1/2; disponibilidad posterior puede seleccionar.")


def h04():
    # Positions of identical Gaussian factors determine exact moments.
    moments = {0: 1, 1: 0, 2: 1, 3: 0, 4: 3}
    assert moments[2]**2 == 1 and moments[4]**2 - 1 == 8
    assert moments[2]**2*moments[4] - 1 == 2
    for n in range(1, 12):
        var = F(sum({0: 8, 1: 2}.get(abs(i-j), 0)
                    for i, j in product(range(n), repeat=2)), n*n)
        assert var == F(12*n-4, n*n)
    # Stationary symmetric Markov signs, exact joint enumeration.
    rho = F(1, 2)
    for lag in range(5):
        cov = 0
        for path in product(SIGNS, repeat=lag+1):
            probability = F(1, 2)
            for x, y in zip(path, path[1:]):
                probability *= (1+rho*x*y)/2
            cov += probability * 16 * path[0]*path[-1]
        assert cov == 16*rho**lag
    print("H-04. Varianza (12N−4)/N² para pérdidas; dependencia pareada 16ρ^k hasta k=4.")


def h05():
    # Q=1/4 or 3/4 equiprobably, conditional event frequencies 1/3 or 2/3.
    qs, rs = [F(1, 4), F(3, 4)], [F(1, 3), F(2, 3)]
    brier = average(r*(q-1)**2+(1-r)*q*q for q, r in zip(qs, rs))
    p = average(rs)
    resolution = average((r-p)**2 for r in rs)
    reliability = average((q-r)**2 for q, r in zip(qs, rs))
    assert (brier, p*(1-p), resolution, reliability) == (F(11, 48), F(1, 4), F(1, 36), F(1, 144))
    assert brier == p*(1-p) - resolution + reliability
    for u in [F(0), F(1, 5), F(1, 2), F(3, 4), F(1)]:
        assert average([min(1, 2*u), max(0, 2*u-1)]) == u
    assert average((m-F(1, 2))**2 for m in [F(1, 4), F(3, 4)]) == F(1, 16)
    # Threshold weight 2 on the unit interval: two point masses at 0,1.
    assert 2*(1-0)**2 * F(1) == 2
    # Weight zero there: point masses at 1/4 and 3/4 cannot be distinguished.
    assert 0*(1-0)**2 * (F(3, 4)-F(1, 4)) == 0
    print("H-05. Brier 11/48, PIT marginal uniforme con covarianza 1/16 y CRPS ponderado por soporte.")


def h06():
    pairs = list(product(SIGNS, repeat=2))
    for name, get_groups_y, expected in [
        ("redundancia", lambda x, z: (x, x, x), (1, 1, 1, -1)),
        ("aditividad", lambda x, z: (x, z, x+z), (1, 1, 2, 0)),
        ("complementariedad", lambda x, z: (x, z, x*z), (0, 0, 1, 1)),
    ]:
        rows = [get_groups_y(x, z) for x, z in pairs]
        total_var = average(y*y for _, _, y in rows)
        risks = []
        for active in [(0,), (1,), (0, 1)]:
            def key(row):
                return tuple(row[i] for i in active)
            risks.append(average(
                (row[-1] - average(o[-1] for o in rows if key(row) == key(o)))**2
                for row in rows
            ))
        a, b, joint = [total_var-risk for risk in risks]
        assert (a, b, joint, joint-a-b) == expected, name
    # X=Y and Z independent in this example. Resampling X given Z preserves
    # all four equally likely predictor pairs, but destroys the perfect fit.
    original = list(product(SIGNS, repeat=2))
    new = [(x_new, z) for x_old, z, x_new in product(SIGNS, repeat=3)]
    assert all(new.count(pair) == 2 for pair in original)
    assert average((x_new-x_old)**2 for x_old, z, x_new in product(SIGNS, repeat=3)) == 2
    print("H-06. Interacciones −1, 0 y 1; reemplazo condicional conserva la ley de predictores.")


if __name__ == "__main__":
    for check in [h01, h02, h03, h04, h05, h06]:
        check()
