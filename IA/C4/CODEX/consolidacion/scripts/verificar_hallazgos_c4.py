#!/usr/bin/env python3
"""Controles reproducibles de los seis hallazgos de C4, sin datos externos."""

from fractions import Fraction as F
from itertools import product


def mean(values):
    return sum(values) / F(len(values))


def loss_pinball(action, result, tau):
    return tau * max(result - action, 0) + (1 - tau) * max(action - result, 0)


def check_pinball():
    tau, delta = F(3, 4), F(1, 8)
    for residual, expected in ((1, tau), (-1, tau - 1)):
        slope = (loss_pinball(delta, residual, tau) - loss_pinball(0, residual, tau)) / delta
        assert -slope == expected
    low = -(loss_pinball(delta, 0, tau) - loss_pinball(0, 0, tau)) / delta
    high = -(loss_pinball(0, 0, tau) - loss_pinball(-delta, 0, tau)) / delta
    assert (low, high) == (tau - 1, tau)
    print(f"H-01. Negativo de la derivada: {tau} y {tau-1}. Empate: [{low}, {high}].")


def check_availability():
    lag, label_valid, label_access = 0, 6, 9
    histories = [(lag, later_value, label_valid, label_access) for later_value in (0, 1)]
    cutoff_i, cutoff_n = 4, 8
    assert label_valid <= cutoff_n < label_access
    assert all(h[0] == 0 for h in histories)
    later_access = 7
    assert cutoff_i < later_access <= cutoff_n
    transformed = [F(h[0]) - mean(h[:2]) for h in histories]
    assert transformed == [0, F(-1, 2)]
    print(f"H-02. Entrada de origen idéntica. Centrado al corte de ajuste: {transformed[0]}, {transformed[1]}.")
    print("      La validez 6 no hace accesible al corte 8 la etiqueta recibida en 9.")


def check_forest_risk():
    for size in (1, 2, 4):
        # X=D y Y=3D son dependientes de D. El predictor medio evaluado es 2D.
        draws = list(product((-1, 1), repeat=size + 1))
        finite, averaged, coupled = [], [], []
        for data, *seeds in draws:
            x, y = data, 3 * data
            trees = [data + x + seed for seed in seeds]
            finite.append((y - mean(trees))**2)
            averaged.append((y - (data + x))**2)
            coupled.append((seeds[0] - mean(seeds))**2)
        assert mean(finite) == mean(averaged) + F(1, size)
        assert mean(coupled) == 1 - F(1, size)
        print(f"H-03. B={size}: riesgo {mean(finite)}, riesgo medio {mean(averaged)}, "
              f"término MC {F(1,size)}. Acoplar Y a una semilla: {mean(coupled)} en lugar de {1+F(1,size)}.")


def stump_at_zero(trajectory, origins):
    samples = [(trajectory[i], trajectory[i+1]) for i in origins]
    allowed = {x for x, _ in samples}
    # En el ejemplo binario sólo existe un corte no trivial. Se permite una hoja de tamaño uno.
    if len(allowed) == 1:
        return mean([y for _, y in samples])
    return mean([y for x, y in samples if x == 0])


def check_oob():
    sample = (1, 2, 2)
    trajectories = ((0, 1, 0, 1), (0, 0, 0, 1))
    assert 0 not in sample and 1 in sample
    assert all(trajectory[0] == 0 for trajectory in trajectories)
    assert trajectories[0][1] == 1 and trajectories[1][1] == 0
    predictions = [stump_at_zero(trajectory, sample) for trajectory in trajectories]
    assert predictions == [1, F(2, 3)]
    possible = list(product(range(3), repeat=3))
    omit = F(sum(0 not in drawn for drawn in possible), len(possible))
    draw = F(possible.count(sample), len(possible))
    assert omit == F(8, 27) and draw == F(1, 27)
    assert all(trajectory in list(product((0, 1), repeat=4)) for trajectory in trajectories)
    print(f"H-04. P(omitir 0)={omit}; P(1,2,2)={draw}. Cada trayectoria tiene probabilidad 1/16.")
    print(f"      En origen 0 las predicciones OOB son {predictions[0]} y {predictions[1]}.")


def check_shrinkage():
    def nonconvex(step):
        return (step - 1)**2 * (1 + step + 16 * step**2)

    start, complete, contracted = nonconvex(0), nonconvex(1), nonconvex(F(1, 2))
    slope_at_zero = -2 * 1 + 1
    assert (start, complete, contracted, slope_at_zero) == (1, 0, F(11, 8), -1)
    assert min((1 + eta)**2 for eta in (1, 2)) > (1 + 0)**2
    assert (1 - F(1, 2))**2 <= (1 - F(1, 2))
    print(f"H-05. No convexa: inicio {start}, derivada {slope_at_zero}, "
          f"mínimo {complete}, paso contraído {contracted}.")


def check_curvature():
    def quadratic(weight, grad, curvature):
        return grad * weight + curvature * weight**2 / 2

    assert quadratic(F(3), 0, 0) == quadratic(F(-8), 0, 0) == 0
    for size in (1, 10, 100):
        assert quadratic(F(-size), 2, 0) == -2 * size
        assert quadratic(F(size), 0, -2) == -size**2

    def true_objective(weight):
        return 1 - weight + weight**2 / 2 + 16 * weight**4 + weight**2 / 2

    g, h, penalty = F(-1), F(1), F(1)
    weight = -g / (h + penalty)
    approximate_change = quadratic(weight, g, h + penalty)
    actual = true_objective(weight)
    assert (weight, approximate_change, true_objective(F(0)), actual) == (F(1, 2), F(-1, 4), 1, F(7, 4))
    print(f"H-06. Curvatura positiva: w={weight}, cambio aproximado {approximate_change}, "
          f"objetivo original regularizado {true_objective(F(0))} -> {actual}.")
    print("      Se verifican ejemplos de contribución plana, lineal y cóncava.")


if __name__ == "__main__":
    check_pinball()
    check_availability()
    check_forest_risk()
    check_oob()
    check_shrinkage()
    check_curvature()
