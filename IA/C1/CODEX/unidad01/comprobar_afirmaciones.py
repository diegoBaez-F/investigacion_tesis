"""Controles exactos de los ejemplos construidos en la unidad 01 de C1."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def weighted_mean(values, weights):
    return Fraction(sum(x * w for x, w in zip(values, weights)), sum(weights))


def projected_law(law, axes):
    marginal = Counter()
    for point, mass in law.items():
        marginal[tuple(point[i] for i in axes)] += mass
    return dict(marginal)


def history_atoms(information):
    cells = {}
    for world, history in information.items():
        cells.setdefault(history, set()).add(world)
    return set(map(frozenset, cells.values()))


def main():
    masses = (10, 20)
    ideal = masses[0]
    selection_high = sum(m * w for m, w in zip(masses, (Fraction(4, 5), Fraction(1, 5))))
    selection_low = sum(m * w for m, w in zip(masses, (Fraction(1, 2), Fraction(1, 10))))
    assert selection_low == 7 < ideal == 10 < selection_high == 12
    print('C1-U01-01 | Con la misma masa ideal 10, las selecciones producen 7 y 12.')

    values = (10, 30)
    time_mean = weighted_mean(values, (1, 1))
    volume_mean = weighted_mean(values, (1, 3))
    unequal_duration = weighted_mean(values, (1, 2))
    assert time_mean == 20 and volume_mean == 25 and unequal_duration == Fraction(70, 3)
    assert weighted_mean((0, 40), (1, 1)) == weighted_mean((20, 20), (1, 1))
    print('C1-U01-02 | Media temporal 20; ponderada por caudal 25; perfiles distintos con igual agregado.')
    print('C1-U01-03 | En bloques de duraciones 1 y 2, el promedio total es 70/3.')

    independent = {point: Fraction(1, 4) for point in product((0, 1), repeat=2)}
    identical = {(0, 0): Fraction(1, 2), (1, 1): Fraction(1, 2)}
    assert projected_law(independent, (0,)) == projected_law(identical, (0,))
    assert projected_law(independent, (1,)) == projected_law(identical, (1,))
    assert independent[(0, 0)] == Fraction(1, 4) and identical[(0, 0)] == Fraction(1, 2)
    anticorrelated = {(0, 1): Fraction(1, 2), (1, 0): Fraction(1, 2)}
    coordinates = tuple(combinations(range(3), 2))
    assert all(projected_law(anticorrelated, (axis,)) == {(0,): Fraction(1, 2),
                                                       (1,): Fraction(1, 2)}
               for axis in range(2))
    assert not any(all(point[i] != point[j] for i, j in coordinates)
                   for point in product((0, 1), repeat=3))
    print('C1-U01-05 | Marginales idénticas con conjuntas distintas; las tres parejas anticoincidentes son incompatibles.')

    concentration = {'a': 10, 'b': 10, 'c': 30, 'd': 30}
    covariate = {'a': 0, 'b': 1, 'c': 0, 'd': 1}
    natural = {world: (concentration[world],) for world in concentration}
    prefix = {world: () for world in concentration}
    augmented = {world: (concentration[world], covariate[world]) for world in concentration}
    available_at_2 = {world: (covariate[world],) for world in concentration}
    available_at_4 = augmented
    natural_atoms = history_atoms(natural)
    assert all(any(cell <= prior for prior in history_atoms(prefix)) for cell in natural_atoms)
    assert all(any(cell <= prior for prior in natural_atoms) for cell in history_atoms(augmented))
    valid_event = {world for world, value in concentration.items() if value == 10}
    assert any(cell & valid_event and cell - valid_event for cell in history_atoms(available_at_2))
    assert all(cell <= valid_event or not (cell & valid_event) for cell in history_atoms(available_at_4))
    print('C1-U01-06/07 | Añadir una covariable refina la partición; la concentración al cierre es ajena a la historia disponible hasta su entrega.')


if __name__ == '__main__':
    main()
