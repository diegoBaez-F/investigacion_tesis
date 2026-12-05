#!/usr/bin/env python3
"""Comprobaciones exactas y de aritmética racional; Python 3."""
from fractions import Fraction as Q
from itertools import product


def mean(values):
    return sum(values) / len(values)


def diffusion():
    def phi(x):
        return x*(1-x)*(x-Q(1, 2))

    def second_derivative(x):
        return 3-6*x

    assert all(phi(x) == 0 for x in [0, Q(1, 2), 1])
    assert phi(Q(1, 4)) == -Q(3, 64)
    for t, x in product([Q(0), Q(1), Q(2)], map(Q, ["0", "1/4", "1/2", "3/4", "1"])):
        b, alpha, kappa = Q(3), Q(1, 2), Q(1, 3)
        c = b + alpha*t*phi(x)
        source = alpha*(phi(x)-kappa*t*second_derivative(x))
        assert c > 0
        assert alpha*phi(x) - kappa*alpha*t*second_derivative(x) == source
        if t == 0 or x in [0, Q(1, 2), 1]:
            assert c == b
    print("U1: estados distintos, fuente neta distinta y observaciones/condiciones coincidentes.")


def information():
    rows = [(s, Q(3+s*e)) for s, e in product((1, 2), (-1, 1))]
    assert mean([(y-3)**2 for _, y in rows]) == Q(5, 2)
    base_p = Q(1, 4)
    full_p = {1: Q(0), 2: Q(1, 2)}
    score_0 = mean([(base_p-(y > 4))**2 for _, y in rows])
    score_1 = mean([(full_p[s]-(y > 4))**2 for s, y in rows])
    assert score_0-score_1 == Q(1, 16)
    for b, oracle, estimated in [
        (Q(0), (Q(1), Q(1)), (Q(3, 2), Q(2))),
        (Q(1, 2), (Q(5, 4), Q(1)), (Q(7, 4), Q(2))),
    ]:
        test = [(x, b*x+e) for x, e in product((-1, 1), repeat=2)]
        assert (mean([y*y for _, y in test]), mean([(y-b*x)**2 for x, y in test])) == oracle
        risks = []
        for e1, e2 in product((-1, 1), repeat=2):
            y1, y2 = -b+e1, b+e2
            a = (y1+y2)/2
            slope = (y2-y1)/2
            risks.append((mean([(y-a)**2 for _, y in test]),
                          mean([(y-a-slope*x)**2 for x, y in test])))
        assert tuple(mean(list(col)) for col in zip(*risks)) == estimated
        print(f"U2: b={b}, riesgos óptimos {oracle}, riesgos medios ajustados {estimated}.")


def normal_moment(n):
    if n % 2:
        return 0
    return 1 if n == 0 else (n-1)*normal_moment(n-2)


def dependent_errors():
    ordered = [1, 2, 1]
    assert normal_moment(ordered[0])*normal_moment(ordered[1])*normal_moment(ordered[2]) == 0
    mixed_fourth = normal_moment(2)*normal_moment(4)*normal_moment(2)
    assert mixed_fourth-1 == 2
    for h in range(1, 7):
        future = set(range(1, h+1))
        for lag in range(-8, 9):
            displaced = {j+lag for j in future}
            assert len(future & displaced) == max(h-abs(lag), 0)
    risks = [Q(2), Q(-3)]
    assert mean(risks) == -Q(1, 2) < 0 < risks[0]
    print("U3/U4: inversión por cobertura; covarianza de cuadrados 2; solapamiento MA de caminata exacto.")


def extremes():
    p = Q(1, 4)
    def brier(q):
        return p*(q-1)**2+(1-p)*q**2
    assert brier(p) == Q(3, 16) and brier(Q(1)) == Q(3, 4)
    assert (p-1)**2 == Q(9, 16) and (1-1)**2 == 0
    assert Q(1, 3)*(1-Q(1, 4)) == 1*Q(1, 4)
    print("U5: dilema del pronosticador y empate de alertas.")


def ablation():
    xz = list(product((-1, 1), repeat=2))
    for target, expected in [
        (lambda x, z: x, (1, 0, 1, 0)),
        (lambda x, z: x+z, (2, 1, 1, 0)),
        (lambda x, z: x*z, (1, 1, 1, 0)),
    ]:
        observations = [(a, Q(target(*a))) for a in xz]
        risk = []
        for subset in [(), (0,), (1,), (0, 1)]:
            errors = []
            for a, y in observations:
                matching = [v for b, v in observations if all(a[j] == b[j] for j in subset)]
                errors.append((y-mean(matching))**2)
            risk.append(mean(errors))
        assert tuple(risk) == expected
    print("U6: aditividad y complementariedad comparadas mediante enumeración.")


if __name__ == "__main__":
    for check in [diffusion, information, dependent_errors, extremes, ablation]:
        check()
