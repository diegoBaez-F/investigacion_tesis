"""V2. Descomposición cuadrática y ridge bajo covarianza general del ruido (prioridad 3).

Comprobaciones independientes:
 (a) Sesgo y covarianza de ridge condicionados al diseño: fórmulas cerradas frente a Monte Carlo con ruido correlacionado.
 (b) Factor de varianza por dirección singular s_j^2 para Sigma arbitraria; falta de orden de Loewner en la matriz completa.
 (c) Varianza predictiva en un regresor x0: ridge puede superar a OLS con ruido correlacionado.
 (d) Descomposición riesgo = R* + sesgo^2 + varianza con ruido correlacionado, diseño fijo y evaluación en copia independiente.
 (e) Diseño singular: OLS de norma mínima (pseudoinversa) frente a ridge; el predictor proyectado no cambia.
 (f) Intercepto: centrar equivale a ridge con intercepto libre aun con Sigma general.
"""
import numpy as np

rng = np.random.default_rng(7122026)

print('== (a) formulas cerradas frente a Monte Carlo (diseño fijo 6x3, Sigma AR(1) rho=0.8)')
N, p, lam = 6, 3, 1.5
X = rng.normal(size=(N, p)); X -= X.mean(axis=0)               # diseño centrado
beta = np.array([1.0, -2.0, 0.5])
rho = 0.8
Sigma = rho ** np.abs(np.subtract.outer(np.arange(N), np.arange(N)))
Lc = np.linalg.cholesky(Sigma)
A = np.linalg.inv(X.T @ X + lam * np.eye(p))
R = 400000
eps = rng.normal(size=(R, N)) @ Lc.T
Y = X @ beta + eps                                              # intercepto 0 y X centrado
b_hat = Y @ X @ A                                               # A simétrica
bias_th = -lam * A @ beta
cov_th = A @ X.T @ Sigma @ X @ A
print('sesgo MC     ', np.round(b_hat.mean(axis=0) - beta, 4), ' teoría', np.round(bias_th, 4))
print('max |Cov MC - teoría| =', round(float(np.abs(np.cov(b_hat.T) - cov_th).max()), 5))

print('\n== (b) por dirección singular: Var ratio = s_j^2 para cualquier Sigma; matriz completa sin orden')
U, d, Vt = np.linalg.svd(X, full_matrices=False)
s = d ** 2 / (d ** 2 + lam)
cov_ols = np.linalg.inv(X.T @ X) @ X.T @ Sigma @ X @ np.linalg.inv(X.T @ X)
V = Vt.T
ratio = [(V[:, j] @ cov_th @ V[:, j]) / (V[:, j] @ cov_ols @ V[:, j]) for j in range(p)]
print('cociente de varianzas en v_j:', np.round(ratio, 6), ' s_j^2 =', np.round(s ** 2, 6))
assert np.allclose(ratio, s ** 2)
# caso de Codex
x = np.diag([2., 1.]); sg = np.ones((2, 2)); lam1 = 1.0
a = np.linalg.solve(x.T @ x + lam1 * np.eye(2), x.T); o = np.linalg.inv(x)
D = o @ sg @ o.T - a @ sg @ a.T
print('X=diag(2,1), Sigma=11^T, lambda=1: Cov(OLS)-Cov(ridge)=\n', np.round(D, 5), '\n autovalores', np.round(np.linalg.eigvalsh(D), 5))
# dirección explícita en la que ridge tiene MAYOR varianza
v = np.array([1., -0.4])
print('direccion (1,-0.4): Var OLS =', round(float(v @ (o @ sg @ o.T) @ v), 4), ' Var ridge =', round(float(v @ (a @ sg @ a.T) @ v), 4))

print('\n== (c) varianza predictiva en x0 con ruido correlacionado (mismo ejemplo)')
x0 = np.array([1., -0.4])
print('x0=(1,-0.4): Var(x0 b_OLS)=', round(float(x0 @ (o @ sg @ o.T) @ x0), 4), ' Var(x0 b_ridge)=', round(float(x0 @ (a @ sg @ a.T) @ x0), 4))
sg_sph = np.eye(2)
print('con ruido esférico: OLS', round(float(x0 @ (o @ sg_sph @ o.T) @ x0), 4), ' ridge', round(float(x0 @ (a @ sg_sph @ a.T) @ x0), 4))
# ruido esférico: ridge nunca aumenta la varianza (Loewner)
print('esférico: autovalores Cov(OLS)-Cov(ridge) =', np.round(np.linalg.eigvalsh(o @ o.T - a @ a.T), 5), '(>=0)')

print('\n== (d) R* + sesgo^2 + varianza con ruido correlacionado (diseño fijo, copia independiente de la misma ley de ruido)')
f = X @ beta + 0.7 * (X[:, 0] ** 2 - (X[:, 0] ** 2).mean())    # media verdadera no lineal en el diseño
Yf = f + rng.normal(size=(R, N)) @ Lc.T
Hr = X @ A @ X.T                                                # suavizador ridge (solo pendientes) sobre datos centrados
yc = Yf - Yf.mean(axis=1, keepdims=True)
fit_r = yc @ Hr + Yf.mean(axis=1, keepdims=True)
Ynew = f + rng.normal(size=(R, N)) @ Lc.T                       # nuevas respuestas en los mismos regresores, independientes de Y
risk = ((Ynew - fit_r) ** 2).mean()
mean_fit = fit_r.mean(axis=0)
sesgo2 = ((mean_fit - f) ** 2).mean()
var = ((fit_r - mean_fit) ** 2).mean()
ruido = np.trace(Sigma) / N
print('riesgo MC =', round(float(risk), 4), ' ruido + sesgo^2 + varianza =', round(float(ruido + sesgo2 + var), 4),
      f' (ruido={ruido:.3f}, sesgo2={sesgo2:.3f}, var={var:.3f})')

print('\n== (e) diseño singular: pseudoinversa y ridge')
Xs = np.column_stack([X[:, 0], X[:, 1], X[:, 0] + X[:, 1]])      # columna redundante
ys = Xs @ np.array([1., 2., 0.]) + rng.normal(size=N)
b_mn = np.linalg.pinv(Xs) @ ys
Ar = np.linalg.solve(Xs.T @ Xs + 1e-9 * np.eye(3), Xs.T @ ys)
print('rango X =', np.linalg.matrix_rank(Xs), ' OLS norma mínima =', np.round(b_mn, 4), ' ridge lambda->0+ =', np.round(Ar, 4))
b_other = b_mn + np.array([1., 1., -1.]) * 0.9
print('el ajuste no cambia a lo largo del núcleo: ||X b - X b2|| =', round(float(np.linalg.norm(Xs @ b_mn - Xs @ b_other)), 12))

print('\n== (f) intercepto libre equivale a centrar (ruido general)')
Xr = rng.normal(size=(N, p)) + 3.0
yr = 5.0 + Xr @ beta + rng.normal(size=N)
# ridge con intercepto sin penalizar vía sistema aumentado
Pm = np.diag([0.0] + [lam] * p)
W = np.column_stack([np.ones(N), Xr])
sol = np.linalg.solve(W.T @ W + Pm, W.T @ yr)
Xc = Xr - Xr.mean(axis=0); yc2 = yr - yr.mean()
sol_c = np.linalg.solve(Xc.T @ Xc + lam * np.eye(p), Xc.T @ yc2)
print('pendientes aumentado', np.round(sol[1:], 6), ' centrado', np.round(sol_c, 6))
assert np.allclose(sol[1:], sol_c)
print('Cov(pendientes) = A X_c^T Sigma X_c A: depende de Sigma (no de C Sigma C) porque X_c^T 1 = 0')
