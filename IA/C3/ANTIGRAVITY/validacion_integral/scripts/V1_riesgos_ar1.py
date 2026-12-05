"""V1. Riesgo marginal independiente frente a continuación temporal (prioridades 1 y 2).

Reconstrucción independiente, sin importar código de Codex:
 (a) AR(1) estacionario, N=2, phi=3/4: matriz de covarianza explícita y cálculo exacto con fracciones.
 (b) Monte Carlo del mismo ejemplo, simulando la trayectoria.
 (c) Signos de la diferencia copia-continuación para varios (phi, horizonte j).
 (d) Algoritmo aleatorio: la semilla integrada añade varianza; riesgo del artefacto frente al del procedimiento.
 (e) Desigualdad E err <= R*_F <= E R_P con marginales distintas cuya mezcla es P (clase de constantes).
 (f) Riesgo condicionado a la historia frente a la media sobre historias: el óptimo a un paso.
"""
from fractions import Fraction as F
import numpy as np

print('== (a) exacto con matriz de covarianza explícita (índices 1,2 entrenamiento; 3 siguiente)')
phi = F(3, 4)
idx = [1, 2, 3]
S = [[phi ** abs(i - j) for j in idx] for i in idx]          # varianza marginal 1
# media ajustada c = (Z1+Z2)/2
w = [F(1, 2), F(1, 2), F(0)]
def quad(a, b):                                                 # Cov(a'Z, b'Z)
    return sum(a[i] * S[i][j] * b[j] for i in range(3) for j in range(3))
var_mean = quad(w, w)
cov_next = quad([F(0), F(0), F(1)], w)
# error empírico de ajuste: (1/2) sum_i (Z_i - c)^2 ; esperanza = 1 - Var(c)
def resid_vec(i):                                               # coeficientes de Z_i - c
    return [(F(1) if k == i else F(0)) - w[k] for k in range(3)]
fit = F(1, 2) * sum(quad(resid_vec(i), resid_vec(i)) for i in range(2))
copy = 1 + var_mean
nxt = quad([w[0] * -1, w[1] * -1, F(1)], [w[0] * -1, w[1] * -1, F(1)])
print('Var(media)=', var_mean, ' Cov(Z3,media)=', cov_next)
print('E err ajuste =', fit, '  copia =', copy, '  siguiente =', nxt, '  óptimo a un paso (1-phi^2) =', 1 - phi ** 2)
assert (fit, copy, nxt) == (F(1, 8), F(15, 8), F(9, 16))

print('\n== (b) Monte Carlo (AR(1) gaussiano, 2e6 trayectorias)')
rng = np.random.default_rng(5122026)
R = 2_000_000
ph = 0.75
z1 = rng.normal(size=R)
z2 = ph * z1 + np.sqrt(1 - ph ** 2) * rng.normal(size=R)
z3 = ph * z2 + np.sqrt(1 - ph ** 2) * rng.normal(size=R)
c = (z1 + z2) / 2
zc = rng.normal(size=R)                     # copia independiente marginal
print('E err      ', round(float((((z1 - c) ** 2 + (z2 - c) ** 2) / 2).mean()), 4), ' (1/8 = 0.125)')
print('E R_P copia', round(float(((zc - c) ** 2).mean()), 4), ' (15/8 = 1.875)')
print('siguiente  ', round(float(((z3 - c) ** 2).mean()), 4), ' (9/16 = 0.5625)')
print('phi*Z2     ', round(float(((z3 - ph * z2) ** 2).mean()), 4), ' (7/16 = 0.4375)')
print('riesgo condicionado a la historia, regla c: media por tramos de z2 =',
      [round(float(((z3 - c)[(z2 > a) & (z2 <= b)] ** 2).mean()), 3) for a, b in [(-9, -1), (-1, 0), (0, 1), (1, 9)]])

print('\n== (c) signo de Err_copia - Err_siguiente = 2 Cov(Z_{N+j}, media) = (2/N) phi^(j-1) sum_{i=1..N} phi^i')
for N in (2, 3):
    for p in (F(3, 4), F(-3, 4), F(-1, 2), F(9, 10)):
        row = []
        for j in (1, 2, 3):
            d = 2 * p ** (j - 1) * sum(p ** i for i in range(1, N + 1)) / N
            row.append(('+' if d > 0 else '-' if d < 0 else '0') + f'{float(d):.4f}')
        print(f'N={N} phi={float(p):+.2f} j=1,2,3 ->', row)
# comprobación directa con la matriz de covarianza (N=3, phi=-3/4, j=2)
N, p, j = 3, F(-3, 4), 2
tot = list(range(1, N + j + 1))
Sg = [[p ** abs(a - b) for b in tot] for a in tot]
wv = [F(1, N)] * N + [F(0)] * j
cv = sum(Sg[N + j - 1][k] * wv[k] for k in range(N + j))
assert 2 * cv == 2 * p ** (j - 1) * sum(p ** i for i in range(1, N + 1)) / N
print('identidad con matriz de covarianza: ok')

print('\n== (d) algoritmo aleatorio: riesgo del artefacto frente al del procedimiento (clase constante, ruido en la regla)')
# regla f_s = Zbar + s, s ~ N(0,tau^2) independiente de los datos; evaluación en copia independiente
tau2 = 0.3
R_proc = 1 + 7 / 8 + tau2                 # promedia sobre semilla: sesgo^2 + var(datos) + var(semilla) + ruido
s = rng.normal(scale=np.sqrt(tau2), size=R)
print('E R_P artefacto (semilla integrada) MC =', round(float(((zc - (c + s)) ** 2).mean()), 4), ' teoría =', round(R_proc, 4))
print('para una semilla fija s0=0.8: riesgo condicionado =', round(float(((zc - (c + 0.8)) ** 2).mean()), 4), ' (1+7/8+0.64)')

print('\n== (e) E err <= R*_F <= E R_P con marginales distintas de media P')
# tres pares: Z_i ~ N(m_i,1) con m=(-1,0,1): mezcla equiponderada P = media de leyes; clase de constantes
m = np.array([-1.0, 0.0, 1.0]); Rr = 1_500_000
Zs = m[None, :] + rng.normal(size=(Rr, 3))      # independientes por simplicidad; la desigualdad no lo exige
cc = Zs.mean(axis=1)
err = ((Zs - cc[:, None]) ** 2).mean(axis=1).mean()
muP, varP = m.mean(), 1 + m.var()               # P = mezcla equiponderada: media 0, varianza 1+2/3
RstarF = varP                                   # mejor constante: media de P
ERP = varP + 1 / 3 * 1                           # E R_P(Zbar)= varP + Var(Zbar) + (E Zbar - muP)^2, Var=1/3
print('E err =', round(float(err), 4), ' R*_F =', round(RstarF, 4), ' E R_P =', round(ERP, 4))
assert err <= RstarF <= ERP

print('\n== (f) el riesgo condicionado a la historia no es el riesgo de la copia: óptimo a un paso')
print('Err(phi Z2)=1-phi^2=7/16 < Err(c|siguiente)=9/16 < Err(copia)=15/8; el óptimo constante marginal (1) no es cota para continuación')
