"""Q227. Exhaustive forward binary coordinate and probability identities."""

from collections import Counter
from fractions import Fraction
from itertools import product
import json

from check_strip_interpolation import add, matrices, multiply


def eye(q):
    return tuple(tuple(int(i == j) for j in range(q)) for i in range(q))


def check(v, w, sizes):
    q = len(v)
    all_g = list(matrices(q, q))
    vi, wi = [next(x for x in all_g if multiply(x, z) == eye(q)) for z in (v, w)]
    blocks = [range(sizes[0]), range(sizes[0], sum(sizes))]
    b = [d*d for d in sizes]

    def x_of(g):
        return multiply(multiply(v, g), w)

    def g_of(x):
        return multiply(multiply(vi, x), wi)

    def fixed(x, positions):
        return tuple(tuple(int(i == j) if (i, j) in positions else a
                           for j, a in enumerate(row)) for i, row in enumerate(x))

    positions = [list(product(indices, repeat=2)) for indices in blocks]
    covers = [Counter(), Counter()]
    common = Counter()
    changes = 0
    for g in all_g:
        x = x_of(g)
        assert g_of(x) == g
        middle = g_of(fixed(x, positions[0] + positions[1]))
        common[middle] += 1
        for s in (0, 1):
            # One-list projection computed without the joint middle.
            start = list(blocks[s])
            if start:
                vs = tuple(v[i] for i in start)
                ws = tuple(tuple(row[j] for j in start) for row in w)
                c = tuple(tuple(row[i] for i in start) for row in vi)
                d = tuple(wi[j] for j in start)
                error = add(eye(len(start)), multiply(multiply(vs, g), ws))
                proj = add(g, multiply(multiply(c, error), d))
            else:
                proj = g
            now = fixed(x, positions[s])
            assert proj == g_of(now)
            covers[s][proj] += 1
            prev = proj
            for pos in positions[1-s]:
                now = fixed(now, [pos])
                nxt = g_of(now)
                diff = add(nxt, prev)
                # Binary rank at most one iff all nonzero rows coincide.
                assert len({row for row in diff if any(row)}) <= 1
                if start:
                    assert not any(map(any, multiply(vs, diff)))
                    assert not any(map(any, multiply(diff, ws)))
                changes += prev != nxt
                prev = nxt
            assert prev == middle
    assert covers[0].keys() & covers[1].keys() == common.keys()
    assert set(common.values()) == {1 << sum(b)}
    rates = []
    for s in (0, 1):
        assert set(covers[s].values()) == {1 << b[s]}
        flip = Fraction(len(common), 2*len(covers[s]))
        assert flip == Fraction(1, 2 << b[1-s])
        rates.append(flip)
    probs = [Fraction(0), Fraction(1)]
    for t in range(1, 9):
        probs = [(1-z)*rates[0] + z*(1-rates[1]) for z in probs]
        assert probs[1]-probs[0] == (1-sum(rates))**t
    return dict(q=q, sizes=sizes, counts=list(map(len, covers)), common=len(common),
                changes=changes, rates=list(map(str, rates)))


if __name__ == "__main__":
    v = ((1, 0, 1), (0, 1, 1), (1, 1, 1))
    w = ((0, 1, 1), (1, 1, 0), (0, 1, 0))
    print(json.dumps([check(v, w, dims) for dims in ((0, 0), (0, 2), (1, 1), (2, 1))],
                     indent=2))
