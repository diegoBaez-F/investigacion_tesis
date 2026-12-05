"""Controles exactos de la adenda U02 y las fichas U03. Solo biblioteca estándar."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product

SIGNS = (-1, 1)


def mean(values):
    sample = list(values)
    return sum(sample, F(0)) / len(sample)


def covariance(a, b):
    return mean(x * y for x, y in zip(a, b, strict=True)) - mean(a) * mean(b)


def transpose(matrix):
    return tuple(zip(*matrix))


def matmul(a, b):
    return tuple(
        tuple(sum(x * y for x, y in zip(row, col, strict=True)) for col in transpose(b))
        for row in a
    )


def check_windows():
    blocks, averages, shared = [], [], []
    for a, b0, b1, s0, s1 in product((1, 2), (-2, -1, 1, 2), (-2, -1, 1, 2), SIGNS, SIGNS):
        u = (b0 + a*s0, b0 - a*s0, b1 + a*s1, b1 - a*s1)
        w = (F(u[0] + u[1], 2), F(u[2] + u[3], 2))
        assert w == (b0, b1)
        blocks.append(u)
        averages.append(w)
        shared.append((abs(u[0] - u[1]) // 2, abs(u[2] - u[3]) // 2))
    columns = transpose(blocks)
    cov = tuple(tuple(covariance(a, b) for b in columns) for a in columns)
    assert all(mean(col) == 0 for col in columns)
    assert cov == tuple(tuple(5 * (i == j) for j in range(4)) for i in range(4))
    weights = Counter(shared)
    prob_a2 = mean(a == 2 for a, _ in shared)
    prob_both = F(weights[(2, 2)], len(shared))
    assert prob_a2 == prob_both == F(1, 2)
    joint = Counter(averages)
    p0, p1 = (Counter(col) for col in transpose(averages))
    for x, y in product(p0, p1):
        assert joint[x, y] * len(averages) == p0[x] * p1[y]
    assert covariance(*([x for x, _ in averages], [y for _, y in averages])) == 0
    assert all(covariance(c, c) == F(5, 2) for c in transpose(averages))
    print("Adenda U02-A | medias de U = 0, Cov(U) = 5 I_4")
    print(f"Adenda U02-A | evento compartido = {prob_both}, producto = {prob_a2**2}")
    print("Adenda U02-A | W_j = B_j, Var(W_j) = 5/2, ley conjunta = producto")


def check_redundancy():
    rows = [(v, 2*v + 1, 3*v + e) for v, e in product(SIGNS, repeat=2)]
    x1, x2, y = transpose(rows)
    sigma = tuple(tuple(covariance(a, b) for b in (x1, x2)) for a in (x1, x2))
    c = tuple((covariance(x, y),) for x in (x1, x2))
    assert sigma == ((1, 2), (2, 4))
    assert c == ((3,), (6,))
    pinv = tuple(tuple(s / 25 for s in row) for row in sigma)
    left, right = matmul(sigma, pinv), matmul(pinv, sigma)
    assert matmul(left, sigma) == sigma and matmul(right, pinv) == pinv
    assert transpose(left) == left and transpose(right) == right
    ((b1,), (b2,)) = matmul(pinv, c)
    a = mean(y) - b1*mean(x1) - b2*mean(x2)
    assert (a, b1, b2) == (F(-6, 5), F(3, 5), F(6, 5))
    assert all(a + b1*v + b2*w == 3*v for v, w, _ in rows)
    assert mean((obs - (a + b1*v + b2*w))**2 for v, w, obs in rows) == 1
    print("C1-U03-06 | rango = 1, cuatro identidades de Penrose verificadas")
    print(f"C1-U03-06 | (a, b1, b2) = ({a}, {b1}, {b2}), predictor = 3V, ECM = 1")


def check_gaussian_example():
    moments = [1, 0]
    for order in range(2, 5):
        moments.append((order - 1) * moments[order - 2])
    _, first, second, third, fourth = moments
    assert moments == [1, 0, 1, 0, 3]
    cov_xy = third - first * second
    ecm_cond = 1
    ecm_affine = fourth - second**2 + ecm_cond
    assert (cov_xy, ecm_cond, ecm_affine, ecm_affine - ecm_cond) == (0, 1, 3, 2)
    print("C1-U03-07 | momentos normales exactos [1, 0, 1, 0, 3]")
    print(f"C1-U03-07 | Cov(X,Y) = {cov_xy}, ECM condicional = {ecm_cond}, "
          f"ECM afín = {ecm_affine}, brecha = {ecm_affine - ecm_cond}")


def check_history():
    groups = defaultdict(list)
    unconditional = []
    for a, s_old, s_recent, s_next in product((1, 2), SIGNS, SIGNS, SIGNS):
        next_u = a*s_next
        groups[(a*s_old, a*s_recent)].append(next_u)
        unconditional.append(next_u)
    assert Counter(unconditional) == {-2: 4, -1: 4, 1: 4, 2: 4}
    assert mean(unconditional) == 0 and mean(u*u for u in unconditional) == F(5, 2)
    for observation, next_values in groups.items():
        a = abs(observation[-1])
        assert Counter(next_values) == {-a: 1, a: 1}
        assert mean(next_values) == 0 and mean(u*u for u in next_values) == a*a
    print("C1-U03-08 | media incondicional y de cada historia = 0")
    print("C1-U03-08 | ley incondicional uniforme en {−2,−1,1,2}; varianza = 5/2")
    print("C1-U03-08 | historia observada: ley uniforme en {−A,+A}; varianza = A²")


if __name__ == "__main__":
    check_windows()
    check_redundancy()
    check_gaussian_example()
    check_history()
    print("Todos los controles exactos pasaron.")
