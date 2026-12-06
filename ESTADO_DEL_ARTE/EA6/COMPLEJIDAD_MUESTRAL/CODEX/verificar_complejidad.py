"""Controles exactos de ejemplos sintéticos. Ejecutar con Python 3.8 o posterior."""
from fractions import Fraction as F
from itertools import product


def mean(values):
    return sum(values, F(0)) / len(values)


def variance(values):
    center = mean(values)
    return mean([(value - center) ** 2 for value in values])


def covariance(left, right):
    lm, rm = mean(left), mean(right)
    return mean([(x - lm) * (y - rm) for x, y in zip(left, right)])


def excess_risk(n, p, norm_squared=F(0), noise_variance=F(1)):
    if n > p + 1:
        return noise_variance * F(p, n - p - 1)
    if p > n + 1:
        return (1 - F(n, p)) * norm_squared + noise_variance * F(n, p - n - 1)
    raise ValueError("Esperanza infinita en la frontera con ruido positivo")


n = 8
squared_design = F(1, n)
assert n * squared_design == 1
rare_probability = (1 - F(1, 1000)) ** 1000
assert F(36, 100) < rare_probability < F(37, 100)
print(f"CM-01: suma del diseño escalar al cuadrado = 1; P(sin señal) = {float(rare_probability):.6f}")

# Diseño diagonal con s² = 4, 1. Ridge lambda = 1 y errores equiprobables.
factors = [F(4, 5), F(1, 2)]
train, test = [], []
for noise in product((-1, 1), repeat=2):
    fitted = [a * y for a, y in zip(factors, noise)]
    for replica in product((-1, 1), repeat=2):
        train.append(mean([(f - y) ** 2 for f, y in zip(fitted, noise)]))
        test.append(mean([(f - y) ** 2 for f, y in zip(fitted, replica)]))
assert mean(test) - mean(train) == sum(factors) == F(13, 10)
assert sum(a**2 for a in factors) == F(89, 100)
spectrum = [F(1), F(1, 100), F(1, 100)]
print(f"CM-03: df = {sum(factors)}; varianza total = 89/100; optimismo medio = 13/10")
print(f"CM-03: rangos espectrales = {sum(spectrum) / max(spectrum)}, {sum(spectrum)**2 / sum(x**2 for x in spectrum)}")

paths = [[a * sign for sign in signs] for a in (1, 2) for signs in product((-1, 1), repeat=n)]
values = list(zip(*paths))
assert covariance(values[0], values[1]) == 0
assert variance(values[0]) / variance([mean(path) for path in paths]) == n
squares = [[x**2 for x in path] for path in paths]
assert variance([path[0] for path in squares]) / variance([mean(path) for path in squares]) == 1
print(f"CM-04: n = {n}, n_ef(U) = {n}, n_ef(U²) = 1")

for n in (10, 100, 1000):
    p = n**2
    pure_noise = excess_risk(n, p)
    unit_signal = excess_risk(n, p, F(1))
    assert unit_signal - pure_noise == 1 - F(n, p)
    print(f"CM-05: n={n}, p={p}, exceso sin señal={float(pure_noise):.6f}, con señal={float(unit_signal):.6f}")
assert excess_risk(10, 20) > excess_risk(5, 20)
print("CM-07: para p=20 sin señal, el exceso sube de 5/14 a 10/9 al crecer n de 5 a 10.")

pairs = list(product((-1, 1), repeat=2))
assert mean([x2 for x1, x2 in pairs if x1 == 1]) == 0
assert mean([x2**2 for x1, x2 in pairs]) == 1
print("CM-06: la representación X1 conserva el blanco fuente y pierde toda la señal objetivo X2.")
