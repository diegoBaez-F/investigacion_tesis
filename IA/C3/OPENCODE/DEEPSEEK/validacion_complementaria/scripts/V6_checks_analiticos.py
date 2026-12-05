#!/usr/bin/env python3
"""V6 (parte E). Comprobaciones analíticas puntuales de C3.

Cubre fracciones exactas de C3-U1-02, el factor finito de C3-U2-01/02,
el homólogo de C3-U3-03 y el umbral de C3-U3-05.
"""
import math
import numpy as np


def main():
    print("== C3-U1-02 fracciones N=2, phi=3/4 ==")
    phi, N = 0.75, 2
    S = sum(phi ** abs(i - j) for i in range(N) for j in range(N)) / N ** 2
    cov = sum(phi ** abs(3 - (j + 1)) for j in range(N)) / N
    fit, copy, nxt, opt = 1 - S, 1 + S, 1 + S - 2 * cov, 1 - phi ** 2
    print("V_N", S, "fit", fit, "copy", copy, "cov", cov,
          "next", nxt, "opt", opt)
    assert abs(S - 7 / 8) < 1e-12 and abs(fit - 1 / 8) < 1e-12
    assert abs(copy - 15 / 8) < 1e-12 and abs(cov - 21 / 32) < 1e-12
    assert abs(nxt - 9 / 16) < 1e-12 and abs(opt - 7 / 16) < 1e-12
    print("OK fracciones exactas")

    print("\n== C3-U2-01/U2-02 factor finito AR(1) ==")
    def kappa_dir(phi, N):
        return 1 + 2 * sum((1 - l / N) * phi ** l for l in range(1, N))

    def kappa_closed(phi, N):
        return ((1 + phi) / (1 - phi)
                - 2 * phi * (1 - phi ** N) / (N * (1 - phi) ** 2))

    for N, phi in [(24, 0.99), (10, 0.7), (50, 0.9), (3, -0.5)]:
        kd, kc = kappa_dir(phi, N), kappa_closed(phi, N)
        nef, lim = N / kc, (1 - phi) / (1 + phi)
        print(f"N={N:3d} phi={phi: .2f} kappa_dir={kd:.12f} "
              f"kappa_closed={kc:.12f} dif={abs(kd-kc):.2e} "
              f"Nef={nef:.6f} Nef/N_lim={lim:.6f} asint({N})={N*lim:.4f}")
        assert abs(kd - kc) < 1e-9
    print("OK factor finito")

    print("\n== C3-U3-03 homólogo n+h-s*ceil(h/s) ==")
    for n, h, s in [(24, 1, 24), (24, 24, 24), (24, 25, 24), (24, 48, 24),
                    (10, 5, 7), (0, 1, 1), (100, 13, 4)]:
        idx = n + h - s * math.ceil(h / s)
        brute = max(k for k in range(n + 1) if (k - (n + h)) % s == 0)
        print(f"n={n} h={h} s={s} -> idx={idx} brute={brute}")
        assert idx == brute
    print("OK homólogo")

    print("\n== C3-U3-05 riesgos AR(1) y umbral ==")
    for phi in [0.0, 0.3, 0.5, 0.7, -0.4]:
        for h in [1, 2, 3]:
            pers, const, opt = 2 * (1 - phi ** h), 1.0, 1 - phi ** (2 * h)
            print(f"phi={phi: .2f} h={h} pers={pers:.6f} const=1 "
                  f"opt={opt:.6f} pers<const? {pers < const} "
                  f"(phi^h>1/2? {phi ** h > 0.5})")
            assert (pers < const) == (phi ** h > 0.5)
    print("OK riesgos AR(1)")
    print("\nTODAS LAS COMPROBACIONES ANALÍTICAS EXTRA PASARON.")


if __name__ == "__main__":
    main()
