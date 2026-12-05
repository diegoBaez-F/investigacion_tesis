from fractions import Fraction as F
from itertools import product

signs = (-1, 1)


def average(values):
    values = list(values)
    return F(sum(values), len(values))


def variance(values):
    values = list(values)
    center = average(values)
    return average((v - center) ** 2 for v in values)


def risk(rows, forecast):
    return average((y - forecast(x, z)) ** 2 for x, z, y in rows)


rows = [(x, z, x + z + e) for x, z, e in product(signs, repeat=3)]
base = risk(rows, lambda x, z: x)
extended = risk(rows, lambda x, z: x + z)
gap = average(z**2 for _, z, _ in rows)
assert (base, extended, gap) == (2, 1, 1) and base - extended == gap
print("Información anidada: riesgos 2 y 1, norma del incremento al cuadrado 1")

# M=X es medible. La corrección esperada de E=Y-M es X.
for m in signs:
    assert average(2*m + e - m for e in signs) == m
    assert m + average(2*m + e - m for e in signs) == 2*m
# Con información trivial y M no observable, E[Y-M]=0 y Y=0.
assert average(-m for m in signs) == 0
assert variance(signs) == 1
print("Corrección residual: identidad con M medible; contraejemplo con M no medible")

# Caso j emitido en 9, verificado en 11, recibido en 12.
def eligible(previous_origin, label_arrival, fit, current_origin):
    return previous_origin < current_origin and label_arrival <= fit <= current_origin


assert not eligible(9, 12, 11, 11)
assert eligible(9, 12, 12, 13)
print("Disponibilidad: blanco válido en 11, inadmisible al ajuste 11 y admisible en 12")

paired = [(s, s) for s in signs]
cov = average(x * y for x, y in paired)
assert (cov, variance(average(pair) for pair in paired)) == (1, 1)
assert variance(average(pair) for pair in product(signs, repeat=2)) == F(1, 2)
print("Varianza del promedio pareado: 1 con covarianza unitaria, 1/2 con independencia")

observed = [(y, y, y) for y in signs]
marginal = [(x, y, y) for x, y in product(signs, repeat=2)]
joint_group = [(x, x, y) for x, y in product(signs, repeat=2)]
f_x, f_z = (lambda x, z: x), (lambda x, z: z)
assert tuple(risk(observed, f) for f in (f_x, f_z)) == (0, 0)
assert tuple(risk(marginal, f) for f in (f_x, f_z)) == (2, 0)
assert tuple(risk(joint_group, f) for f in (f_x, f_z)) == (2, 2)
# La ley de X dado Z es puntual en Z. El reemplazo devuelve datos en soporte.
conditional = [(z, z, y) for _, z, y in observed]
assert tuple(risk(conditional, f) for f in (f_x, f_z)) == (0, 0)
print("Importancia en duplicados: marginal (2,0), condicional (0,0), grupal (2,2)")
