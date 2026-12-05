"""Controles finitos exactos de U04; las pruebas de límites están en el informe."""
from fractions import Fraction as Q
from itertools import product

SIGNS = (-1, 1)


def mean(values):
    values = list(values)
    return sum(values, Q(0)) / len(values)


def sample_cov(values, lag, pair_count=True, center=None):
    count = len(values)
    center = mean(values) if center is None else center
    total = sum((left - center) * (right - center)
                for left, right in zip(values, values[lag:]))
    return Q(total) / (count - lag if pair_count else count)


def common_level_and_amplitude():
    n = 5
    sign_paths = list(product(SIGNS, repeat=n))
    paths = [(a, tuple(a + e for e in eps))
             for a, eps in product(SIGNS, sign_paths)]
    assert mean(mean(y) for a, y in paths) == 0
    assert mean(mean(y)**2 for a, y in paths) == 1 + Q(1, n)
    assert mean((mean(y) - a)**2 for a, y in paths) == Q(1, n)
    print(f"C1-U04-04 | A aditivo en {{−1,+1}}, N={n}: Var(media) = 1 + 1/{n}")

    paths = [(a, tuple(a * e for e in eps))
             for a, eps in product((1, 2), sign_paths)]
    assert mean(mean(u)**2 for a, u in paths) == Q(5, 2*n)
    for a, u in paths:
        assert sample_cov(u, 0, center=0) == a*a
    assert mean((sample_cov(u, 0, center=0) - Q(5, 2))**2 for a, u in paths) == Q(9, 4)
    print(f"C1-U04-07 | amplitud compartida, N={n}: Var(media) = 5/{2*n}; "
          "media de cuadrados = A²; ECM respecto de 5/2 = 9/4")


def periodic_phase():
    pattern = (-1, 1)
    gamma = [mean(pattern[j] * pattern[(j + lag) % 2] for j in range(2))
             for lag in range(6)]
    assert gamma == [1, -1, 1, -1, 1, -1]
    for n in (2, 3, 4, 5):
        direct = mean(mean(pattern[(t + j) % 2] for t in range(n))**2
                      for j in range(2))
        triangular = (1 + 2 * sum((1 - Q(h, n)) * (-1)**h for h in range(1, n))) / Q(n)
        assert direct == triangular == Q(n % 2, n*n)
    print("C1-U04-04/07 | fase uniforme, periodo 2: γ(h) = (−1)^h; "
          "Var(media) = 0 si N es par y 1/N² si N es impar")


def normalization():
    values = (-1, 0, 1)
    assert sample_cov(values, 0) == Q(2, 3)
    assert sample_cov(values, 2) == -1
    assert sample_cov(values, 2, pair_count=False) == Q(-1, 3)
    determinant = sample_cov(values, 0)**2 - sample_cov(values, 2)**2
    assert determinant == Q(-5, 9)
    print("C1-U04-05 | muestra (−1,0,1): γ̂(2) = −1/3 con N y −1 con N−h; "
          "determinante correspondiente a N−h = −5/9")


def vector_and_lagged_product():
    n = 4
    sign_paths = list(product(SIGNS, repeat=n))
    for b in SIGNS:
        v_paths = [tuple(b * x for x in eps) for eps in sign_paths]
        assert sorted(v_paths) == sorted(sign_paths)
        for eps, v in zip(sign_paths, v_paths, strict=True):
            assert mean(x*y for x, y in zip(eps, v, strict=True)) == b
    cross = mean(b for b, eps in product(SIGNS, sign_paths))
    assert cross == 0
    print("C1-U04-06 | dos canales iid: covarianza cruzada poblacional = 0; "
          "promedio contemporáneo del producto = B")

    sign_paths = list(product(SIGNS, repeat=n+1))
    estimates = []
    for a in (1, 2):
        conditional = []
        for eps in sign_paths:
            v = tuple(a * (left + right) for left, right in zip(eps, eps[1:]))
            conditional.append(sample_cov(v, 1, center=0))
        assert mean(conditional) == a*a
        estimates.extend(conditional)
    assert mean(estimates) == Q(5, 2)
    print("C1-U04-07 | V_t = A(ε_t + ε_{t−1}): esperanza de producto a h=1 "
          "condicionada en A = A²; γ(1) = 5/2")


if __name__ == "__main__":
    common_level_and_amplitude()
    periodic_phase()
    normalization()
    vector_and_lagged_product()
    print("Todos los controles exactos pasaron.")
