"""Comprobaciones numéricas acotadas de la Unidad 1 de C3 (Antigravity).

Cada bloque contrasta una identidad o contraejemplo deducido analíticamente en
INVESTIGACION_C3_UNIDAD_01.md. Semilla fija. Sólo usa numpy.
"""
import numpy as np

rng = np.random.default_rng(20261204)


def cabecera(t):
    print("\n== " + t)


# V1. Identidad  sum_i ||h(x_i)||^2 = p  (varianza promedio p/N, Hastie (7.12))
cabecera("V1  sum_i ||h(x_i)||^2 = p")
N, p = 12, 3
X = rng.normal(size=(N, p))
A = X @ np.linalg.inv(X.T @ X)            # fila i: (X'X)^{-1} x_i  -> h(x_i)=X (X'X)^{-1} x_i
H = X @ A.T                                # columna i = h(x_i)
print("suma ||h(x_i)||^2 =", round(float((H ** 2).sum()), 12), " (p =", p, ")")

# V2. Diseño fijo, f no lineal: E err, Err_in y 2*sigma^2*p/N ;  sesgo de estimacion nulo
cabecera("V2  diseño fijo: Err_in = s2(1+p/N)+sesgo^2 ; E err = s2(1-p/N)+sesgo^2")
s2 = 1.0
f = X[:, 0] ** 2 - 0.5 * X[:, 1]           # f no lineal en el diseño: sesgo de modelo >0
Hat = X @ np.linalg.inv(X.T @ X) @ X.T
bias2 = float(((np.eye(N) - Hat) @ f) @ ((np.eye(N) - Hat) @ f)) / N
R = 200000
Y = f[None, :] + rng.normal(scale=np.sqrt(s2), size=(R, N))
fit = Y @ Hat                              # Hat simétrica
err = ((Y - fit) ** 2).mean(axis=1).mean()
Yn = f[None, :] + rng.normal(scale=np.sqrt(s2), size=(R, N))
errin = ((Yn - fit) ** 2).mean(axis=1).mean()
print("sesgo^2 (modelo, empirico) =", round(bias2, 4))
print("E err   MC =", round(float(err), 4), " teoria =", round(s2 * (1 - p / N) + bias2, 4))
print("Err_in  MC =", round(float(errin), 4), " teoria =", round(s2 * (1 + p / N) + bias2, 4))
print("Err_in - E err MC =", round(float(errin - err), 4), " 2 s2 p/N =", round(2 * s2 * p / N, 4))
# sesgo de estimacion respecto de beta* empirico: E beta_hat = (X'X)^{-1}X'f exactamente
bh = Y @ (X @ np.linalg.inv(X.T @ X))
print("max |E beta_hat - proy. empirica| =",
      round(float(np.abs(bh.mean(axis=0) - np.linalg.inv(X.T @ X) @ X.T @ f).max()), 4))

# V3. Diseño aleatorio gaussiano, modelo bien especificado: Err = s2 (1 + p/(N-p-1))
cabecera("V3  diseño aleatorio gaussiano: Err = s2 (1 + p/(N-p-1))")
R = 200000
Xs = rng.normal(size=(R, N, p))
beta = np.array([1.0, -2.0, 0.5])
ys = Xs @ beta + rng.normal(scale=np.sqrt(s2), size=(R, N))
XtX = np.einsum('rni,rnj->rij', Xs, Xs)
Xty = np.einsum('rni,rn->ri', Xs, ys)
bhat = np.linalg.solve(XtX, Xty[..., None])[..., 0]
x0 = rng.normal(size=(R, p))
y0 = x0 @ beta + rng.normal(scale=np.sqrt(s2), size=R)
err_test = ((y0 - (x0 * bhat).sum(axis=1)) ** 2).mean()
print("Err MC =", round(float(err_test), 4), " teoria =", round(s2 * (1 + p / (N - p - 1)), 4),
      " (p/N usado en (7.12) darí­a", round(s2 * (1 + p / N), 4), ")")
inv_mean = np.linalg.inv(XtX).mean(axis=0)
print("E[(X'X)^-1] diag MC =", np.round(np.diag(inv_mean), 4), " teoria 1/(N-p-1) =", round(1 / (N - p - 1), 4))

# V4. Mala especificación con diseño aleatorio: sesgo de estimación != 0 para OLS
cabecera("V4  X~U(0,1), f(x)=x^2, OLS sin intercepto: E beta_hat != beta* = 3/4")
for n in (1, 2, 5, 20):
    Xu = rng.uniform(size=(400000, n))
    bh = (Xu * Xu ** 2).sum(axis=1) / (Xu ** 2).sum(axis=1)
    print("N =", n, " E beta_hat MC =", round(float(bh.mean()), 4), " beta* = 0.75")

# V5. err > Err_T en una muestra concreta; E err < E Err_T en media
cabecera("V5  clase de constantes, Y~N(0,1): err puede superar Err_T")
y = np.array([-3.0, 3.0])
print("muestra (-3,3): err =", float(((y - y.mean()) ** 2).mean()), " Err_T = 1 + ybar^2 =", float(1 + y.mean() ** 2))
Ym = rng.normal(size=(400000, 2))
e = ((Ym - Ym.mean(axis=1, keepdims=True)) ** 2).mean(axis=1)
et = 1 + Ym.mean(axis=1) ** 2
print("P(err > Err_T) MC =", round(float((e > et).mean()), 4),
      " E err =", round(float(e.mean()), 4), " E Err_T =", round(float(et.mean()), 4))

# V6. Criterio marginal de inclusión con columnas ortogonales: Delta Err_in = s2/N - beta_j^2
cabecera("V6  columnas ortogonales (X'X=N I): Err_in(p) - Err_in(p-1) = s2/N - beta_p^2")
N6, J = 40, 6
Q, _ = np.linalg.qr(rng.normal(size=(N6, J)))
Xo = np.sqrt(N6) * Q
bet = np.array([1.5, 1.0, 0.6, 0.3, 0.2, 0.1])
f6 = Xo @ bet
s26 = 1.0
def err_in(q):
    Hq = Xo[:, :q] @ Xo[:, :q].T / N6
    r = (np.eye(N6) - Hq) @ f6
    return s26 + float(r @ r) / N6 + s26 * q / N6
vals = [err_in(q) for q in range(0, J + 1)]
for q in range(1, J + 1):
    print("q =", q, " Delta =", round(vals[q] - vals[q - 1], 5),
          " s2/N - beta_q^2 =", round(s26 / N6 - bet[q - 1] ** 2, 5))
print("q minimo =", int(np.argmin(vals)), " (incluir j sii beta_j^2 > s2/N =", s26 / N6, ")")
