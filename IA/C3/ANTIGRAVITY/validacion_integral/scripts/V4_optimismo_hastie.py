"""V4. Alcance de la fórmula de optimismo de Hastie (7.21) para pérdida cuadrática, 0-1 y entropía binaria (prioridad 9).

Definiciones (Hastie pp. 228-229): op = Err_in - err con respuestas nuevas Y' en los mismos regresores,
omega = E_y(op) (7.20) y (7.21) omega = (2/N) sum Cov(yhat_i, y_i).

Se verifica por enumeración exacta (N pequeño, respuestas binarias dependientes entre sí) que:
 (1) cuadrática con y binaria y 0-1 con yhat en {0,1}: omega_i = 2 Cov(yhat_i, y_i) exacto;
 (2) entropía binaria con yhat = probabilidad ajustada: omega_i = Cov(y_i, logit p_i), no 2 Cov(p_i, y_i);
 (3) regla general para pérdidas afines en y: L(y,a)=y u(a)+v(a) => omega_i = -Cov(y_i, u(yhat_i));
 (4) escala: -log frente a devianza -2 log;
 (5) ejemplo de Codex y comparación a igual escala.
"""
from fractions import Fraction as F
from itertools import product
import math

def optimism(N, joint, fit, loss):
    """joint: dict y_vector -> prob (las y_i pueden ser dependientes). fit(y)-> tuple yhat_i (función de TODA la muestra).
    Nuevas respuestas Y'_i independientes de y, con la marginal de y_i. omega = E[ (1/N) sum_i (L(Y'_i,yhat_i) - L(y_i,yhat_i)) ]."""
    marg = [{0: sum(p for y, p in joint.items() if y[i] == 0), 1: sum(p for y, p in joint.items() if y[i] == 1)} for i in range(N)]
    om = 0.0
    for y, p in joint.items():
        yh = fit(y)
        for i in range(N):
            fresh = sum(marg[i][v] * loss(v, yh[i]) for v in (0, 1))
            om += float(p) * (float(fresh) - loss(y[i], yh[i])) / N
    return om

def cov_term(N, joint, fit, g):
    """(1/N) sum_i Cov(y_i, g(yhat_i))."""
    tot = 0.0
    for i in range(N):
        Ey = sum(float(p) * y[i] for y, p in joint.items())
        Eg = sum(float(p) * g(fit(y)[i]) for y, p in joint.items())
        Eyg = sum(float(p) * y[i] * g(fit(y)[i]) for y, p in joint.items())
        tot += Eyg - Ey * Eg
    return tot / N

# muestra de N=3 respuestas binarias dependientes (ley conjunta arbitraria no producto)
N = 3
w = [F(3), F(1), F(2), F(1), F(2), F(3), F(1), F(2)]
tot = sum(w)
joint = {y: wi / tot for y, wi in zip(product((0, 1), repeat=3), w)}

# ajuste que depende de toda la muestra: probabilidad suavizada hacia la media muestral
def fit_prob(y):
    m = sum(y) / N
    return tuple(min(max(0.5 * y[i] + 0.5 * m, 0.05), 0.95) * 0.9 + 0.05 for i in range(N))
def fit_hard(y):
    m = sum(y) / N
    return tuple(1 if (0.6 * y[i] + 0.4 * m) > 0.45 else 0 for i in range(N))

sq = lambda y, a: (y - a) ** 2
zo = lambda y, a: float(y != a)
ent = lambda y, p: -(y * math.log(p) + (1 - y) * math.log(1 - p))
dev = lambda y, p: 2 * ent(y, p)
logit = lambda p: math.log(p / (1 - p))

print('== (1) cuadrática y 0-1 (ŷ entero): omega = (2/N) sum Cov(ŷ,y) exacto')
print(' cuadrática, ŷ probabilidad : omega =', round(optimism(N, joint, fit_prob, sq), 12), ' 2/N sum Cov =', round(2 * cov_term(N, joint, fit_prob, lambda a: a), 12))
print(' 0-1, ŷ in {0,1}            : omega =', round(optimism(N, joint, fit_hard, zo), 12), ' 2/N sum Cov =', round(2 * cov_term(N, joint, fit_hard, lambda a: a), 12))

print('\n== (2) entropía binaria con ŷ=p fitted: la covarianza correcta es con logit(p)')
om_e = optimism(N, joint, fit_prob, ent)
print(' omega(-log)      =', round(om_e, 12))
print(' Cov(y, logit p)  =', round(cov_term(N, joint, fit_prob, logit), 12), '   <-- coincide')
print(' 2 Cov(y, p)      =', round(2 * cov_term(N, joint, fit_prob, lambda a: a), 12), '   <-- (7.21) literal con la escala de la cuadrática')
print(' Cov(y, p)        =', round(cov_term(N, joint, fit_prob, lambda a: a), 12))
om_d = optimism(N, joint, fit_prob, dev)
print(' omega(devianza -2 log) =', round(om_d, 12), ' = 2 Cov(y, logit p) =', round(2 * cov_term(N, joint, fit_prob, logit), 12))

print('\n== (3) regla general L(y,a)=y u(a)+v(a): omega = -(1/N) sum Cov(y, u(ŷ))')
# entropía: u = -logit; cuadrática binaria: u = 1-2a; 0-1 con ŷ entero: u = 1-2a
print(' entropía : -Cov(y,u) con u=-logit =', round(-cov_term(N, joint, fit_prob, lambda a: -logit(a)), 12))
print(' cuadrática: -Cov(y,u) con u=1-2a  =', round(-cov_term(N, joint, fit_prob, lambda a: 1 - 2 * a), 12), '(= 2 Cov(y,a))')

print('\n== (4)-(5) ejemplo de Codex: N=1, y~Bernoulli(1/2), p=1/4 si y=0, p=3/4 si y=1')
j1 = {(0,): F(1, 2), (1,): F(1, 2)}
f1 = lambda y: (0.25,) if y[0] == 0 else (0.75,)
print(' omega(-log) =', round(optimism(1, j1, f1, ent), 12), '= (1/2) log 3 =', round(0.5 * math.log(3), 12), '; Cov(y,logit p) =', round(cov_term(1, j1, f1, logit), 12))
print(' 2 Cov(y,p) =', round(2 * cov_term(1, j1, f1, lambda a: a), 6), ' (Codex compara -log con 2Cov: escalas distintas)')
print(' devianza: omega =', round(optimism(1, j1, f1, dev), 12), '= log 3;  2 Cov(y,p) =', round(2 * cov_term(1, j1, f1, lambda a: a), 6), '; -log: omega =', round(0.5*math.log(3), 6), ' Cov(y,p) =', round(cov_term(1, j1, f1, lambda a: a), 6))
print(' la discrepancia persiste a igual escala: log3=1.0986 vs 0.25 (devianza) y 0.5493 vs 0.125 (-log)')

print('\n== (6) regresión logística con 1 covariable (diseño fijo): optimismo exacto de la devianza frente a 2 d/N y 2 Cov(y,logit p)')
import numpy as np
rng = np.random.default_rng(11122026)
xs = np.array([-1.5, -0.5, 0.0, 0.5, 1.0, 2.0]); Nn = len(xs); true_p = 1 / (1 + np.exp(-(0.3 + 0.8 * xs)))
def mle(y, iters=50):
    W = np.column_stack([np.ones(Nn), xs]); b = np.zeros(2)
    for _ in range(iters):
        pr = 1 / (1 + np.exp(-W @ b)); H = W.T @ (W * (pr * (1 - pr))[:, None]) + 1e-9 * np.eye(2)
        b = b + np.linalg.solve(H, W.T @ (y - pr))
        if np.abs(b).max() > 12: break
    return np.clip(1 / (1 + np.exp(-W @ b)), 1e-6, 1 - 1e-6)
tot_op = 0.0; tot_cov = {i: [] for i in range(Nn)}; tot_cp = 0.0
Y = np.array(list(product((0, 1), repeat=Nn)))
prob = np.prod(np.where(Y == 1, true_p, 1 - true_p), axis=1)
P = np.array([mle(y) for y in Y])
Ld = lambda y, p: -2 * (y * np.log(p) + (1 - y) * np.log(1 - p))
fresh = (Ld(1, P) * true_p + Ld(0, P) * (1 - true_p))
op = ((fresh - Ld(Y, P)).mean(axis=1) * prob).sum()
cov_logit = sum(((Y[:, i] * np.log(P[:, i] / (1 - P[:, i])) * prob).sum() - (Y[:, i] * prob).sum() * (np.log(P[:, i] / (1 - P[:, i])) * prob).sum()) for i in range(Nn)) * 2 / Nn
cov_p = sum(((Y[:, i] * P[:, i] * prob).sum() - (Y[:, i] * prob).sum() * (P[:, i] * prob).sum()) for i in range(Nn)) * 2 / Nn
print(f' omega(devianza)={op:.4f};  (2/N) sum 2 Cov(y,logit p)/... = {cov_logit:.4f};  (2/N) sum Cov(ŷ=p, y) literal = {cov_p:.4f};  2d/N = {2*2/Nn:.4f}')
