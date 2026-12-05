from fractions import Fraction as F
from math import exp
import numpy as np

# H-01: polynomial derivative, forward sensitivities and reverse adjoints.
theta = F(1, 2)
h = [theta**2]
s = [2*theta]
for x in (1,-1):
    h.append(theta*h[-1]+x)
    s.append(h[-2]+theta*s[-1])
poly = [theta**2,theta**3+1,theta**4+theta-1]
dpoly = [2*theta,3*theta**2,4*theta**3+1]
assert h == poly and s == dpoly
exact = sum(d*(v+theta)+v for d,v in zip(dpoly,poly))
g = [v+theta for v in h]
lam = g.copy()
for t in (1,0):
    lam[t] += theta*lam[t+1]
direct = sum(h)
initial = s[0]*lam[0]
transitions = sum(h[t-1]*lam[t] for t in (1,2))
assert exact == direct+initial+transitions == F(3)
print("H-01. Total",exact,"directa",direct,"estado inicial",initial,"transiciones",transitions)

# H-02: different source widths and lengths, two heads and block expansion.
rng = np.random.default_rng(83)
nq,nk,dq,ds,dk,dv,b,do = 3,5,4,6,2,3,2,4
u, s = rng.normal(size=(nq,dq)), rng.normal(size=(nk,ds))
parts = []
for _ in range(b):
    q = u @ rng.normal(size=(dq,dk))
    k = s @ rng.normal(size=(ds,dk))
    v = s @ rng.normal(size=(ds,dv))
    scores = q@k.T / np.sqrt(dk)
    weights = np.exp(scores-scores.max(axis=1,keepdims=True))
    weights /= weights.sum(axis=1,keepdims=True)
    parts.append(weights@v)
    assert parts[-1].shape == (nq,dv)
wo = rng.normal(size=(b*dv,do))
y = np.concatenate(parts,axis=1) @ wo
assert y.shape == (nq,do)
np.testing.assert_allclose(y,sum(h @ w for h,w in zip(parts,np.split(wo,b))))
print("H-02. Cabezas",parts[0].shape,"concatenación",(nq,b*dv),"salida",y.shape)

# H-03: labels are records carrying IDs, even if their values repeat.
records = [(1,7),(2,7),(3,7)]
shifted = [None]+records[:-1]

def dependencies(inputs,inclusive):
    ids = [set() if item is None else {item[0]} for item in inputs]
    for _ in range(2):
        new = [ids[j] | set().union(*ids[:j+int(inclusive)]) for j in range(len(ids))]
        ids = new
    return ids

safe = dependencies(shifted,True)
unsafe = dependencies(records,False)
assert safe == [set(),{1},{1,2}] and unsafe == [{1},{1,2},{1,2,3}]
assert all(y[0] not in ids for y,ids in zip(records,safe))
assert all(y[0] in ids for y,ids in zip(records,unsafe))
assert 1/(1+exp(0)) != 1/(1+exp(-1))
print("H-03. Con datos repetidos, dependencias de salida correctas",list(map(sorted,safe)),"e incorrectas",list(map(sorted,unsafe)))

# H-04: exact empirical quantile endpoints via CDF >= and >.
def extremes(values,p):
    values=sorted(values)
    return (next(v for i,v in enumerate(values,1) if F(i,len(values))>=p),
            next(v for i,v in enumerate(values,1) if F(i,len(values))>p))
for values in ([0,2],[0,0,2,3]):
    for p in (F(1,4),F(1,2),F(3,4)):
        for a in (3,-3):
            g=lambda z:a*z+1
            endpoints=extremes(values,p if a>0 else 1-p)
            assert extremes(list(map(g, values)),p)==tuple(sorted(map(g,endpoints)))
assert extremes([0,-2],F(1,2)) == (-2,0)
assert extremes([4,4],F(1,2)) == (4,4)
gamma, eps, x, mu = F(1,100),F(1,10),F(3),F(1)
assert mu + gamma*(x-mu)/(gamma+eps*eps) == 2 != x
print("H-04. Mediana de -Z: [-2,0]. La división estabilizada no recompone exactamente x.")

# H-05: finite differences for LN, Pre-LN and Post-LN; exact cancellation.
eps = .1
x = np.array([-.1,.3,.85])
gain = np.array([.8,1.5,-.4])
P = np.eye(3)-np.ones((3,3))/3
M = rng.normal(size=(3,3))
def ln(x):
    c = P@x
    return gain*c/np.sqrt(c@c/3+eps)
def jac(x):
    c=P@x
    s=np.sqrt(c@c/3+eps)
    return np.diag(gain)@(P/s-np.outer(c,c)/(3*s**3))
def finite(f,x):
    return np.column_stack([(f(x+1e-6*v)-f(x-1e-6*v))/2e-6 for v in np.eye(x.size)])
np.testing.assert_allclose(jac(x),finite(ln,x),atol=1e-8)
np.testing.assert_allclose(np.eye(3)+M@jac(x),finite(lambda u:u+M@ln(u),x),atol=1e-8)
np.testing.assert_allclose(jac(x+M@x)@(np.eye(3)+M),finite(lambda u:ln(u+M@u),x),atol=1e-8)
np.testing.assert_allclose(jac(x)@np.ones(3),np.zeros(3),atol=1e-12)
centered=np.array([1,-1,0])
np.testing.assert_allclose((np.eye(3)-P)@centered,0,atol=1e-12)
print("H-05. Diferencias centrales concuerdan para LN, Pre-LN y Post-LN; cancela en el subespacio centrado.")
