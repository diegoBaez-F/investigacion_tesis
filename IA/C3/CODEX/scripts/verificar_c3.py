#!/usr/bin/env python3
"""Controles C3. Fracciones exactas para signos, límites finitos y riesgos."""
from fractions import Fraction as F
from itertools import product
from math import exp, expm1, isclose, log

import numpy as np


def factor(n, phi):
    return 1 + 2 * sum((1 - F(k, n)) * phi**k for k in range(1, n))


def factor_closed(n, phi):
    return (1 + phi) / (1 - phi) - 2 * phi * (1 - phi**n) / (n * (1 - phi)**2)


def check_risks():
    print("U1 · Regla constante y dos leyes de evaluación")
    n, phi = 2, F(3, 4)
    var_mean = factor(n, phi) / n
    cov_next = sum(phi**k for k in range(1, n + 1)) / n
    risks = (1-var_mean, 1+var_mean, 1+var_mean-2*cov_next, 1-phi**2)
    assert risks == (F(1, 8), F(15, 8), F(9, 16), F(7, 16))
    assert risks[2] - risks[3] == F(1, 8)
    print("ajuste, copia independiente, continuación, óptimo histórico:", *risks)
    # Contraejemplo a trasladar literalmente (7.21) a entropía en escala de probabilidades.
    fitted = {0: F(1, 4), 1: F(3, 4)}
    fit_loss = -log(.75)
    fresh_loss = sum(-log(float(fitted[y] if yp else 1-fitted[y]))
                     for y, yp in product(range(2), repeat=2)) / 4
    twice_cov_prob = 2 * (fitted[1]/2 - F(1, 2)*F(1, 2))
    assert isclose(fresh_loss-fit_loss, log(3)/2)
    assert not isclose(fresh_loss-fit_loss, float(twice_cov_prob))
    print("optimismo log-score:", fresh_loss-fit_loss, "2 Cov(probabilidad,Y):", twice_cov_prob)
    # En diseño aleatorio mal especificado, el mejor coeficiente y la media del ajuste difieren.
    coefficient = F(1, 4) / F(1, 3)
    sample_expectation = F(1, 2)
    assert coefficient - sample_expectation == F(1, 4)
    print("OLS no especificado, coeficiente óptimo y esperanza del ajuste:", coefficient, sample_expectation)
    # Ridge y covarianza general: no hay orden semidefinido respecto de OLS.
    x = np.diag([2., 1.])
    sigma = np.ones((2, 2))
    a = np.linalg.solve(x.T@x + np.eye(2), x.T)
    ols = np.linalg.inv(x)
    diff = ols@sigma@ols.T - a@sigma@a.T
    eigenvalues = np.linalg.eigvalsh(diff)
    assert eigenvalues[0] < 0 < eigenvalues[1]
    print("autovalores de Cov(OLS) − Cov(ridge):", eigenvalues)


def check_dependence():
    print("\nU2 · Factores exactos de varianza")
    for n, phi in [(24,F(99,100)), (100,F(-9,10)), (100,F(-1,2)),
                   (100,F(0)), (100,F(1,2)), (100,F(9,10)),
                   (144,F(9,10)), (720,F(19,20))]:
        kappa = factor(n, phi)
        assert kappa == factor_closed(n, phi)
        print(f"N={n:3}, φ={float(phi):5.2f}, κ={float(kappa):.12f}, N_ef={float(n/kappa):.8f}")
    phi = F(-4,5)
    n = 720
    print("N_ef del error y de su cuadrado (ejemplo gaussiano):",
          f"{float(n/factor(n,phi)):.8f}", f"{float(n/factor(n,phi**2)):.8f}")
    for n in range(2,9):
        assert factor(n,F(-1)) == (0 if n%2==0 else F(1,n))
    # Innovaciones compartidas por dos errores de horizonte h.
    h, phi = 4, F(-2, 3)
    weights = [phi**(h-1-k) for k in range(h)]
    for ell in range(h+2):
        direct = sum(weights[i]*weights[i-ell] for i in range(ell,h))
        form = phi**ell * sum(phi**(2*k) for k in range(h-ell)) if ell<h else 0
        assert direct == form
    # Bartlett por ponderación y por ventanas completas/parciales.
    a = [-3, 0, 2, 1]
    n = len(a)
    gamma = [F(sum(a[t]*a[t+k] for t in range(n-k)), n) for k in range(n)]
    assert gamma[0] + 2*sum(gamma[1:]) == 0
    for m in range(1,n+1):
        bartlett = gamma[0]+2*sum((1-F(k,m))*gamma[k] for k in range(1,m))
        squares = sum(sum(a[k] for k in range(max(0,j-m+1),min(j+1,n)))**2 for j in range(n+m-1))
        assert bartlett == F(squares,n*m) >=0
    print("Solapamiento, cancelación alternante y ventanas de Bartlett comprobados.")


def check_references():
    print("\nU3 · Catálogo de versiones y estacionalidad")
    # (índice, versión, acceso, concentración). Homólogos del blanco 26 módulo 4.
    catalogue = [(18,1,18,25), (22,1,25,42), (22,2,28,99), (23,1,23,63)]
    def eligible(cut):
        return [row for row in catalogue if row[0] <= cut and row[2] <= cut]
    def last(rows):
        return max(rows, key=lambda row: (row[0],row[2],row[1]))
    cut, target, period = 24, 26, 4
    assert last(eligible(cut)) == (23,1,23,63)
    assert last([r for r in eligible(cut) if (r[0]-target)%period==0]) == (18,1,18,25)
    assert last([r for r in eligible(25) if (r[0]-target)%period==0]) == (22,1,25,42)
    print("Persistencia al corte 24: 63. Homólogo válido al corte 24: 25. Al corte 25: 42.")
    for step in [1, 2, 4, 5, 8, 10]:
        upper_available = 24
        k = upper_available+step
        jump = -(-step//period)
        source = k-period*jump
        assert source <= upper_available < source+period


def check_box():
    print("\nU4 · Caja constante y registro integrado")
    step, rate, initial, equilibrium = 1., 1., 60., 20.
    for k in range(3):
        c = equilibrium+(initial-equilibrium)*exp(-rate*k)
        right = equilibrium+(initial-equilibrium)*exp(-rate*(k+step))
        integral = equilibrium + (c-equilibrium)*(-expm1(-rate*step))/(rate*step)
        vals = equilibrium+(initial-equilibrium)*np.exp(-rate*np.linspace(k,k+step,10001))
        assert isclose(right, exp(-rate*step)*c+(1-exp(-rate*step))*equilibrium)
        assert isclose(integral, np.trapz(vals,dx=step/10000)/step, rel_tol=1e-9)
        assert right < integral < c
        print(f"[{k},{k+1}): C_fin={right:.9f}, media={integral:.9f}")
    # Caso (2.96) y el límite de coeficiente nulo.
    a = exp(-log(800/200))
    assert isclose(a, .25)
    assert isclose(a*30+(1-a)*10, 15.)
    assert isclose(-expm1(-1e-12)/1e-12, 1., rel_tol=1e-12)
    print("Recuperación de (2.96) y continuidad en λ=0 comprobadas.")


if __name__ == "__main__":
    check_risks()
    check_dependence()
    check_references()
    check_box()
