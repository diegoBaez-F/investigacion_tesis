"""V3. Factor finito de varianza, tamaño efectivo, casos límite y dependencia de errores/pérdidas (prioridades 4 y 5).

Todo se reconstruye desde la definición Var(mean) = 1' R 1 / N^2 con la matriz de autocorrelación explícita
y aritmética racional, sin usar la fórmula cerrada para generarla.
"""
from fractions import Fraction as F
import numpy as np


def kappa_matrix(N, r):
    """kappa = N Var(mean)/sigma^2 = (1/N) 1' R 1."""
    return F(sum(r(abs(i - j)) for i in range(N) for j in range(N)), N)


def kappa_closed(N, p):
    return (1 + p) / (1 - p) - 2 * p * (1 - p ** N) / (N * (1 - p) ** 2)


print('== (a) fórmula cerrada AR(1) frente a la suma de la matriz de autocorrelación (exacto)')
for p in (F(3, 4), F(-3, 4), F(1, 2), F(-9, 10), F(99, 100), F(-99, 100), F(1, 3)):
    for N in (1, 2, 3, 5, 24, 60):
        assert kappa_matrix(N, lambda l: p ** l) == kappa_closed(N, p), (p, N)
print('ok: 7 coeficientes x 6 tamaños')

print('\n== (b) cotas 0 <= kappa <= N y extremos')
for p in (F(-1), F(1)):
    print('phi =', p, ' kappa_N (N=2..8):', [str(kappa_matrix(N, lambda l: p ** l)) for N in range(2, 9)])
assert all(0 <= kappa_closed(N, F(k, 100)) <= N for N in (2, 5, 10, 50) for k in range(-99, 100))
print('0 <= kappa <= N en la rejilla |phi|<=0.99: ok')

print('\n== (c) error uniforme en [-1,0]: sup |kappa_N - kappa_inf| frente a 4/N; error relativo de N_ef/N')
for N in (10, 24, 100, 720):
    ps = [F(-k, 1000) for k in range(0, 1000)]
    errs = [abs(float(kappa_closed(N, p) - (1 + p) / (1 - p))) for p in ps]
    rel = [abs(float((1 / kappa_closed(N, p)) / ((1 - p) / (1 + p)) - 1)) for p in ps if p > F(-99, 100)]
    print(f'N={N:4}: sup error abs = {max(errs):.5f} (4/N = {4 / N:.5f}); sup error relativo de N_ef/N con phi>-0.99 = {max(rel):.3f}')
print('N=24, phi=0.99: kappa exacto =', float(kappa_closed(24, F(99, 100))), ' kappa_inf =', float(F(199, 1) / 1 * 1 / 1) if False else 199.0,
      ' (error absoluto ~177: la aproximación asintótica falla en valor absoluto cerca de +1)')

print('\n== (d) valores citados por Codex')
k = kappa_closed(24, F(99, 100)); print('N=24 phi=.99: kappa=%.6f N_ef=%.6f atajo N(1-phi)/(1+phi)=%.6f' % (k, 24 / k, 24 * 0.01 / 1.99))
k = kappa_closed(100, F(-9, 10)); print('N=100 phi=-.9: kappa=%.8f N_ef=%.4f' % (k, 100 / k))
k = kappa_closed(720, F(-4, 5)); k2 = kappa_closed(720, F(16, 25))
print('N=720 phi=-.8: N_ef(e)=%.4f  N_ef(e^2)=%.4f (autocorrelación de e^2 = phi^(2|l|), gaussiano centrado)' % (720 / k, 720 / k2))

print('\n== (e) kappa_N = 1 sin independencia: MA(2) theta=(1/2,-1/2), N=3')
t1, t2 = F(1, 2), F(-1, 2)
den = 1 + t1 ** 2 + t2 ** 2
r1, r2 = t1 * (1 + t2) / den, t2 / den
kap = 1 + 2 * (F(2, 3) * r1 + F(1, 3) * r2)
print('r1 =', r1, ' r2 =', r2, ' kappa_3 =', kap, '-> N_ef = 3 con dependencia no nula')
assert kap == 1 and r1 != 0

print('\n== (f) varianza de la media nula con sigma^2>0 y alternancia; Z_t = e_t - e_{t-1}')
for N in (3, 4, 5, 6):
    print(' alternante (-1)^l: N =', N, ' kappa =', kappa_matrix(N, lambda l: (-1) ** l))
for N in (3, 6, 12):  # diferencia: autocorr r1=-1/2 ; kappa=1/N
    print(' diferencia de ruido blanco: N =', N, ' kappa =', kappa_matrix(N, lambda l: F(1) if l == 0 else (F(-1, 2) if l == 1 else F(0))), ' (1/N =', F(1, N), ')')

print('\n== (g) errores incorrelacionados con pérdidas correlacionadas (amplitud compartida; no gaussiano conjunto)')
# e_t = A eps_t, A in {1,3} equiprobable compartida; eps_t iid N(0,1)
EA2, EA4 = F(1 + 9, 2), F(1 + 81, 2)
var_e2 = EA4 * 3 - EA2 ** 2           # E[e^4] - (E e^2)^2
cov_e2 = EA4 - EA2 ** 2               # Cov(e_t^2, e_s^2), t != s  (E eps^2 =1)
rho_e2 = cov_e2 / var_e2
print('Cov(e_t,e_s)=0 (blanco);  autocorr de e^2 =', rho_e2, '=', float(rho_e2), 'para todo desfase')
for N in (24, 100):
    print(f'  N={N}: N_ef(e)={N}; N_ef(e^2)={float(N / kappa_matrix(N, lambda l: F(1) if l == 0 else rho_e2)):.3f}')
print(' fórmula 2 gamma_e(l)^2 daría autocorrelación 0 de e^2: falla sin gaussianidad conjunta')

print('\n== (h) diferencia pareada: Var(media de D) depende de la covarianza cruzada (Monte Carlo)')
rng = np.random.default_rng(9122026)
T = 400000; ph = 0.8
eps = rng.normal(size=T + 1); y = np.zeros(T + 1)
for t in range(1, T + 1): y[t] = ph * y[t - 1] + eps[t]
eA = y[1:] - ph * y[:-1]; eB = y[1:] - 0.5 * y[:-1]
LA, LB = eA ** 2, eB ** 2; D = LA - LB
def acov(a, b, l):
    a = a - a.mean(); b = b - b.mean()
    return float((a[l:] * b[:len(b) - l]).mean()) if l >= 0 else float((a[:l] * b[-l:]).mean())
for l in (0, 1, 2):
    lhs = acov(D, D, l)
    rhs = acov(LA, LA, l) + acov(LB, LB, l) - acov(LA, LB, l) - acov(LB, LA, l)
    print(f' lag {l}: gamma_D={lhs:.4f}  gamma_A+gamma_B-Gam_AB-Gam_BA={rhs:.4f}')
print(' autocorr lag1 de LA=%.3f (innovación pura: 0), LB=%.3f, D=%.3f' % (acov(LA, LA, 1) / acov(LA, LA, 0), acov(LB, LB, 1) / acov(LB, LB, 0), acov(D, D, 1) / acov(D, D, 0)))
print(' suma de varianzas gamma_A(0)+gamma_B(0)=%.4f, gamma_D(0)=%.4f -> la comparación pareada reduce la varianza' % (acov(LA, LA, 0) + acov(LB, LB, 0), acov(D, D, 0)))

print('\n== (i) contraejemplo de Codex a Sigma=11^T persiste con ruido no degenerado Sigma = 11^T + eps I')
x = np.diag([2., 1.]); a = np.linalg.solve(x.T @ x + np.eye(2), x.T); o = np.linalg.inv(x)
for e in (0.0, 0.05, 0.1, 0.15, 0.16):
    sg = np.ones((2, 2)) + e * np.eye(2)
    ev = np.linalg.eigvalsh(o @ sg @ o.T - a @ sg @ a.T)
    print(f' eps={e:4}: autovalores', np.round(ev, 5), '-> indefinida' if ev[0] < 0 else '-> semidefinida positiva')
