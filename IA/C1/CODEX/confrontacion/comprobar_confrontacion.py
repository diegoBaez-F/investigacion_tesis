"""Controles finitos de la confrontación de C1. Solo biblioteca estándar."""
from fractions import Fraction as Q
from itertools import product
from math import fsum, log, pi, sqrt

SIGNS = (-1, 1)


def mean(values):
    sample = tuple(values)
    return sum(sample, Q(0)) / len(sample)


def cov(x, y):
    return mean(a * b for a, b in zip(x, y, strict=True)) - mean(x) * mean(y)


def affine():
    m = (Q(-6, 5), Q(3, 5), Q(6, 5))
    t = (-1, 1, 1)
    norm = lambda coeff: sum(x*x for x in coeff)
    assert norm(m[1:]) == Q(9, 5) and norm(t[1:]) == 2
    assert norm(m) == Q(81, 25) and norm(t) == 3
    fit = lambda coeff, x: coeff[0] + sum(a*b for a, b in zip(coeff[1:], x, strict=True))
    assert all(fit(m, (v, 2*v+1)) == fit(t, (v, 2*v+1)) == 3*v for v in SIGNS)
    third = (-2, -1, 2)
    assert all(fit(m, point) == fit(third, point) for point in ((1, 3), (-1, -1)))
    assert fit(m, (0, 0)) != fit(t, (0, 0))
    assert fit(m, (0, 1)) == fit(t, (0, 1)) == 0
    print("D1 | CE19: normas cuadradas de pendientes 9/5 y 2; normas conjuntas 81/25 y 3.")


def amplitude():
    for n in range(2, 10):
        known, estimated = 0, 0
        for eps in product(SIGNS, repeat=n+1):
            b = tuple(x+y for x, y in zip(eps[:-1], eps[1:], strict=True))
            known += all(x == 0 for x in b)
            estimated += len(set(b)) == 1
        assert known == 2 and estimated == 4
    for magnitudes, expected in [((1, 2), (5, Q(5, 2), Q(9, 4))),
                                 ((1, 3), (10, 5, 16)),
                                 ((-1, 2), (5, Q(5, 2), Q(9, 4)))]:
        g1 = mean(a*a for a in magnitudes)
        va = mean((a*a-g1)**2 for a in magnitudes)
        assert (2*g1, g1, va) == expected
        assert g1/(2*g1) == Q(1, 2)
    print("E3 | 2 y 4 trayectorias de varianza nula entre 2^(N+1) para 2 ≤ N ≤ 9.")
    print("E3 | {1,2} y {1,3}: (γ(0),γ(1))=(5,5/2) y (10,5). También control con signo.")


def bivariate():
    pooled, corrected = [], []
    for s in SIGNS:
        pairs = [(s*u, v+s*u) for u, v in product(SIGNS, repeat=2)]
        new = [(u, v+s*u) for u, v in product(SIGNS, repeat=2)]
        assert cov(*zip(*pairs)) == 1
        assert cov(*zip(*new)) == s
        for values in (pairs, new):
            x, y = zip(*values)
            assert cov(x, x)*cov(y, y) == 2
        pooled.extend(pairs)
        corrected.extend(new)
    assert cov(*zip(*pooled)) == 1
    assert cov(*zip(*corrected)) == 0
    print("E3 | covarianza dada S / global: texto de Carbon 1 / 1; variante S / 0.")


def ce27():
    conditional = {}
    for theta in (Q(-1, 2), Q(1, 2)):
        paths = [tuple(eps[t] + theta*eps[t-1] for t in range(1, 4))
                 for eps in product(SIGNS, repeat=4)]
        a, b, c = zip(*paths)
        gamma = (cov(a, a), cov(a, b), cov(a, c))
        assert gamma == (Q(5, 4), theta, 0)
        conditional[theta] = gamma
    assert {g[1]/g[0] for g in conditional.values()} == {Q(-2, 5), Q(2, 5)}
    assert mean(g[1] for g in conditional.values()) == 0
    print("CE27 | γ(0|Θ)=5/4, γ(1|Θ)=Θ; límite de ρ̂(1)=±2/5, ρ(1)=0.")


def hamilton():
    for n in range(1, 41):
        gamma = lambda h: Q(1, 1+abs(h))
        nvar = sum(gamma(t-s) for s in range(n) for t in range(n)) / n
        cesaro = mean(sum(gamma(h) for h in range(-m, m+1)) for m in range(n))
        harmonic = sum(Q(1, k) for k in range(1, n+1))
        assert nvar == cesaro == (2*(n+1)*harmonic-3*n)/n
    K = 1000
    partial = pi + 4*fsum((-1)**k/(2*k+1) for k in range(K))
    assert abs(partial-2*pi) <= 4/(2*K+1)
    n = 2**17
    values = {alpha: (1+2*fsum((1-h/n)/(1+h)**alpha for h in range(1, n)))/n
              for alpha in (0.5, 1, 2)}
    print("G1 | Identidad armónica, suma doble y Cesàro exactos para 1 ≤ T ≤ 40.")
    print(f"G1 | Rectángulo: suma simétrica parcial {partial:.8f}; 2π={2*pi:.8f}.")
    print(f"G1 | T={n}: T^.5 Var (α=.5)={sqrt(n)*values[0.5]:.5f}; "
          f"T Var/log T (α=1)={n*values[1]/log(n):.5f}; T Var (α=2)={n*values[2]:.5f}.")


if __name__ == "__main__":
    affine()
    amplitude()
    bivariate()
    ce27()
    hamilton()
    print("Pasaron todos los controles.")
