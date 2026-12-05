#!/usr/bin/env python3
"""V6 (parte C). Comprobaciones complementarias: Bartlett, ergodicidad y multihorizonte.

Cubre los puntos que Antigravity dejó sin script propio:
  * C3-U1-06: promedio de pérdidas de una regla afín congelada bajo ergodicidad;
  * C3-U2-04: covarianza de errores óptimos multihorizonte de un AR(1) conocido;
  * C3-U2-05: suma bilateral, Bartlett, varianza de largo plazo y mezcla no gaussiana;
  * C3-U3-05: riesgos de persistencia, media y óptimo informado; umbral phi^h > 1/2.
"""
import numpy as np
from math import sqrt


def seccion_bartlett():
    print("== A. Suma bilateral y Bartlett (C3-U2-05) ==")
    rng = np.random.default_rng(11)
    N = 40
    a = rng.normal(size=N)
    a = a - a.mean()                      # centrado, divisor N
    # suma bilateral con autocovarianzas muestrales (divisor N)
    g = np.array([np.dot(a[:N - l], a[l:]) / N for l in range(N)])
    bilateral = g[0] + 2.0 * np.sum(g[1:])
    direct = (np.sum(a) ** 2) / N
    print(f"  N^{-1} sum_ell gammahat(ell) = {bilateral:.3e};  "
          f"N^{-1}(sum a)^2 = {direct:.3e}")
    assert abs(bilateral - direct) < 1e-12
    assert abs(bilateral) < 1e-12

    # Bartlett: (N m)^{-1} sum_j (sum_{k=0}^{m-1} a_{j-k})^2
    # con extension por cero, j = 1..N+m-1.
    for m in range(1, 11):
        bart = g[0] + 2.0 * sum((1.0 - l / m) * g[l] for l in range(1, m))
        # convolución completa: ventanas de m términos con extensión por cero,
        # terminando en j = 1..N+m-1 (indexación 1..N de la serie)
        S = np.convolve(a, np.ones(m), mode="full")
        alt = np.sum(S ** 2) / (N * m)
        assert abs(bart - alt) < 1e-10, (m, bart, alt)
        assert alt >= -1e-12
    print("  identidad de Bartlett verificada para m=1..10; suma no negativa.")
    print("  [OK] la suma bilateral centrada es 0 y Bartlett es una suma exacta "
          "de cuadrados con extensión por cero.")


def seccion_ergodica():
    print("\n== B. Convergencia ergódica de una regla afín congelada (C3-U1-06) ==")
    phi, Ntrain, M = 0.6, 200, 2_000_000
    sigma_eps = sqrt(1.0 - phi * phi)     # varianza marginal unitaria
    rng = np.random.default_rng(2026)
    T = Ntrain + M
    z = np.empty(T)
    z[0] = rng.normal()
    eps = rng.normal(0.0, sigma_eps, T)
    for t in range(1, T):
        z[t] = phi * z[t - 1] + eps[t]
    # regla afin congelada ajustada con los primeros Ntrain pares
    x, y = z[:Ntrain - 1], z[1:Ntrain]
    X = np.column_stack([np.ones_like(x), x])
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    a_hat, b_hat = coef
    # pérdidas futuras en la misma trayectoria
    xf, yf = z[Ntrain:T - 1], z[Ntrain + 1:T]
    losses = (yf - a_hat - b_hat * xf) ** 2
    avg = np.mean(losses)
    # riesgo poblacional congelado bajo la ley estacionaria
    R = a_hat ** 2 + (phi - b_hat) ** 2 * 1.0 + sigma_eps ** 2
    err = abs(avg - R)
    print(f"  regla congelada: a={a_hat:.6f}, b={b_hat:.6f}")
    print(f"  promedio de {M} pérdidas = {avg:.9f};  R_P(f_T) = {R:.9f}")
    print(f"  |diferencia| = {err:.3e}")
    assert err < 5e-4
    # dos mitades de la evaluación: ambas deben acercarse al mismo límite
    h1, h2 = losses[:M // 2], losses[M // 2:]
    print(f"  mitades: {h1.mean():.9f} y {h2.mean():.9f} "
          f"(|diff|={abs(h1.mean()-h2.mean()):.3e})")
    assert abs(h1.mean() - h2.mean()) < 2e-3

    # ajuste móvil de longitud fija: regla equivariante con el desplazamiento
    L = 50
    pred = np.convolve(z, np.ones(L) / L, mode="valid")[:-1]
    yv = z[L:]
    n = min(len(pred), len(yv))
    roll_loss = (yv[:n] - pred[:n]) ** 2
    r1 = roll_loss[:n // 2].mean()
    r2 = roll_loss[n // 2:].mean()
    print(f"  ajuste móvil L={L}: medias por mitades {r1:.6f} y {r2:.6f} "
          f"(|diff|={abs(r1-r2):.3e})")
    assert abs(r1 - r2) < 5e-3
    print("  [OK] regla congelada converge a R_P(f_T); el ajuste móvil fijo es "
          "un factor ergódico bajo equivariancia.")


def seccion_multihorizonte():
    print("\n== C. Errores multihorizonte de un AR(1) conocido (C3-U2-04) ==")
    phi, h = 0.7, 3
    sigma2 = 1.0
    # covarianza teórica gamma_e,h(ell) para 0 <= ell < h
    def gamma_theory(ell):
        if ell < 0 or ell >= h:
            return 0.0
        return sigma2 * phi ** ell * sum(phi ** (2 * i) for i in range(h - ell))
    # simulación: innovaciones iid y error de pronóstico óptimo
    T = 3_000_000
    rng = np.random.default_rng(31)
    eps = rng.normal(0.0, sqrt(sigma2), T + h)
    # e_t = sum_{i=1}^h phi^{h-i} eps_{t+i}
    e = np.zeros(T)
    for i in range(1, h + 1):
        e += phi ** (h - i) * eps[i:i + T]
    for ell in range(0, h + 2):
        if ell == 0:
            emp = np.var(e, ddof=0)
        else:
            emp = np.mean((e[:-ell] - e[:-ell].mean()) *
                          (e[ell:] - e[ell:].mean()))
        th = gamma_theory(ell)
        print(f"  ell={ell}: muestra={emp:.6f}; teoría={th:.6f}; "
              f"|diff|={abs(emp-th):.4e}")
        assert abs(emp - th) < 5e-3
    print("  [OK] la covarianza multihorizonte coincide; fuera de ell<h se anula.")

    print("\n== D. Riesgos de persistencia, media y óptimo; umbral (C3-U3-05) ==")
    sigma2 = 1.0
    z = np.empty(T + 1)
    z[0] = rng.normal(0.0, sqrt(sigma2))
    eps2 = rng.normal(0.0, sqrt(sigma2 * (1 - phi * phi)), T + 1)
    for t in range(1, T + 1):
        z[t] = phi * z[t - 1] + eps2[t]
    for hh in (1, 2, 3):
        persist = 2 * sigma2 * (1 - phi ** hh)
        media = sigma2
        optimo = sigma2 * (1 - phi ** (2 * hh))
        emp_p = np.mean((z[hh:] - z[:-hh]) ** 2)
        emp_m = np.mean(z[hh:] ** 2)
        emp_o = np.mean((z[hh:] - phi ** hh * z[:-hh]) ** 2)
        print(f"  h={hh}: persistencia {emp_p:.6f}/{persist:.6f}; "
              f"media {emp_m:.6f}/{media:.6f}; óptimo {emp_o:.6f}/{optimo:.6f}")
        assert abs(emp_p - persist) < 5e-3
        assert abs(emp_m - media) < 5e-3
        assert abs(emp_o - optimo) < 5e-3
        assert (persist < media) == (phi ** hh > 0.5)
    print("  [OK] el umbral phi^h > 1/2 decide entre persistencia y media.")


def seccion_largo_plazo():
    print("\n== E. Varianza de largo plazo y mezcla no gaussiana (C3-U2-05) ==")
    rng = np.random.default_rng(41)
    T = 2_000_000
    sigma2 = 1.0
    eps = rng.normal(0.0, sqrt(sigma2), T + 1)
    # Z_t = eps_t - eps_{t-1}: Omega = 0 y var(mean) = 2 sigma^2 / N^2
    Z = eps[1:] - eps[:-1]
    for N in (10, 100, 1000):
        m = np.mean(Z[:N])
        # media sobre muchos bloques para estimar Var(media)
        reps = T // N
        means = Z[:reps * N].reshape(reps, N).mean(axis=1)
        var_emp = np.var(means, ddof=1)
        var_th = 2 * sigma2 / N ** 2
        print(f"  N={N}: Var(media) muestra={var_emp:.3e}; teoría={var_th:.3e}")
        assert abs(var_emp / var_th - 1.0) < 0.05
    print("  [OK] Z_t=eps_t-eps_{t-1} tiene Omega=0; la media es O(1/N).")

    # amplitud aleatoria compartida por bloque: serie blanca en segundo orden,
    # límite no gaussiano. Cada bloque tiene un A_b comun; eps es iid normal.
    p = 0.625
    EA2 = p * 0.25 + (1 - p) * 2.25        # = 1
    EA4 = p * 0.0625 + (1 - p) * 5.0625
    kurt_th = 3 * EA4 / EA2 ** 2
    # blancura en segundo orden (una sola trayectoria con A compartida global)
    Aglob = 1.5 if rng.random() < (1 - p) else 0.5
    epsg = rng.normal(0.0, 1.0, T)
    Zg = Aglob * epsg
    c1 = np.mean((Zg[:-1] - Zg[:-1].mean()) * (Zg[1:] - Zg[1:].mean()))
    print(f"  amplitud compartida: Cov lag 1 = {c1:.3e} (blanca en 2.º orden)")
    assert abs(c1) < 0.02
    for N, reps in ((50, 40000), (200, 12000)):
        Ab = np.where(rng.random(reps) < p, 0.5, 1.5)[:, None]  # E[A^2]=1
        Eps = rng.normal(0.0, 1.0, (reps, N))
        Za = Ab * Eps
        means = Za.mean(axis=1)
        w = means / np.sqrt(1.0 / N)
        kurt = np.mean((w - w.mean()) ** 4) / np.var(w) ** 2
        print(f"  N={N}: curtosis muestra={kurt:.4f}; teoría={kurt_th:.4f}")
        assert abs(kurt - kurt_th) < 0.15
    print("  [OK] media consistente y varianza finita no implican TCL gaussiano.")


def main():
    seccion_bartlett()
    seccion_ergodica()
    seccion_multihorizonte()
    seccion_largo_plazo()
    print("\nTODAS LAS COMPROBACIONES DE V6-C PASARON.")


if __name__ == "__main__":
    main()
