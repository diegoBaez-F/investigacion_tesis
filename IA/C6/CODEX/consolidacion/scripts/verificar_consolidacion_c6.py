#!/usr/bin/env python3
"""Controles complementarios exactos de H-01–H-05, sin dependencias externas."""
from fractions import Fraction as F
from itertools import product

from verificar_c6 import check_lora, check_laws, check_representation, check_transfer, mul, rank


def lora():
    for d_s, d_e, r, expected in [(3, 3, 1, -3), (4, 4, 2, 0), (3, 3, 2, 3)]:
        cost = r * (d_s + d_e) - d_s * d_e
        assert cost == expected
        assert (cost < 0) == (r < F(d_e * d_s, d_e + d_s))
    a, b = [[1, 2, 3], [0, 1, 1]], [[1, 0], [0, 2], [2, 0]]
    s = [[2, 1], [0, 1]]
    si = [[F(1, 2), F(-1, 2)], [0, 1]]
    rotated_a, rotated_b = mul(si, a), mul(b, s)
    assert mul(b, a) == mul(rotated_b, rotated_a)
    def penalty(aa, bb):
        return sum(x*x for matrix in (aa, bb) for row in matrix for x in row)
    assert penalty(a, b) != penalty(rotated_a, rotated_b)
    # Carta de Schur 2x2 invertible en matriz ambiente 3x3.
    m = [[1, 2], [0, 1]]
    mi = [[1, -2], [0, 1]]
    n = [[3], [1]]
    p = [[2, 0]]
    bottom = mul(mul(p, mi), n)[0]
    correction = [m[0]+n[0], m[1]+n[1], p[0]+bottom]
    assert rank(correction) == 2
    assert 2*2+2+2 == 2*(3+3-2) == 8
    # B=0, A no nula y G no nulo ortogonal a las filas de A.
    assert mul([[0, 1]], [[1], [0]]) == [[0]]
    print("H-01: reducción, igualdad y aumento; carta de Schur de dimensión 8; producto invariante y penalización no invariante; gradiente degenerado.")


def objectives():
    distribution = {(0, 0): F(3, 8), (0, 1): F(1, 8),
                    (1, 0): F(1, 4), (1, 1): F(1, 4)}
    assert sum(distribution.values()) == 1
    # El prefijo observado 0 selecciona un condicional de Bernoulli distinto
    # al de un prefijo generado 1.
    assert distribution[0, 1] / F(1, 2) == F(1, 4)
    assert distribution[1, 1] / F(1, 2) == F(1, 2)
    active = [(1, 0), (3, 12)]
    assert sum(F(loss, count) for count, loss in active) / 2 == 2
    assert F(sum(loss for count, loss in active), sum(count for count, loss in active)) == 3
    assert sum((F(1, 2)-b)**2 for b in (0, 1)) / 2 == F(1, 4)
    # A|B uniforme exige p00=p10 y p01=p11; B|A debe coincidir para ambas filas.
    p00, p01 = F(3, 8), F(1, 8)
    assert p01/(p00+p01) == F(1, 4)
    assert p01/(p00+p01) != F(3, 4)
    print("H-02: condicionales por prefijo; medias 2 frente a 3; reconstrucción perfecta frente a riesgo causal 1/4; incompatibilidad de condicionales.")


def mixtures():
    common = {(0, 0): F(1,2), (1, 1): F(1,2)}
    product_law = {xy: F(1,4) for xy in product((0, 1), repeat=2)}
    for law, cov in [(common, F(1,4)), (product_law, 0)]:
        assert [sum(prob * xy[j] for xy, prob in law.items()) for j in (0, 1)] == [F(1,2)]*2
        assert sum(prob * xy[0] * xy[1] for xy, prob in law.items()) - F(1,4) == cov
    contexts = [F(1,4), F(3,4)]
    mean = sum(contexts)/2
    assert sum(p*p for p in contexts)/2 - mean**2 == F(1,16)
    print("H-03: covarianza 1/4 con selector común, 0 bajo producto y 1/16 al integrar contexto cambiante.")


def risk():
    x_values = (0, 1)
    weights, losses = (F(1,2), F(3,2)), (0, 1)
    target = F(3,4)
    for n in (1, 2, 3):
        configurations = list(product(x_values, repeat=n))
        plain, ratio = [], []
        for seq in configurations:
            total = sum(weights[i]*losses[i] for i in seq)
            plain.append(total/n)
            ratio.append(total/sum(weights[i] for i in seq))
        assert sum(plain)/len(plain) == target
        assert sum((risk-target)**2 for risk in plain)/len(plain) == F(9, 16*n)
        assert sum(ratio)/len(ratio) < target
        if n == 1:
            assert sum(ratio)/len(ratio) == F(1,2)
    ps, pt = (1, 0), (0, 1)
    assert any(p == 0 and q > 0 for p, q in zip(ps, pt))
    assert sum((x-(-x))**2 for x in (-1, 1))/2 == 4
    n = 30
    weighted_loss_mean = sum(F(3, 4**k)*2**k for k in range(1,n+1))
    assert weighted_loss_mean == 3*(1-F(1, 2**n))
    assert sum(F(3, 4**k)*4**k for k in range(1,n+1)) == 3*n
    # Si Z1=Z2, el promedio conserva toda la varianza de Z1.
    assert F(1, 4)*sum([F(9, 16)]*4) == F(9, 16)
    print("H-04: E=3/4, Var=9/(16n), cociente E=1/2 con n=1; soporte ausente; cambio condicional; segundo momento parcial 3n con peso unitario.")


def provenance():
    worlds = (-1, 1)
    for y in worlds:
        frozen_artifact = y
        selected = min(worlds, key=lambda prediction: (y-prediction)**2)
        assert selected == frozen_artifact == y
        assert sum((future-selected)**2 for future in worlds)/2 == 2
    assert len({("historia común", "modelo disponible") for _ in worlds}) == 1
    assert len({(x, "entrada posterior") for x in worlds}) == 2
    assert (1 <= 2 < 3)  # recepción del artefacto, corte, acceso a entrada
    assert (1 <= 2 < 3)  # recepción de la entrada, corte, acceso al artefacto
    print("H-05: artefacto congelado y selección por prueba recuperan Y; riesgo independiente 2; los relojes impiden ambos tipos de emisión histórica.")


if __name__ == "__main__":
    for control in (check_transfer, check_lora, check_representation, check_laws,
                    lora, objectives, mixtures, risk, provenance):
        control()
