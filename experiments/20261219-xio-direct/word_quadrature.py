"""Q190: preserve selected expectations, favor one more, retain actual paths."""

from fractions import Fraction as Q


def dependence(columns):
    """First dependent column in input order. Columns include a constant 1."""
    pivots = {}
    for key, col in columns.items():
        vec = list(col)
        coeff = {key: Q(1)}
        for j, (v, factors) in pivots.items():
            ratio = vec[j]
            if ratio:
                vec = [x-ratio*y for x, y in zip(vec, v)]
                for k, x in factors.items():
                    coeff[k] = coeff.get(k, 0) - ratio*x
        first = next((j for j, x in enumerate(vec) if x), None)
        if first is None:
            return {k: x for k, x in coeff.items() if x}
        pivot = vec[first]
        pivots[first] = ([Q(x, pivot) for x in vec],
                         {k: Q(x, pivot) for k, x in coeff.items()})
    return None


def reduce_support(weights, columns, values):
    """Move along affine dependences until the remaining columns are independent."""
    while (direction := dependence(columns)) is not None:
        if sum(v*values[k] for k, v in direction.items()) < 0:
            direction = {k: -v for k, v in direction.items()}
        step = min(-weights[k]/v for k, v in direction.items() if v < 0)
        for k, v in direction.items():
            weights[k] += step*v
            assert weights[k] >= 0
            if not weights[k]:
                del weights[k], columns[k], values[k]


def sparse_paths(h, degree, joints):
    """joints(prefix): unnormalized mass, feature sums and objective sum."""
    total, features, objective = joints(())
    assert total > 0
    current = {(): Q(1)}
    masses = {(): total}
    for _ in range(h):
        weights, columns, values = {}, {}, {}
        next_masses = {}
        for prefix, weight in current.items():
            for i in range(degree):
                child = prefix+(i,)
                mass, coord, value = joints(child)
                assert mass >= 0
                if not mass:
                    continue
                weights[child] = weight*Q(mass, masses[prefix])
                columns[child] = [1] + [Q(x, mass) for x in coord]
                values[child] = Q(value, mass)
                next_masses[child] = mass
                # Exactly the same conditional means are used later in this layer.
                reduce_support(weights, columns, values)
        assert sum(weights.values()) == 1
        assert len(weights) <= len(features)+1
        assert sum(x*values[k] for k, x in weights.items()) >= Q(objective, total)
        current, masses = weights, next_masses
    return current
