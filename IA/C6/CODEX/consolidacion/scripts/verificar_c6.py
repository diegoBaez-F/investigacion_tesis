#!/usr/bin/env python3
"""Controles exactos con biblioteca estándar de Python 3."""
from fractions import Fraction as Q
from itertools import product


def transpose(matrix):
    return list(zip(*matrix))


def mul(left, right):
    return [[sum(x * y for x, y in zip(row, col))
             for col in transpose(right)] for row in left]


def inner(left, right):
    return sum(x * y for left_row, right_row in zip(left, right)
               for x, y in zip(left_row, right_row))


def rank(matrix):
    rows = [list(map(Q, row)) for row in matrix]
    count = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(count, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[count], rows[pivot] = rows[pivot], rows[count]
        for i in range(count + 1, len(rows)):
            factor = rows[i][column] / rows[count][column]
            rows[i] = [x - factor * y for x, y in zip(rows[i], rows[count])]
        count += 1
    return count


def check_lora():
    a = [[1, 2, -1], [3, 1, 4]]
    b = [[1, 0], [0, 1], [2, 3]]
    origin = [[2, 0, 1], [1, 2, 0], [0, 1, 2]]
    scale = Q(3, 2)

    def effective(aa, bb):
        return [[w + scale * update for w, update in zip(wr, ur)]
                for wr, ur in zip(origin, mul(bb, aa))]

    def loss(aa, bb):
        w = effective(aa, bb)
        return inner(w, w) / 2

    g = effective(a, b)
    assert rank(mul(b, a)) == 2 and rank(origin) == 3
    for factor, grad, is_a in [(a, mul(transpose(b), g), True),
                               (b, mul(g, transpose(a)), False)]:
        for i, j in product(range(len(factor)), range(len(factor[0]))):
            args = []
            for step in (Q(1, 7), -Q(1, 7)):
                moved = [row.copy() for row in factor]
                moved[i][j] += step
                args.append(loss(moved, b) if is_a else loss(a, moved))
            # En la coordenada perturbada la pérdida es cuadrática.
            assert (args[0] - args[1]) / Q(2, 7) == scale * grad[i][j]
    zero_b = [[0, 0] for _ in b]
    assert effective(a, zero_b) == origin
    assert not any(map(any, mul(transpose(zero_b), origin)))
    assert any(map(any, mul(origin, transpose(a))))
    print("C6-07: rango(BA)=2; gradientes de A y B exactos; B=0 y A no nula.")


def check_representation():
    centers = range(-2, 3)
    grid = [Q(i, 8) for i in range(-32, 33)]
    reconstructed = [min(centers, key=lambda c: (abs(x - c), -c)) for x in grid]
    errors = [abs(x - qx) for x, qx in zip(grid, reconstructed)]
    assert max(e for x, e in zip(grid, errors) if abs(x) <= 2) == Q(1, 2)
    assert errors[-1] == 2
    s = Q(5, 2)
    assert max(s * e for x, e in zip(grid, errors) if abs(x) <= 2) == s / 2
    print("C6-09: error máximo interior=1/2, error en z=4 igual a 2.")


def check_laws():
    kernel = {0: Q(1, 4), 1: Q(3, 4)}
    law = {(a, b): kernel[a] * (Q(3, 4) if a == b else Q(1, 4))
           for a, b in product(kernel, repeat=2)}
    assert sum(law.values()) == 1 and law[1, 1] == Q(9, 16)
    positive = {(0, 0): Q(1, 2), (1, 1): Q(1, 2)}
    negative = {(0, 1): Q(1, 2), (1, 0): Q(1, 2)}
    independent = {pair: Q(1, 4) for pair in product(kernel, repeat=2)}
    for joint, expected in [(positive, 1), (negative, 0), (independent, Q(1, 2))]:
        assert all(sum(p for x, p in joint.items() if x[j]) == Q(1, 2)
                   for j in range(2))
        assert sum(p * (sum(x) - 1)**2 for x, p in joint.items()) == expected
    print("C6-10/12: producto autorregresivo normalizado; mismas marginales y varianzas de suma 1, 0 y 1/2.")


def check_transfer():
    losses = [0, 4, 4, 4]
    assert Q(sum(losses), 4) == 3 and Q(losses[0] + losses[1], 2) == 2
    assert Q(sum((x - (-x))**2 for x in (-1, 1)), 2) == 4
    assert Q(sum((0 - (-x))**2 for x in (-1, 1)), 2) == 1
    assert Q(sum((u - v)**2 for u, v in product((-1, 1), repeat=2)), 4) == 2
    for n in (1, 5, 50):
        ps = [Q(3, 4**j) for j in range(1, n + 1)]
        pt = [Q(1, 2**j) for j in range(1, n + 1)]
        assert sum(q**2 / p for p, q in zip(ps, pt)) == Q(n, 3)
    worlds = [("historia común", -1), ("historia común", 1)]
    assert len({x for x, _ in worlds}) == 1 and len({y for _, y in worlds}) == 2
    print("C6-02/03/04/19/22: pesos 2 vs 3; riesgos 0, 4 y 1; segundo momento parcial n/3; control por procedencia.")


if __name__ == "__main__":
    check_transfer()
    check_lora()
    check_representation()
    check_laws()
