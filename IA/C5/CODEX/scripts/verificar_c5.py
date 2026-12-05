from fractions import Fraction as F
from itertools import product
from math import exp, isclose, sqrt, tanh

import numpy as np

# U1: productos ordenados, de rango uno, y gradiente terminal/intermedio.
a = np.array([[0, 2], [0, 0]])
b = a.T
assert np.all(a @ a == 0) and np.all(b @ b == 0)
assert (b @ a)[1, 1] == 4 and (a @ b)[1, 1] == 0
def objective(h):
    l1 = np.array([2, -1]) @ (a @ h)
    l2 = np.array([0, 1]) @ (b @ a @ h)
    return l1 + l2
g = a.T @ np.array([2, -1]) + a.T @ b.T @ np.array([0, 1])
assert np.array_equal(g, [objective(x) for x in np.eye(2)])
print("U1. Jacobianos: AB y BA difieren; radio individual 0; gradiente acumulado", g.tolist())

# U2: LSTM escalar con compuertas constantes y candidato dependiente del estado.
# h0 = tanh(c0)/2; f=i=o=1/2; g1=tanh(2 h0).
def cell(c):
    return c/2 + tanh(tanh(c))/2
eps = 1e-5
assert isclose((cell(eps)-cell(-eps))/(2*eps), 1, abs_tol=1e-9)
assert not np.array_equal(a @ np.diag([0,1]), np.diag([0,1]) @ a)
def offsets(layers):
    support, jump = {0}, 1
    for k,d,s in layers:
        support = {old+u*d*jump for old in support for u in range(k)}
        jump *= s
    return support
assert offsets([(2,2,1),(2,4,1)]) == {0,2,4,6}
assert offsets([(2,2,2),(2,3,1)]) == {0,2,6,8}
assert offsets([(2,2**i,1) for i in range(4)]) == set(range(16))
assert offsets([(3,1,1),(3,1,1),(3,2,1),(3,2,1)]) == set(range(13))
print("U2. LSTM ruta directa 1/2, completa 1; GRU no conmutativo; soporte con huecos y paso verificado")

# U3: varianza exacta en ley finita con covarianzas cruzadas de coordenadas.
q = [(u, u) for u in (-1,1)]
k = [(u, 2*u) for u in (-1,1)]
dots = [sum(a*b for a,b in zip(x,y)) for x,y in product(q,k)]
assert F(sum(t*t for t in dots),len(dots)) == 9
assert np.trace(np.array([[1,1],[1,1]]) @ np.array([[1,2],[2,4]])) == 9
def attention(q,k,v,m):
    logits = q @ k.T / sqrt(q.shape[1])
    if not np.all(m.any(axis=1)):
        raise ValueError("consulta sin claves")
    logits = np.where(m,logits,-np.inf)
    w = np.exp(logits-logits.max(axis=1,keepdims=True))
    return (w/w.sum(axis=1,keepdims=True)) @ v
x = np.arange(6).reshape(3,2)/3
p = [2,0,1]
m = np.tri(3,dtype=bool)
out = attention(x,x,x,m)
assert np.allclose(attention(x[p],x[p],x[p],m[np.ix_(p,p)]),out[p])
assert not np.allclose(attention(x[p],x[p],x[p],m),out[p])
assert np.allclose(attention(x,x[p],x[p],m[:,p]),out)
try:
    attention(x,x,x,np.zeros((3,3),bool))
except ValueError:
    pass
else:
    raise AssertionError("se admitió fila vacía")
targets = [1,2,3]
shifted = [0]+targets[:-1]
assert all(y not in shifted[:j+1] for j,y in enumerate(targets))
assert all(y in targets[:j+1] for j,y in enumerate(targets))
print("U3. Varianza 9; equivariancia e invariancia comprobadas; diagonal sólo segura con blancos desplazados")

# U4: parches, RevIN y contraejemplo de normalización frente a cambio de forma.
for l in range(3,10):
    for width, step in product(range(1,l+1), range(1,5)):
        for right in (0, step):
            starts = list(range(0,l+right-width+1,step))
            assert len(starts)==1+(l+right-width)//step
def normalize(x, gamma, beta):
    mu=x.mean()
    scale=sqrt(x.var()+.01)
    return gamma*(x-mu)/scale+beta,mu,scale
for x in (np.array([3.,3.,3.]),np.array([1.,2.,6.])):
    for gamma in (-2.,.25):
        z,mu,s=normalize(x,gamma,3.)
        assert np.allclose(mu+s*(z-3.)/gamma,x)
u = np.array([-1.,-1.,1.,1.])
v = np.array([-sqrt(2),0,0,sqrt(2)])
assert isclose(u.var(),v.var()) and set(normalize(u,1,0)[0])!=set(normalize(v,1,0)[0])
print("U4. Conteo exhaustivo de parches; RevIN reconstruye ventanas constantes y variables; la forma difiere")
