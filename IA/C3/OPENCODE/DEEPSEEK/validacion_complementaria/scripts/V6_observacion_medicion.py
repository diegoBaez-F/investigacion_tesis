#!/usr/bin/env python3
"""V6 (parte B). Estado al cierre, promedio temporal, error de medición y atenuación.

Verificación independiente de C3-U4-03 / EQ-2.180 y C3-U4-04:
  * diferencia entre el estado al cierre y la observación promediada;
  * recuperación de los valores 45,284822 / 34,715178 y de la serie [0,3);
  * límite lambda -> 0 del promedio;
  * covarianza del residual con el regresor y pendiente atenuada por error de medición;
  * comprobación de la condición E[C_{k+1} nu_k]=0;
  * ampliación OPCIONAL (no exigida para C3): estructura ARMA(1,1) de promedios
    de bloque de un AR(1) estacionario, con sus condiciones explícitas.
"""
import numpy as np
from math import exp
from scipy.integrate import quad

RTOL = 1e-12


def closure_and_mean(Ck, b, lam, dt):
    """Estado al cierre y media uniforme del tramo para lambda, b constantes."""
    if lam == 0.0:
        return Ck + b * dt, Ck + b * dt / 2.0
    cstar = b / lam
    A = exp(-lam * dt)
    g = (1.0 - A) / (lam * dt)
    return cstar + (Ck - cstar) * A, cstar + (Ck - cstar) * g


def seccion_A_promedio_temporal():
    print("== A. Estado al cierre frente a observación promediada ==")
    C0, cstar, lam, dt = 60.0, 20.0, 1.0, 1.0
    b = cstar * lam
    # integración independiente de C(t) en el tramo
    C = lambda t: cstar + (C0 - cstar) * exp(-lam * t)
    mean_quad = quad(C, 0.0, dt, epsabs=1e-13, epsrel=1e-13)[0] / dt
    clos, mean = closure_and_mean(C0, b, lam, dt)
    print(f"  cierre = {clos:.12f}   media = {mean:.12f}")
    print(f"  media por cuadratura = {mean_quad:.12f}   |diff| = "
          f"{abs(mean-mean_quad):.3e}")
    assert abs(clos - 34.715177647) < 1e-8
    assert abs(mean - 45.284822353) < 1e-8
    assert abs(mean - mean_quad) < 1e-10
    assert mean > clos  # porque C0 > c*
    print(f"  media - cierre = {mean-clos:.9f} ug m-3")

    # serie de tres tramos: comprobar las cifras de Codex
    Ck = C0
    clos_list, mean_list = [], []
    for _ in range(3):
        c, m = closure_and_mean(Ck, b, lam, dt)
        clos_list.append(c)
        mean_list.append(m)
        Ck = c
    print("  cierres:", " ".join(f"{v:.9f}" for v in clos_list))
    print("  medias :", " ".join(f"{v:.9f}" for v in mean_list))
    ref_clos = [34.715177647, 25.413411329, 21.991482735]
    ref_mean = [45.284822353, 29.301766317, 23.421928595]
    for a, r in zip(clos_list, ref_clos):
        assert abs(a - r) < 1e-8
    for a, r in zip(mean_list, ref_mean):
        assert abs(a - r) < 1e-8

    # límite lambda = 0
    b0, Ck0, dt0 = 4.0, 10.0, 1.5
    clos0, mean0 = closure_and_mean(Ck0, b0, 0.0, dt0)
    print(f"  lambda=0: cierre = Ck+b*dt = {clos0:.9f}; media = "
          f"Ck+b*dt/2 = {mean0:.9f}")
    assert abs(clos0 - (Ck0 + b0 * dt0)) < 1e-12
    assert abs(mean0 - (Ck0 + b0 * dt0 / 2)) < 1e-12
    print("  [OK] estado al cierre y promedio coinciden con las fórmulas y "
          "con los valores registrados; difieren entre sí.")
    return {"cierre": clos_list, "media": mean_list}


def seccion_B_error_medicion():
    print("\n== B. Error de medición: residual, regresor y atenuación ==")
    a, sigma_C, sigma_nu = 0.9, 1.0, 0.5
    sigma_eta = np.sqrt((1.0 - a * a) * sigma_C * sigma_C)
    T = 4_000_000
    burn = 1000
    rng = np.random.default_rng(20261205)
    C = np.empty(T + burn)
    C[0] = rng.normal(0.0, sigma_C)
    eta = rng.normal(0.0, sigma_eta, T + burn)
    for t in range(1, T + burn):
        C[t] = a * C[t - 1] + eta[t]
    C = C[burn:]
    nu = rng.normal(0.0, sigma_nu, T)
    Y = C + nu

    Yk, Yk1 = Y[:-1], Y[1:]
    # residual estructural con el coeficiente verdadero a
    resid = Yk1 - a * Yk
    cov_res_Yk = np.mean((resid - resid.mean()) * (Yk - Yk.mean()))
    cov_theory = -a * sigma_nu ** 2
    print(f"  Cov(residual, Y_k): muestra = {cov_res_Yk:.6f}; "
          f"teoría = -a Var(nu) = {cov_theory:.6f}")
    assert abs(cov_res_Yk - cov_theory) < 0.01

    # pendiente OLS de Y_{k+1} sobre Y_k (con intercepto) = pendiente centrada
    slope = np.cov(Yk, Yk1, ddof=0)[0, 1] / np.var(Yk)
    slope_theory = a * sigma_C ** 2 / (sigma_C ** 2 + sigma_nu ** 2)
    print(f"  pendiente OLS: muestra = {slope:.6f}; teoría atenuada = "
          f"{slope_theory:.6f}; a = {a}")
    assert abs(slope - slope_theory) < 0.01
    assert slope < a

    # sin ruido de medición no hay atenuación
    Y0 = C
    slope0 = np.cov(Y0[:-1], Y0[1:], ddof=0)[0, 1] / np.var(Y0[:-1])
    print(f"  con sigma_nu=0: pendiente = {slope0:.6f} (teoría {a})")
    assert abs(slope0 - a) < 0.01

    # condición E[C_{k+1} nu_k] = 0: se rompe si nu_k realimenta el estado
    c_fb = -0.5
    C2 = np.empty(T + burn)
    C2[0] = rng.normal(0.0, np.sqrt(sigma_C ** 2 + c_fb ** 2 * sigma_nu ** 2))
    eta2 = rng.normal(0.0, sigma_eta, T + burn)
    nu2 = rng.normal(0.0, sigma_nu, T + burn)
    for t in range(1, T + burn):
        C2[t] = a * C2[t - 1] + eta2[t] + c_fb * nu2[t - 1]
    C2 = C2[burn:]
    nu2 = nu2[burn:]
    Y2 = C2 + nu2
    resid2 = Y2[1:] - a * Y2[:-1]
    cov2 = np.mean((resid2 - resid2.mean()) * (Y2[:-1] - Y2[:-1].mean()))
    cov2_theory = (c_fb - a) * sigma_nu ** 2
    print(f"  con realimentación c={c_fb}: Cov(residual,Y_k) = {cov2:.6f}; "
          f"teoría (c-a)Var(nu) = {cov2_theory:.6f}")
    assert abs(cov2 - cov2_theory) < 0.02
    assert abs(cov2 - cov_theory) > 0.1
    print("  [OK] la identidad -a Var(nu) y la atenuación requieren "
          "independencia/ortogonalidad; la realimentación las rompe.")
    return {"cov_res": cov_res_Yk, "slope": slope,
            "slope_theory": slope_theory}


def acvf_bloque(m, phi, L=5):
    """Autocovarianza exacta del promedio de bloques de un AR(1) unitario."""
    g = lambda k: phi ** abs(k)
    out = []
    for ell in range(L):
        s = sum(g(ell * m + a - b) for a in range(m) for b in range(m))
        out.append(s / m ** 2)
    return np.array(out)


def seccion_C_arma11_opcional():
    print("\n== C. OPCIONAL: promedios de bloque de un AR(1) y ARMA(1,1) ==")
    phi, m = 0.8, 12
    g = acvf_bloque(m, phi, 5)
    A = phi ** m
    print(f"  phi = {phi}, m = {m}, phi^m = {A:.12f}")
    print("  gamma_y(ell) =", " ".join(f"{v:.9f}" for v in g[:4]))
    # firma ARMA(1,1): gamma(ell) = A gamma(ell-1) para ell >= 2
    for ell in range(2, 5):
        ratio = g[ell] / g[ell - 1]
        assert abs(ratio - A) < 1e-12
        print(f"  gamma({ell})/gamma({ell-1}) = {ratio:.12f}")
    rho1 = g[1] / g[0]
    print(f"  gamma(1)/gamma(0) = {rho1:.12f} != A = {A:.12f} "
          f"=> no es AR(1) simple")
    assert abs(rho1 - A) > 0.1

    # simulación: el residual de un AR(1) ajustado es ortogonal a Y_{k-1}
    # por las ecuaciones normales, pero no es blanco; la innovación con
    # coeficiente A sí se correlaciona con Y_{k-1}.
    rng = np.random.default_rng(7)
    T = 6_000_000
    eps = rng.normal(0.0, np.sqrt(1 - phi ** 2), T)
    x = np.empty(T)
    x[0] = rng.normal()
    for t in range(1, T):
        x[t] = phi * x[t - 1] + eps[t]
    n = T // m
    y = x[:n * m].reshape(n, m).mean(axis=1)
    y = y - y.mean()
    b_ols = np.dot(y[:-1], y[1:]) / np.dot(y[:-1], y[:-1])
    r = y[1:] - b_ols * y[:-1]
    corr_r_y = np.corrcoef(r, y[:-1])[0, 1]
    acf1_r = np.corrcoef(r[:-1], r[1:])[0, 1]
    acf2_r = np.corrcoef(r[:-2], r[2:])[0, 1]
    rA = y[1:] - A * y[:-1]
    corr_rA_y = np.corrcoef(rA, y[:-1])[0, 1]
    print(f"  ajuste AR(1): b_OLS = {b_ols:.6f} (frente a A = {A:.6f})")
    print(f"  Corr(resid_OLS, Y_(k-1)) = {corr_r_y:.3e} (ortogonal por construcción)")
    print(f"  autocorrelación del residuo_OLS: lag1 = {acf1_r:.4f}, "
          f"lag2 = {acf2_r:.4f} (no es blanco)")
    print(f"  Corr((Y_k - A Y_(k-1)), Y_(k-1)) = {corr_rA_y:.4f} (no nula)")
    assert abs(corr_r_y) < 1e-6
    assert abs(acf2_r) > 0.01
    assert abs(corr_rA_y) > 0.05
    print("  [OK] bajo estas condiciones el promedio de bloque es ARMA(1,1).")
    print("  Precisión: el residual de la proyección AR(1) SÍ es ortogonal a "
          "Y_(k-1);")
    print("  lo que no es blanco es ese residual y lo que se correlaciona con "
          "Y_(k-1)")
    print("  es la innovación del AR(1) con coeficiente A. Ampliación opcional: "
          "no decide C3.")


def main():
    seccion_A_promedio_temporal()
    seccion_B_error_medicion()
    seccion_C_arma11_opcional()
    print("\nTODAS LAS COMPROBACIONES DE V6-B PASARON.")


if __name__ == "__main__":
    main()
