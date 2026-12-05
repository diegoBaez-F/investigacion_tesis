#!/usr/bin/env python3
"""V6 (parte A). Transición exacta de la caja atmosférica con coeficientes variables.

Verificación independiente de C3-U4-01 / EQ-2.179:
  * solución por factor integrante (cuadratura) frente a integración numérica de la EDO;
  * coeficientes lambda(t), b(t) variables e integrables;
  * espesor h(t) variable, e_h = dh/dt - w_i con cambios de signo;
  * subsidencia con e_h > 0 aunque h disminuya;
  * pérdida lineal D_f = v_d C_m sin doble contabilización;
  * recuperación de (2.95) y (2.96) del manuscrito;
  * límite lambda -> 0 y semigrupo de la transición.

Sólo usa numpy y scipy. Semillas fijas cuando hay aleatoriedad (aquí no la hay).
Los errores se comparan con tolerancias explícitas.
"""
import numpy as np
from math import exp, sin, cos, pi, log
from scipy.integrate import solve_ivp, quad

RTOL = 1e-12
ATOL = 1e-12


def ode_endpoint(fun, t0, t1, y0, rtol=RTOL, atol=ATOL):
    sol = solve_ivp(fun, (t0, t1), [y0], method="DOP853", rtol=rtol, atol=atol,
                    dense_output=False)
    assert sol.success, sol.message
    return float(sol.y[0, -1]), sol


def quad1(fun, a, b):
    val, err = quad(fun, a, b, epsabs=1e-13, epsrel=1e-13, limit=400)
    assert err < 1e-9, (val, err)
    return val


def seccion_A_coeficientes_variables():
    print("== A. lambda(t), b(t) variables: factor integrante vs EDO ==")
    lam = lambda t: 0.7 + 0.3 * sin(2 * pi * t)
    # primitiva exacta de lambda
    Lam = lambda t: 0.7 * t + 0.3 * (1.0 - cos(2 * pi * t)) / (2 * pi)
    b = lambda t: 10.0 + 4.0 * cos(3.0 * t)
    t0, t1, C0 = 0.0, 1.3, 5.0

    C_ode, _ = ode_endpoint(lambda t, C: -lam(t) * C[0] + b(t), t0, t1, C0)
    A = exp(-(Lam(t1) - Lam(t0)))
    B = quad1(lambda s: exp(-(Lam(t1) - Lam(s))) * b(s), t0, t1)
    C_if = A * C0 + B
    err = abs(C_ode - C_if)
    print(f"  C_EDO = {C_ode:.15f}")
    print(f"  C_factor_integrante = {C_if:.15f}")
    print(f"  |diferencia| = {err:.3e}  (tolerancia 1e-9)")
    assert err < 1e-9
    assert 0.0 < A < 1.0, A

    # composición de dos tramos: semigrupo A = A2 A1, B = A2 B1 + B2
    tmid = 0.55
    A1 = exp(-(Lam(tmid) - Lam(t0)))
    B1 = quad1(lambda s: exp(-(Lam(tmid) - Lam(s))) * b(s), t0, tmid)
    A2 = exp(-(Lam(t1) - Lam(tmid)))
    B2 = quad1(lambda s: exp(-(Lam(t1) - Lam(s))) * b(s), tmid, t1)
    C_ode2, _ = ode_endpoint(lambda t, C: -lam(t) * C[0] + b(t), t0, t1, C0)
    C_comp = A2 * (A1 * C0 + B1) + B2
    err2 = abs(C_ode2 - C_comp)
    print(f"  semigrupo en dos tramos: |diferencia| = {err2:.3e}")
    assert err2 < 1e-9
    assert abs(A2 * A1 - A) < 1e-12
    assert abs((A2 * B1 + B2) - B) < 1e-9
    print("  [OK] factor integrante, cuadratura y composición coinciden.")
    return {"C_ode": C_ode, "C_if": C_if, "error": err, "A": A, "B": B}


def seccion_B_crecimiento_h_variable():
    print("\n== B. Crecimiento puro con h(t) variable: recuperación de (2.96) ==")
    h0 = 200.0
    h = lambda t: h0 * (1.0 + 0.8 * t + 0.2 * t * t)
    hp = lambda t: h0 * (0.8 + 0.4 * t)
    Ce = 30.0
    C0 = 30.0
    t0, t1 = 0.0, 1.5
    # w_i = 0 => e_h = dh/dt > 0; lambda = hp/h, b = hp*Ce/h
    lam = lambda t: hp(t) / h(t)
    b = lambda t: hp(t) * Ce / h(t)
    C_ode, _ = ode_endpoint(lambda t, C: -lam(t) * C[0] + b(t), t0, t1, C0)
    A = h(t0) / h(t1)
    B = (1.0 - A) * Ce
    C_trans = A * C0 + B
    C_296 = Ce + (C0 - Ce) * h(t0) / h(t1)
    err = abs(C_ode - C_trans)
    err296 = abs(C_trans - C_296)
    print(f"  A = h0/h1 = {A:.15f}   B = (1-A)Ce = {B:.15f}")
    print(f"  C_EDO = {C_ode:.15f}   A*C0+B = {C_trans:.15f}   (2.96) = {C_296:.15f}")
    print(f"  |diferencia| = {err:.3e};  |transición-(2.96)| = {err296:.3e}")
    assert err < 1e-9 and err296 < 1e-9
    # con C0 != Ce la fórmula también debe valer
    C0b = 80.0
    C_ode_b, _ = ode_endpoint(lambda t, C: -lam(t) * C[0] + b(t), t0, t1, C0b)
    C_296b = Ce + (C0b - Ce) * h(t0) / h(t1)
    print(f"  con C0=80: C_EDO={C_ode_b:.12f}  (2.96)={C_296b:.12f}  "
          f"|diff|={abs(C_ode_b-C_296b):.3e}")
    assert abs(C_ode_b - C_296b) < 1e-9
    print("  [OK] (2.96) se recupera con h(t) no lineal y w_i=0.")
    return {"A": A, "B": B, "C_ode": C_ode, "C_296": C_296}


def seccion_C_subsidencia_y_signos():
    print("\n== C. Subsidencia y cambios de signo de e_h = dh/dt - w_i ==")
    # C.1: h disminuye (dh/dt=-50) pero e_h=+100 por subsidencia w_i=-150
    h = lambda t: 500.0 - 50.0 * t
    wi = lambda t: -150.0
    Ce, C0 = 30.0, 80.0
    t0, t1 = 0.0, 2.0
    hd = lambda t: -50.0
    eh = lambda t: hd(t) - wi(t)
    assert eh(0.0) == 100.0
    lam = lambda t: max(eh(t), 0.0) / h(t)
    # E=D=S=0 => b = e^+ Ce/h
    b = lambda t: max(eh(t), 0.0) * Ce / h(t)
    C_ode, _ = ode_endpoint(lambda t, C: -lam(t) * C[0] + b(t), t0, t1, C0)
    A_num = exp(-quad1(lam, t0, t1))
    B_num = quad1(lambda s: exp(-quad1(lam, s, t1)) * b(s), t0, t1)
    A_geo = h(t0) / h(t1)
    C_first = A_num * C0 + B_num
    print(f"  e_h = {eh(0):.1f} > 0 con dh/dt = {hd(0):.1f} < 0; h: {h(0):.0f} -> {h(t1):.0f} m")
    print(f"  A_num = {A_num:.12f};  A_geo = h0/h1 = {A_geo:.12f};  "
          f"|A_num-A_geo| = {abs(A_num-A_geo):.6f}")
    print(f"  C_EDO = {C_ode:.12f};  A*C0+B = {C_first:.12f};  "
          f"|diff| = {abs(C_ode-C_first):.3e}")
    assert abs(C_ode - C_first) < 1e-9
    assert abs(A_num - A_geo) > 0.1  # el cociente geométrico NO describe este caso
    # dC/dt en el instante inicial del ejemplo del manuscrito
    dC0 = lam(0.0) * (Ce - C0)
    print(f"  dC/dt(0) = {dC0:.6f} ug m-3 h-1 (manuscrito: -10)")
    assert abs(dC0 - (-10.0)) < 1e-12
    print("  [OK] subsidencia: e_h>0 aunque h disminuya; A != h0/h1.")

    # C.2: e_h cambia de signo; reducción de (2.95) frente a la EDO de contenido I=hC
    h2 = lambda t: 600.0 + 40.0 * t - 10.0 * t * t
    hd2 = lambda t: 40.0 - 20.0 * t
    wi2 = lambda t: -150.0 + 60.0 * t
    eh2 = lambda t: hd2(t) - wi2(t)
    E, S, D0, Ce2, C02 = 5.0, 0.0, 0.0, 25.0, 40.0
    t0, t1 = 0.0, 4.0
    # e_h = 190 - 80 t: positiva antes de 2.375, negativa después
    tc = 190.0 / 80.0
    assert eh2(0.0) > 0 > eh2(4.0)
    # EDO de contenido: dI/dt = E - D + S + w_i C + max(e_h,0)Ce + min(e_h,0) C
    def content(t, I):
        c = I[0] / h2(t)
        return [E - D0 + S + wi2(t) * c
                + max(eh2(t), 0.0) * Ce2 + min(eh2(t), 0.0) * c]
    I0 = C02 * h2(t0)
    I_end, solI = ode_endpoint(content, t0, t1, I0)
    # forma reducida: C' + lambda C = b, lambda = e^+/h, b = (E-D+S+e^+ Ce)/h
    lam2 = lambda t: max(eh2(t), 0.0) / h2(t)
    b2 = lambda t: (E - D0 + S + max(eh2(t), 0.0) * Ce2) / h2(t)
    C_red, _ = ode_endpoint(lambda t, C: -lam2(t) * C[0] + b2(t), t0, t1, C02)
    C_full = I_end / h2(t1)
    err = abs(C_full - C_red)
    print(f"  cambio de signo de e_h en t = {tc:.3f}: e_h(0)={eh2(0):.1f}, "
          f"e_h(4)={eh2(4):.1f}")
    print(f"  C_desde_contenido = {C_full:.12f};  C_forma_reducida = {C_red:.12f}")
    print(f"  |diferencia| = {err:.3e}  (tolerancia 1e-8)")
    assert err < 1e-8
    print("  [OK] (2.95) se reduce a C'+lambda C=b aun con e_h de signo variable.")
    return {"A_subsidencia": A_num, "A_geo": A_geo, "dCdt0": dC0,
            "error_signos": err}


def seccion_D_deposicion_lineal():
    print("\n== D. Deposición lineal D_f = v_d C_m sin doble contabilización ==")
    h = lambda t: 400.0 + 50.0 * t          # crece; e_h = dh/dt = 50 > 0
    hp = lambda t: 50.0
    wi = lambda t: 0.0
    eh = lambda t: hp(t) - wi(t)
    vd, E, S, Ce, C0 = 0.2, 8.0, 1.0, 30.0, 50.0
    t0, t1 = 0.0, 2.0
    # correcto: lambda = (e^+ + v_d)/h, b = (E + S + e^+ Ce)/h  (D_f retirado de b)
    lam_ok = lambda t: (max(eh(t), 0.0) + vd) / h(t)
    b_ok = lambda t: (E + S + max(eh(t), 0.0) * Ce) / h(t)
    C_ok, _ = ode_endpoint(lambda t, C: -lam_ok(t) * C[0] + b_ok(t), t0, t1, C0)
    # EDO de contenido con D_f = v_d C: dI/dt = E - v_d C + S + w_i C + e^+ Ce
    def content(t, I):
        c = I[0] / h(t)
        return [E - vd * c + S + wi(t) * c + max(eh(t), 0.0) * Ce
                + min(eh(t), 0.0) * c]
    I_end, _ = ode_endpoint(content, t0, t1, C0 * h(t0))
    C_full = I_end / h(t1)
    err = abs(C_ok - C_full)
    print(f"  correcto: C_red = {C_ok:.12f};  C_contenido = {C_full:.12f}; "
          f"|diff| = {err:.3e}")
    assert err < 1e-9
    # doble contabilización: se suma v_d/h a lambda y se deja -D_f en b
    # => C' + (e^+ + 2 v_d)/h C = (E+S+e^+ Ce)/h
    lam_dc = lambda t: (max(eh(t), 0.0) + 2.0 * vd) / h(t)
    b_dc = lambda t: (E + S + max(eh(t), 0.0) * Ce) / h(t)
    C_dc, _ = ode_endpoint(lambda t, C: -lam_dc(t) * C[0] + b_dc(t), t0, t1, C0)
    print(f"  doble conteo: C = {C_dc:.12f};  |C_ok-C_dc| = {abs(C_ok-C_dc):.3e}")
    assert abs(C_ok - C_dc) > 1e-3
    # equilibrio estacionario con h y e^+ fijos (comprobación analítica)
    Cstar_ok = (E + S + eh(0) * Ce) / (eh(0) + vd)
    Cstar_dc = (E + S + eh(0) * Ce) / (eh(0) + 2.0 * vd)
    print(f"  C* correcto = {Cstar_ok:.9f};  C* doble conteo = {Cstar_dc:.9f}")
    print("  [OK] la pérdida lineal entra en lambda y se retira de b; "
          "contarla dos veces altera la solución.")
    return {"C_ok": C_ok, "C_dc": C_dc, "Cstar_ok": Cstar_ok}


def seccion_E_limite_lambda_cero():
    print("\n== E. Límite lambda -> 0 ==")
    Ck, b, dt = 12.0, 7.0, 1.5
    for lam0 in (1e-3, 1e-6, 1e-9):
        A = exp(-lam0 * dt)
        B = b * dt * (-np.expm1(-lam0 * dt)) / (lam0 * dt)
        errA = abs(A - 1.0)
        errB = abs(B - b * dt)
        print(f"  lambda0={lam0:.0e}: A={A:.15f} (|A-1|={errA:.2e}), "
              f"B={B:.15f} (|B-bdt|={errB:.2e})")
        # el error de la aproximación es de primer orden: |B-b*dt| = O(b*dt*lambda0*dt)
        assert errA < 2.0 * lam0 * dt
        assert errB < 2.0 * b * dt * lam0 * dt
    # continuidad de la media del tramo: c*+g(Ck-c*) con c*=b/lambda.
    # Se evalúa de forma estable para lambda pequeño.
    lam0 = 1e-9
    x = lam0 * dt
    # desarrollo en serie para evitar la cancelación de (x + expm1(-x)) ~ x^2/2
    g = 1.0 - x / 2.0 + x * x / 6.0 - x ** 3 / 24.0
    term_b = b * dt * (0.5 - x / 6.0 + x * x / 24.0 - x ** 3 / 120.0)
    mean = Ck * g + term_b
    print(f"  media con lambda->0: {mean:.15f};  Ck+b*dt/2 = {Ck+b*dt/2:.15f}; "
          f"|diferencia| = {abs(mean-(Ck+b*dt/2)):.2e} (O(lambda))")
    assert abs(mean - (Ck + b * dt / 2)) < 1e-7
    print("  [OK] A->1, B->b*dt y la media tiende a Ck+b*dt/2.")


def main():
    r = {}
    r["A"] = seccion_A_coeficientes_variables()
    r["B"] = seccion_B_crecimiento_h_variable()
    r["C"] = seccion_C_subsidencia_y_signos()
    r["D"] = seccion_D_deposicion_lineal()
    seccion_E_limite_lambda_cero()
    print("\nTODAS LAS COMPROBACIONES DE V6-A PASARON.")


if __name__ == "__main__":
    main()
