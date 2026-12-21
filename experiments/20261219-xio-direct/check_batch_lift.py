"""Exact checks for Q207: grid atoms, batch moments and cancellation."""
from fractions import Fraction as F
from itertools import product
from json import dumps
from math import isqrt

from check_corrected_tests import (
    dot, extend, mul, norm, panel_data, residual, subtract, zero_space,
)


def scale(t, x):
    return [t * a for a in x]


def average(law):
    return [sum(p * x[i] for p, x in law) for i in range(len(law[0][1]))]


def grid(row, q):
    floors = [int(q * x // 1) for x in row]
    fracs = [q * x - b for x, b in zip(row, floors)]
    cuts = sorted({F(0), F(1), *fracs})
    law = [(hi-lo, [F(b + int(lo < r), q) for b, r in zip(floors, fracs)])
           for lo, hi in zip(cuts, cuts[1:])]
    assert all(max(map(abs, v)) <= 1 for _, v in law)
    assert average(law) == row
    return law


def forms(y, law, delta):
    cost = delta * norm(y)

    def form(x):
        return dot(y, x)**2 - cost * norm(x)

    mean = average(law)
    diagonal = sum(p * form(x) for p, x in law)
    d = sum(p * norm(x) for p, x in law)
    var = sum(p * dot(y, x)**2 for p, x in law) - dot(y, mean)**2
    assert diagonal == form(mean) + var - cost * (d - norm(mean))
    return mean, form, diagonal, d


def path_check(witness, use_pairs):
    paths = list(product(range(6), repeat=2))
    one = [F(1)] * len(paths)
    scores, zeroes = panel_data(paths, witness)
    if not use_pairs:
        zeroes = zeroes[-1:]
    old = zero_space([one], zeroes, scores, 2)
    y = residual(one, old)

    def transform(x):
        return residual(subtract(x, mul(x, scores)), old)

    # Matrix-product bond = first letter. The first core is already on-grid.
    rows = []
    for i in range(6):
        row = y[6*i:6*(i+1)]
        if not norm(row):
            continue
        v = (1 << 64) * norm(row)
        s = F(1 + isqrt(v.numerator // v.denominator), 1 << 32)
        assert norm(row) <= s*s <= F(9, 4) * norm(row)
        for mass, rounded in grid(scale(1/s, row), 16):
            atom = [rounded[b] if i == a else 0 for a, b in paths]
            rows.append((s * mass, atom))
    z = sum(p for p, _ in rows)
    law = [(p/z, scale(z, g)) for p, g in rows]
    assert average(law) == y
    pushed = [(p, transform(g)) for p, g in law]
    mean, form, diagonal, d = forms(y, pushed, F(1, 8))
    assert mean == transform(y)
    assert 2*sum(p*q*form(scale(F(1, 2), subtract(x, a, -1)))
                 for p, x in pushed for q, a in pushed) == form(mean) + diagonal
    assert d <= 4 * (F(3, 2)**4) * z*z
    assert (d == 0) == use_pairs
    return dict(witness=witness, use_pairs=use_pairs, exact=scores.count(1), atoms=len(rows),
                paths=len(paths), moment_ratio=float(d/norm(y)),
                squared_mean_ratio=float(norm(mean)/norm(y)))


def cancellation():
    # Three ordinary score classes split into two equal duplicates each.
    # First three coordinates are sums, last three differences, all isometric.
    # Restrict the old zero generator to 1-S and powers, as allowed by Q206.
    c = 256
    s = [F(-1, 4), F(0), F(1, 4)]
    scores = s + [F(1)] + s
    one = [c, c, c, 1, 0, 0, 0]
    zeroes = [[1-x for x in scores]]
    old = zero_space([one], zeroes, scores, 2)
    y = residual(one, old)
    assert y[3] == 1 and norm(mul(scores, y)) < F(1, 16) * norm(y)
    delta = F(1, 8)
    noise = [0, 0, 0, 0, 64, 64, 64]
    atoms = [subtract(y, noise, t) for t in (1, -1)]

    def gain(gs):
        basis = zero_space(gs, zeroes, scores, 2, old)
        new = residual(one, basis)
        assert new[3] == 1
        return 1 - norm(new) / norm(y)

    single = [gain([g]) for g in atoms]
    assert max(single) < delta
    vectors = [residual(mul(zeroes[0], a), old) for a in atoms]
    law = [(F(1, 2), x) for x in vectors]
    mean, form, diagonal, d = forms(y, law, delta)
    assert diagonal < 0 < form(mean)

    # With L independent draws, fix the two-way choices via conditional surplus.
    size = 1
    while (size-1)*form(mean) + diagonal <= 0:
        size *= 2
    sufficient = 1
    while d > 2 * sufficient * norm(y):
        sufficient *= 2
    assert 1 < size <= sufficient
    assert (sufficient-1)*form(mean) + diagonal > 0
    chosen = []
    partial = [0] * len(y)
    variance = diagonal - form(mean)

    def future(total, remaining):
        return form(subtract(total, mean, -remaining)) + remaining * variance

    assert future(partial, size) > 0
    for remaining in reversed(range(size)):
        options = [subtract(partial, v, -1) for v in vectors]
        values = [future(x, remaining) for x in options]
        assert sum(values) == 2 * future(partial, remaining+1)
        i = int(values[1] > values[0])
        partial = options[i]
        chosen.append(i)
    assert form(partial) > 0
    joint = gain([atoms[i] for i in sorted(set(chosen))])
    assert joint >= dot(y, partial)**2 / (norm(y) * norm(partial)) > delta
    # Common-seed companions give the same pass with just two atoms.
    assert subtract(vectors[0], vectors[1], -1) == scale(2, mean)
    return dict(records=3*c*c+1, threshold=str(delta), single=list(map(str, single)),
                joint=str(joint), independent_batch=size, sufficient=sufficient,
                counts=[chosen.count(i)
                for i in (0, 1)], paired_batch=2, moment_ratio=str(d/norm(y)))


if __name__ == "__main__":
    print(dumps(dict(paths=[path_check(w, pairs) for w in ((3, 5), (4, 3))
                            for pairs in (False, True)],
                     cancellation=cancellation()), indent=2, sort_keys=True))
