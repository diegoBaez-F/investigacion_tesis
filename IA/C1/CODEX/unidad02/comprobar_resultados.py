"""Controles exactos de la Unidad 02; sin volver a ejecutar los casos de Carbon."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product


def mean(samples):
    return sum(samples) / Q(len(samples))


def cov(x, y):
    return mean([a * b for a, b in zip(x, y)]) - mean(x) * mean(y)


def cov_weights(a, b, var=1):
    return sum(var * w * b.get(t, 0) for t, w in a.items())


def average_filter(m, start):
    return {j: Q(1, m) for j in range(start, start + m)}


def paired_phase_index(t):
    return t // 2


def phase_covariance(s, t):
    return int(paired_phase_index(s) == paired_phase_index(t))


def normalized_overlap(m, d, h):
    return Q(max(0, m - d * abs(h)), m)


def main():
    kappa = {0: Q(1), 1: Q(3, 5), -1: Q(3, 5)}
    a = [(-1) ** i for i in range(7)]
    quadratic = sum(ai * aj * kappa.get(i-j, 0)
                    for i, ai in enumerate(a) for j, aj in enumerate(a))
    assert quadratic == Q(-1, 5)
    print('C1-U02-03 | Cotas y paridad sin admisibilidad: forma cuadrática = -1/5 con n=7.')

    x_t, x_next = ({0:1}, {-1:1}), ({1:1}, {0:1})
    gamma1 = [[cov_weights(a, b) for b in x_t] for a in x_next]
    gamma_minus1 = [[cov_weights(a, b) for b in x_next] for a in x_t]
    gamma0 = [[cov_weights(a, b) for b in x_t] for a in x_t]
    vector = (1,-1)
    assert gamma1 == [[0,0],[1,0]] and list(map(list, zip(*gamma1))) == gamma_minus1
    assert gamma0 == [[1,0],[0,1]]
    assert sum(vector[i] * gamma1[i][j] * vector[j] for i, j in product(range(2),repeat=2)) == -1
    print(f'C1-U02-04 | Gamma(+1)={gamma1}, Gamma(-1)={gamma_minus1}; forma en (1,-1)=-1.')

    samples = [tuple(a*s for s in signs) for a in (1,2) for signs in product((-1,1), repeat=4)]
    w0 = [mean(row[:2]) for row in samples]
    w1 = [mean(row[2:]) for row in samples]
    p0 = Q(sum(abs(w) == 2 for w in w0), len(samples))
    p1 = Q(sum(abs(w) == 2 for w in w1), len(samples))
    joint = Q(sum(abs(a) == abs(b) == 2 for a, b in zip(w0,w1)), len(samples))
    assert cov(w0,w1) == 0 and p0 == p1 == Q(1,4) and joint == Q(1,8) != p0*p1
    print(f'C1-U02-05/07 | Promedios disjuntos: cov=0, probabilidad conjunta={joint}, producto={p0*p1}.')

    z = (-1,0,1)
    g0 = mean([v*v for v in z])
    g2_norm_n = Q(z[0]*z[2],3)
    g2_norm_pairs = Q(z[0]*z[2],1)
    assert g2_norm_n/g0 == Q(-1,2) and g2_norm_pairs/g0 == Q(-3,2)
    print('C1-U02-06 | En (-1,0,1), ACF muestral en h=2: -1/2 con N y -3/2 con N-h.')

    for m,d in [(5,2),(5,3),(5,5),(5,6)]:
        variance = Q(3,m)
        for h in range(-6,7):
            actual = cov_weights(average_filter(m,h*d), average_filter(m,0),var=3)
            assert actual == variance*normalized_overlap(m,d,h)
        print(f'C1-U02-07 | M={m}, d={d}: varianza={variance}, rho(1)={normalized_overlap(m,d,1)}, rho(2)={normalized_overlap(m,d,2)}.')
    # Entrada U_t = eps_t + eps_{t-1}, con varianza unitaria de eps.
    assert cov_weights({0:Q(1,2),-1:1,-2:Q(1,2)},
                       {2:Q(1,2),1:1,0:Q(1,2)}) == Q(1,4)
    assert cov_weights({0:1,-1:1},{2:1,1:1}) == 0
    print('C1-U02-07 | Con entrada dependiente, submuestreo de paso 2: cov=0; medias disjuntas de longitud 2: cov=1/4.')

    past, future = range(8), range(1,9)
    adjacent = [phase_covariance(s,t) for s,t in zip(future,past)]
    assert adjacent == [1,0]*4
    assert all(phase_covariance(s,t) == phase_covariance(s+2,t+2) for s,t in product(range(8),repeat=2))
    states = list(product((-1,1),repeat=4))
    transformed = [[(20,35)[t%2] + (2,4)[t%2]*signs[t//2] for t in range(8)] for signs in states]
    by_time = list(zip(*transformed))
    standardized = [[(v-(20,35)[i%2])/Q((2,4)[i%2]) for v in y] for i,y in enumerate(by_time)]
    assert all(mean(x)==0 and cov(x,x)==1 for x in standardized)
    assert all(cov(standardized[s],standardized[t]) == phase_covariance(s,t)
               for s,t in product(range(8),repeat=2))
    assert Counter(standardized[0]) == Counter(standardized[1])
    print(f'C1-U02-08 | Media 0 y varianza 1 tras estandarizar; covarianza adyacente por fase: {adjacent}.')


if __name__ == '__main__':
    main()
