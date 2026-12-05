#!/usr/bin/env python3
"""Controles reproducibles de C4 a partir de ejemplos analíticos, sin datos externos."""
from fractions import Fraction as F
from itertools import product
from math import exp, log


def sse(values):
    if not values:
        return F(0)
    return sum(v * v for v in values) - F(sum(values)**2, len(values))


def groups(points, rows, col):
    return [[i for i in rows if points[i][col] == v] for v in (0, 1)]


def leaf_values(points, y, col):
    parts = groups(points, range(len(y)), col)
    values = [F(sum(y[i] for i in ids), len(ids)) for ids in parts]
    return [values[x[col]] for x in points]


def compare_splits():
    # La mejor raíz a profundidad uno es x1. La mejor raíz a profundidad dos es otra.
    points = list(product((0, 1), repeat=3))
    y = (0, 0, 0, 1, 2, 0, 0, 1)

    def cost_split(rows, col):
        return sum(sse([y[i] for i in ids]) for ids in groups(points, rows, col))

    root = [cost_split(range(8), j) for j in range(3)]
    depth2 = [
        sum(min([sse([y[i] for i in ids])] +
                [cost_split(ids, j) for j in range(3) if j != col])
            for ids in groups(points, range(8), col)) for col in range(3)
    ]
    assert root == [F(7, 2), 4, 4] and depth2 == [3, 2, 2]
    gain = sse(y) - root[0]
    means = [F(sum(y[i] for i in ids), len(ids)) for ids in groups(points, range(8), 0)]
    assert gain == 2 * (means[0] - means[1])**2 == F(1, 2)
    original = 1
    transformed_back = log((1 + exp(2))/2)
    assert original < 1.2 < transformed_back
    print("U2. SSE tras corte inicial:", list(map(str, root)))
    print("U2. SSE mínimo para cada raíz a profundidad dos:", list(map(str, depth2)))
    print("U2. Ganancia de la mejor raíz inmediata:", gain)
    print(f"U2. Umbrales en escala original {original} y {transformed_back:.9f}; x=1.2 cambia de hoja.")


def boosting_check():
    points = list(product((0, 1), repeat=2))
    y = tuple(map(F, (0, 1, 1, 1)))
    f0 = [sum(y)/len(y)] * len(y)
    for first, second in ((0, 1), (1, 0)):
        f = f0.copy()
        for step, chosen in enumerate((first, second), start=1):
            residual = [target - fitted for target, fitted in zip(y, f)]
            candidates = [leaf_values(points, residual, column) for column in (0, 1)]
            errors = [sum((r - fitted)**2 for r, fitted in zip(residual, candidate))
                      for candidate in candidates]
            assert errors[chosen] < sum(r**2 for r in residual)
            if step == 1:
                assert errors[0] == errors[1] == F(1, 2)
            else:
                assert errors[chosen] == F(1, 4) < errors[first] == F(1, 2)
            f = [a + b for a, b in zip(f, candidates[chosen])]
            print(f"U4. Inicio x{first + 1}, F{step}: {list(map(str, f))}; "
                  f"SSE de cortes en x1 y x2: {list(map(str, errors))}")
        assert f == [F(1, 4), F(3, 4), F(3, 4), F(5, 4)]
        assert f[-1] > max(y) and sum((a - b)**2 for a, b in zip(y, f)) == F(1, 4)


def average_trees_check():
    # T_b=D+U_b; D y U_b son signos simétricos e independientes.
    n = 4
    outcomes = list(product((-1, 1), repeat=n+1))
    values = [[d+u for u in signs] for d,*signs in outcomes]
    power = sum(F(sum(v),n)**2 for v in values) / len(values)
    pair = F(sum(v[0]*v[1] for v in values),len(values))
    assert pair == 1 and power == 1+F(1,n)
    rows = list(product(range(4), repeat=4))
    oob = F(sum(0 not in row for row in rows),len(rows))
    assert oob == (1-F(1,n))**n
    print("U3. Covarianza marginal:", pair, "varianza del promedio:", power, "P(OOB) N=4:", oob)


def xgboost_check():
    # Pérdida cuadrática con factor 1/2 y objetivo regularizado de un árbol.
    g, h, lam, gamma = (F(-3), F(1)), (2,1), F(1), F(1,5)

    def optimum(grad, hess, w):
        return grad*w+F(hess+lam,2)*w*w+gamma

    w = tuple(-gi/(hi+lam) for gi,hi in zip(g,h))
    parent = -sum(g)/(sum(h)+lam)
    score = optimum(sum(g),sum(h),parent)-sum(optimum(gi,hi,wi) for gi,hi,wi in zip(g,h,w))
    gain = sum(gi*gi/(hi+lam) for gi,hi in zip(g,h))/2-sum(g)**2/(2*(sum(h)+lam))-gamma
    assert gain == score == F(21,20)
    print("U4. Pesos regulares", list(map(str,w)), "y ganancia XGBoost", gain)


def temporal_check():
    # Una etiqueta con validez final en 6 se recibe en 9. Corte de ajuste en 8.
    origin, cutoff, label_end, label_access = 3, 8, 6, 9
    assert origin < cutoff and label_end <= cutoff < label_access
    # Dos historias con misma media y diferente último valor admiten predicciones distintas.
    pair_a,pair_b=(0,2),(2,0)
    assert sum(pair_a) == sum(pair_b) and pair_a[-1]!=pair_b[-1]
    print("U1. La etiqueta con validez 6 y acceso 9 se excluye del ajuste al corte 8.")
    print("U1. Ventanas (0,2) y (2,0) tienen media 1 y distinta última lectura.")


if __name__ == "__main__":
    temporal_check()
    compare_splits()
    average_trees_check()
    boosting_check()
    xgboost_check()
