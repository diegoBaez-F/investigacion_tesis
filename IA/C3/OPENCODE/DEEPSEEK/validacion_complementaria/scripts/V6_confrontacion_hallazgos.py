#!/usr/bin/env python3
"""V6 (parte D). Confrontación independiente de F-01, F-03, F-05, F-06, F-07 y F-09.

No repite las comprobaciones ya cerradas de Antigravity; examina las precisiones
propuestas por ChatGPT y busca errores materiales en las observaciones.
"""
import numpy as np
from fractions import Fraction as F
from math import exp, log, sqrt


def seccion_F01_origenes_comunes():
    print("== F-01. Orígenes comunes, disponibilidad del blanco y estimando ==")
    # Reproducción exacta del ejemplo V5c de Antigravity
    pQ, pE = F(4, 5), F(1, 5)
    availQ, availE = F(1), F(1, 4)
    mseP = {"Q": F(1, 2), "E": F(3)}
    mseM = {"Q": F(3, 5), "E": F(2)}
    mseC = {"Q": F(1), "E": F(3)}
    pA = pQ * availQ + pE * availE
    com_P = (pQ * availQ * mseP["Q"] + pE * availE * mseP["E"]) / pA
    com_M = (pQ * availQ * mseM["Q"] + pE * availE * mseM["E"]) / pA
    all_M = pQ * mseM["Q"] + pE * mseM["E"]
    all_P = pQ * availQ * mseP["Q"] + pE * availE * mseP["E"] + \
        pE * (1 - availE) * mseC["E"]
    print(f"  P(emite) = {pA} = {float(pA):.4f}")
    print(f"  comunes: MSE_P = {com_P} = {float(com_P):.6f}, "
          f"MSE_M = {com_M} = {float(com_M):.6f} -> gana P")
    print(f"  todos:   MSE_M = {all_M} = {float(all_M):.4f}, "
          f"MSE_P (respaldo) = {all_P} = {float(all_P):.4f} -> gana M")
    assert com_P < com_M and all_P > all_M
    # descomposición del riesgo sobre todos los orígenes
    R_all_P = com_P * pA + mseC["E"] * pE * (1 - availE)
    print(f"  R = R_comun P(A=1) + R_ausente P(A=0) = {R_all_P} = "
          f"{float(R_all_P):.4f} (no contradice el orden condicionado)")
    assert R_all_P == all_P

    # La selección por disponibilidad del BLANCO puede sesgar en ambos sentidos.
    print("  Dos ejemplos de selección por blancos verificados:")
    # (i) los episodios de mayor pérdida se verifican menos -> sesgo descendente
    qQ, qE, lossQ, lossE = 0.8, 0.2, 0.5, 3.0
    full = qQ * lossQ + qE * lossE
    verE = 0.25
    cond = (qQ * lossQ + qE * verE * lossE) / (qQ + qE * verE)
    print(f"    (i) pérdida plena = {full:.4f}; sólo verificados = {cond:.4f} "
          f"(descendente)")
    assert cond < full
    # (ii) los episodios de mayor pérdida se verifican más -> sesgo ascendente
    verQ, verE2 = 0.25, 1.0
    cond2 = (qQ * verQ * lossQ + qE * verE2 * lossE) / (qQ * verQ + qE * verE2)
    print(f"    (ii) pérdida plena = {full:.4f}; sólo verificados = {cond2:.4f} "
          f"(ascendente)")
    assert cond2 > full
    print("  [OK] el orden puede invertirse; el sesgo por disponibilidad del "
          "blanco no tiene signo universal.")
    print("  F-01 es una omisión de alcance/interpretación, no un error de "
          "fórmula. La precisión de ChatGPT es correcta.")


def seccion_F03_subespacio_afin():
    print("\n== F-03. f̄ en el subespacio afín sin exigir Sigma_X > 0 ==")
    rng = np.random.default_rng(5)
    n = 200000
    z = rng.normal(size=n)
    # diseño singular: columnas (1, z, 2z); el espacio de funciones es 2-dimensional
    X = np.column_stack([np.ones(n), z, 2.0 * z])
    Sigma = X.T @ X / n
    print(f"  autovalores de Sigma_X = {np.linalg.eigvalsh(Sigma)}")
    assert np.linalg.matrix_rank(Sigma) == 2  # singular
    # coeficientes aleatorios con esperanza finita
    b = np.column_stack([rng.normal(1.0, 0.1, n),
                         rng.normal(2.0, 0.2, n),
                         rng.normal(-0.5, 0.1, n)])
    bbar = b.mean(axis=0)
    # función promedio evaluada en una rejilla
    grid = np.linspace(-3, 3, 101)
    fbar = bbar[0] + bbar[1] * grid + bbar[2] * (2.0 * grid)
    # pertenece al espacio {a0 + a1 x}: residuo de la proyección nulo
    A = np.column_stack([np.ones_like(grid), grid])
    coef, *_ = np.linalg.lstsq(A, fbar, rcond=None)
    resid = np.max(np.abs(A @ coef - fbar))
    print(f"  b̄ = {bbar}; residuo máximo en el subespacio = {resid:.3e}")
    assert resid < 1e-10
    # la dirección no identificable no afecta a la función promedio
    b2 = b.copy()
    delta = rng.normal(size=n)
    b2[:, 1] += 2.0 * delta   # altera la dirección del núcleo sin cambiar la función
    b2[:, 2] -= delta
    fbar2 = b2.mean(axis=0)[0] + b2.mean(axis=0)[1] * grid + \
        b2.mean(axis=0)[2] * 2.0 * grid
    print(f"  cambio de representación: max|f̄-f̄'| = {np.max(np.abs(fbar-fbar2)):.3e}")
    assert np.max(np.abs(fbar - fbar2)) < 1e-10
    print("  [OK] la pertenencia es funcional; no requiere Sigma_X definida "
          "positiva. La precisión de ChatGPT es correcta.")


def entropy_loss(p, y):
    return -y * log(p) - (1 - y) * log(1 - p)


def seccion_F05_escalas_entropia():
    print("\n== F-05. Optimismo, log-score y devianza: escalas ==")
    # Ejemplo binario N=1 de la auditoría
    p = {0: 0.25, 1: 0.75}
    omega_log = 0.5 * log(3.0)
    omega_dev = log(3.0)
    twice_cov_p = 0.25
    cov_logit = 0.5 * log(3.0)
    print(f"  omega(-log) = 0.5 log 3 = {omega_log:.6f}")
    print(f"  omega(devianza) = log 3 = {omega_dev:.6f}")
    print(f"  2 Cov(Y,p) = {twice_cov_p:.6f};  Cov(Y,logit p) = {cov_logit:.6f}")
    print(f"  a igual escala: -log {omega_log:.6f} vs Cov(Y,p) "
          f"{twice_cov_p/2:.6f}; devianza {omega_dev:.6f} vs 2Cov {twice_cov_p:.6f}")
    assert abs(omega_log - cov_logit) < 1e-12
    assert abs(omega_log - twice_cov_p / 2) > 0.4
    assert abs(omega_dev - twice_cov_p) > 0.8

    # enumeración exacta con N=3 y ley conjunta no producto
    N = 3
    ys = np.array([[int(b) for b in format(k, "03b")] for k in range(2 ** N)])
    theta, gamma = 0.7, 0.5
    logq = theta * ys.sum(axis=1) + gamma * ys[:, 0] * ys[:, 1]
    q = np.exp(logq - logq.max())
    q /= q.sum()
    # predictor ajustado dependiente de toda la muestra (Laplace)
    fitted = (ys + ys.sum(axis=1, keepdims=True) / N + 0.5) / (N + 1.0)
    fitted = np.clip(fitted, 1e-6, 1 - 1e-6)
    Ey = q @ ys
    M = len(ys)
    # pérdida de ajuste para cada muestra
    def train_loss(kind):
        L = np.zeros(M)
        for j in range(M):
            if kind == "quad":
                L[j] = np.mean((ys[j] - fitted[j]) ** 2)
            elif kind == "entropy":
                L[j] = np.mean([entropy_loss(fitted[j, i], ys[j, i])
                                for i in range(N)])
            else:
                raise ValueError(kind)
        return L
    # nueva copia independiente de la muestra (misma ley conjunta)
    def new_loss(kind):
        L = np.zeros(M)
        for j in range(M):
            if kind == "quad":
                L[j] = sum(q[k] * np.mean((ys[k] - fitted[j]) ** 2)
                           for k in range(M))
            elif kind == "entropy":
                L[j] = sum(q[k] * np.mean([entropy_loss(fitted[j, i], ys[k, i])
                                           for i in range(N)])
                           for k in range(M))
            else:
                raise ValueError(kind)
        return L

    for kind, ufun in (("quad", lambda a: 1 - 2 * a),):
        w = q @ (new_loss(kind) - train_loss(kind))
        cov = np.sum(q[:, None] * (ys - Ey) * ufun(fitted), axis=0) / N
        rhs = -np.sum(cov)
        print(f"  {kind}: omega enumerado = {w:.10f}; -1/N sum Cov(y,u) = {rhs:.10f}")
        assert abs(w - rhs) < 1e-10
    # entropía: u(a) = -logit(a)
    w = q @ (new_loss("entropy") - train_loss("entropy"))
    logit = np.log(fitted / (1 - fitted))
    cov = np.sum(q[:, None] * (ys - Ey) * (-logit), axis=0) / N
    rhs = -np.sum(cov)
    print(f"  entropy: omega enumerado = {w:.10f}; -1/N sum Cov(y,u) = {rhs:.10f}")
    assert abs(w - rhs) < 1e-10
    print("  [OK] (7.21) vale para cuadrática/0-1; en entropía la covarianza es "
          "con logit p. La diferencia de escalas de Codex es menor, no material.")


def seccion_F06_semilla_artefacto():
    print("\n== F-06. Riesgo del procedimiento frente al artefacto con semilla fija ==")
    mu, sigma, N, tau, u0 = 0.0, 1.0, 2, 0.5, 0.5
    m = 1.0  # media de una muestra concreta, para el contraste condicionado
    proc = sigma ** 2 + m ** 2 + tau ** 2
    arte = sigma ** 2 + (m + u0) ** 2
    print(f"  con media muestral m={m}: riesgo del procedimiento = {proc:.4f}; "
          f"artefacto con semilla u0={u0} = {arte:.4f}")
    assert abs(proc - arte) > 0.5
    # Monte Carlo: media fija m, muchas semillas
    rng = np.random.default_rng(9)
    U = rng.normal(0.0, tau, 2_000_000)
    risks = sigma ** 2 + (m + U) ** 2
    print(f"  Monte Carlo: media sobre semillas = {risks.mean():.6f} "
          f"(teoría {proc:.6f}); semilla 0 = {sigma**2+(m+U[0])**2:.6f}")
    assert abs(risks.mean() - proc) < 0.01
    print("  [OK] si la aleatoriedad no se integra en T, E[.|T] promedia las "
          "semillas; con semilla fija se evalúa el artefacto.")


def seccion_F07_cruce_curva():
    print("\n== F-07. Cruce de la curva 'siguiente origen' con el óptimo constante ==")
    # N=2, j=1, varianza unitaria: R(phi)=1+(1+phi)/2-phi-phi^2
    R = lambda phi: 1.5 - 0.5 * phi - phi ** 2
    roots = np.roots([-1.0, -0.5, 0.5])  # -phi^2-0.5phi+0.5=0
    print(f"  R(phi)=3/2-phi/2-phi^2; raíces = {roots}")
    assert any(abs(r - 0.5) < 1e-12 for r in roots)
    for phi in (0.0, 0.5, 0.75, 0.9):
        print(f"  phi={phi}: R={R(phi):.6f} (óptimo constante marginal = 1)")
    assert R(0.5) == 1.0 and R(0.75) < 1.0
    print("  [OK] el cruce es exactamente phi=0.5; no hay paradoja: la curva usa "
          "historia y el óptimo constante es de otra clase.")


def seccion_F09_ols():
    print("\n== F-09. Contraejemplo OLS bajo mala especificación ==")
    # X~U(0,1), Y=X^2, clase sin intercepto, N=1
    beta_star = F(1, 4) / F(1, 3)
    Ebhat = F(1, 2)
    print(f"  beta* = E[X^3]/E[X^2] = {beta_star} = {float(beta_star):.4f}")
    print(f"  E[beta_hat] = E[Y/X] = E[X] = {Ebhat} = {float(Ebhat):.4f}")
    assert beta_star == F(3, 4) and Ebhat == F(1, 2)
    # Monte Carlo
    rng = np.random.default_rng(3)
    x = rng.random(2_000_000)
    y = x ** 2
    bhat = y / x
    print(f"  Monte Carlo N=1: media = {bhat.mean():.6f}")
    assert abs(bhat.mean() - 0.5) < 0.002
    # ridge con beta=0: el sesgo no tiene magnitud positiva necesariamente
    beta = 0.0
    print(f"  ridge con beta={beta}: sesgo -lambda A^-1 beta = 0")
    print("  [OK] la retirada de la tasa O(1/N) y la corrección del lapsus de "
          "Antigravity son correctas; Codex tiene razón.")


def main():
    seccion_F01_origenes_comunes()
    seccion_F03_subespacio_afin()
    seccion_F05_escalas_entropia()
    seccion_F06_semilla_artefacto()
    seccion_F07_cruce_curva()
    seccion_F09_ols()
    print("\nTODAS LAS COMPROBACIONES DE V6-D PASARON.")


if __name__ == "__main__":
    main()
