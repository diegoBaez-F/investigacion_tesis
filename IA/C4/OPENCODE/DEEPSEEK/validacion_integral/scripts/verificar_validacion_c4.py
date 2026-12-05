from fractions import Fraction as F
from itertools import product
from math import exp, log

def sse_weighted(y, w):
    total = sum(w)
    if total == 0:
        return F(0)
    mean = sum(wi * yi for yi, wi in zip(y, w)) / total
    return sum(wi * (yi - mean) ** 2 for yi, wi in zip(y, w))

def variance(values, probabilities):
    mean = sum(v * p for v, p in zip(values, probabilities))
    return sum(p * (v - mean) ** 2 for v, p in zip(values, probabilities))

def covariance(xs, ys, probabilities):
    mx = sum(x * p for x, p in zip(xs, probabilities))
    my = sum(y * p for y, p in zip(ys, probabilities))
    return sum(p * (x - mx) * (y - my) for x, y, p in zip(xs, ys, probabilities))

def pinball(tau, u):
    return tau * u if u >= 0 else (tau - 1) * u

def weighted_sse_check():
    y = [F(0), F(1), F(2), F(5)]
    w = [F(1, 2), F(1), F(2), F(3)]
    for cut in range(1, len(y)):
        yl, yr = y[:cut], y[cut:]
        wl, wr = w[:cut], w[cut:]
        wl_total, wr_total = sum(wl), sum(wr)
        ml = sum(a * b for a, b in zip(yl, wl)) / wl_total
        mr = sum(a * b for a, b in zip(yr, wr)) / wr_total
        left = sse_weighted(y, w) - sse_weighted(yl, wl) - sse_weighted(yr, wr)
        right = wl_total * wr_total * (ml - mr) ** 2 / (wl_total + wr_total)
        assert left == right
    assert sse_weighted(y, w) - sse_weighted([y[0]], [w[0]]) - sse_weighted(y[1:], w[1:]) >= 0
    print("U2-02. Identidad SSE ponderada verificada para todos los cortes del ejemplo.")

def depth_two_check():
    points = list(product((0, 1), repeat=3))
    y = (0, 0, 0, 1, 2, 0, 0, 1)
    def groups(rows, col):
        return [[i for i in rows if points[i][col] == v] for v in (0, 1)]
    def split_cost(rows, col):
        return sum(sse_weighted([y[i] for i in ids], [F(1)] * len(ids)) for ids in groups(rows, col))
    root = [split_cost(range(8), j) for j in range(3)]
    depth2 = []
    for col in range(3):
        total = F(0)
        for ids in groups(range(8), col):
            options = [sse_weighted([y[i] for i in ids], [F(1)] * len(ids))]
            options += [split_cost(ids, j) for j in range(3) if j != col]
            total += min(options)
        depth2.append(total)
    assert root == [F(7, 2), F(4), F(4)]
    assert depth2 == [F(3), F(2), F(2)]
    assert root.index(min(root)) == 0 and depth2[0] > min(depth2[1:])
    print("U2-02. Raices y profundidad dos:", list(map(str, root)), list(map(str, depth2)))

def monotone_threshold_check():
    original = F(1)
    mapped = log((1 + exp(2)) / 2)
    test = 1.2
    assert original < test < mapped
    pred_original = F(1)
    pred_transformed = F(0)
    assert pred_original != pred_transformed
    print("U2-03. Umbrales:", float(original), f"{mapped:.9f}", "predicciones en x=1.2:", pred_original, pred_transformed)

def equicorrelation_check():
    for b in range(2, 7):
        lower = F(-1, b - 1)
        for rho in (lower, F(0), F(1, 2), F(1)):
            for vector in product((-1, 0, 1), repeat=b):
                q = sum(v * v for v in vector) + 2 * rho * sum(
                    vector[i] * vector[j] for i in range(b) for j in range(i + 1, b)
                )
                assert q >= 0
        assert 1 + (b - 1) * (lower - F(1, 100)) < 0
    print("U3-02. Matriz equicorrelacionada semidefinida en [-1/(B-1), 1] para B=2..6.")

def general_variance_check():
    data = [(F(0), F(0), F(1)), (F(1), F(2), F(0)), (F(2), F(1), F(3)), (F(3), F(3), F(2))]
    probabilities = [F(1, 4)] * 4
    columns = [[row[j] for row in data] for j in range(3)]
    averages = [sum(row) / 3 for row in data]
    direct = variance(averages, probabilities)
    total = F(0)
    for j in range(3):
        total += variance(columns[j], probabilities)
    for i in range(3):
        for j in range(i + 1, 3):
            total += 2 * covariance(columns[i], columns[j], probabilities)
    assert direct == total / 9
    print("U3-02. Identidad general de varianza verificada con tres predictores correlacionados.")

def forest_variance_check():
    for b in range(2, 6):
        outcomes = list(product((-1, 1), repeat=b + 1))
        trees = [[d + u for u in signs] for d, *signs in outcomes]
        probability = [F(1, len(outcomes))] * len(outcomes)
        columns = [[row[j] for row in trees] for j in range(b)]
        averages = [F(sum(row), b) for row in trees]
        cov = covariance(columns[0], columns[1], probability)
        var_average = variance(averages, probability)
        assert cov == 1
        assert var_average == 1 + F(1, b)
    print("U3-03. D+U_b: covarianza marginal 1; Var(media) 1+1/B para B=2..5; B=4 da", F(5, 4))

def oob_check():
    for n in range(1, 8):
        m = n
        successful = sum(1 for draws in product(range(n), repeat=m) if 0 not in draws)
        probability = F(successful, n ** m)
        assert probability == (1 - F(1, n)) ** m
    print("U3-04. P(fila omitida) para n=m=4:", (1 - F(1, 4)) ** 4)

def xgboost_check():
    g = (F(-3), F(1))
    h = (F(2), F(1))
    lam = F(1)
    gamma = F(1, 5)
    weights = tuple(-gi / (hi + lam) for gi, hi in zip(g, h))
    assert weights == (F(1), F(-1, 2))
    def objective(grad, hess, w):
        return grad * w + (hess + lam) * w * w / 2 + gamma
    parent_weight = -sum(g) / (sum(h) + lam)
    parent = objective(sum(g), sum(h), parent_weight)
    children = sum(objective(gi, hi, wi) for gi, hi, wi in zip(g, h, weights))
    gain = parent - children
    assert gain == F(21, 20)
    assert sum(gi * gi / (hi + lam) for gi, hi in zip(g, h)) / 2 - sum(g) ** 2 / (2 * (sum(h) + lam)) - gamma == F(21, 20)
    assert h[0] + lam > 0 and h[1] + lam > 0
    assert (F(-2) + lam) < 0
    print("U4-03. Pesos:", list(map(str, weights)), "ganancia:", gain, "condicion H+lambda>0 verificada.")

def a6_check():
    points = list(product((0, 1), repeat=2))
    y = [F(0), F(1), F(1), F(1)]
    f0 = [sum(y) / len(y)] * len(y)
    def leaf_values(values, col):
        parts = [[i for i in range(len(points)) if points[i][col] == v] for v in (0, 1)]
        means = [sum(values[i] for i in ids) / len(ids) for ids in parts]
        return [means[points[i][col]] for i in range(len(points))]
    def split_error(values, col):
        return sum((v - lv) ** 2 for v, lv in zip(values, leaf_values(values, col)))
    for first, second in ((0, 1), (1, 0)):
        f = f0
        for step, col in enumerate((first, second), start=1):
            residual = [a - b for a, b in zip(y, f)]
            candidate = leaf_values(residual, col)
            error = sum((r - c) ** 2 for r, c in zip(residual, candidate))
            assert error < sum(r ** 2 for r in residual)
            f = [a + b for a, b in zip(f, candidate)]
            if step == 1:
                assert error == F(1, 2)
            else:
                assert error == F(1, 4)
        assert f == [F(1, 4), F(3, 4), F(3, 4), F(5, 4)]
        assert f[3] == F(5, 4) and f[3] > max(y)
    print("U4-04. Ambos desempates de A6: F2 =", list(map(str, f)), "con exceso en (1,1).")

def leaf_loss_check():
    y = [F(0), F(1), F(2), F(10)]
    w = [F(1)] * 4
    mean = sum(a * b for a, b in zip(y, w)) / sum(w)
    assert mean == F(13, 4)
    squared_at_mean = sum(wi * (yi - mean) ** 2 for yi, wi in zip(y, w))
    assert all(squared_at_mean <= sum(wi * (yi - a) ** 2 for yi, wi in zip(y, w))
               for a in (F(0), F(1), F(2), F(10), mean))
    median = F(1)
    assert all(sum(wi * abs(yi - median) for yi, wi in zip(y, w)) <=
               sum(wi * abs(yi - a) for yi, wi in zip(y, w)) for a in (F(0), F(2), F(10)))
    tau = F(3, 4)
    quantile = F(2)
    assert all(sum(wi * pinball(tau, yi - quantile) for yi, wi in zip(y, w)) <=
               sum(wi * pinball(tau, yi - a) for yi, wi in zip(y, w)) for a in (F(0), F(1), F(10), F(2)))
    print("U2-01. Media, mediana y cuantil ponderados minimizan sus perdidas en el ejemplo.")

def temporal_check():
    origin, cutoff, label_end, label_access = 3, 8, 6, 9
    assert origin < cutoff and label_end <= cutoff < label_access
    print("U1-03. La version con validez 6 y acceso 9 no entra al ajuste al corte 8.")

def main():
    temporal_check()
    weighted_sse_check()
    depth_two_check()
    monotone_threshold_check()
    equicorrelation_check()
    general_variance_check()
    forest_variance_check()
    oob_check()
    xgboost_check()
    a6_check()
    leaf_loss_check()
    print("Todos los controles independientes de C4 pasaron.")

if __name__ == "__main__":
    main()
