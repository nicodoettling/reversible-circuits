"""Q201: exact local table and dense feature tests for four graph entries."""

from fractions import Fraction as Q
from itertools import combinations, product
import json

ZERO = (0, 0, 0, 0)
POOL = [ZERO] + list(product((-1, 1), repeat=4))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def add(x, y, c=1):
    return tuple(a+c*b for a, b in zip(x, y))


def project(r, theta):
    return tuple(dot(theta, col) for col in zip(*r))


def response(r, features, t):
    for i, phi in enumerate(features):
        v = project(r, phi)
        q = max(POOL, key=lambda a: dot(a, v))
        u = POOL[(7*t+3*i) % len(POOL)]
        delta = add(u, q, -1)
        assert dot(delta, v) <= 0
        yield delta


def test(dense):
    pairs = list(combinations(range(5), 2))
    symbols = list(product((0, 1), repeat=2))
    if dense:
        hidden = [(1,) + h for h in product((0, 1), repeat=4) if sum(h) == 1]
        dim = 5
    else:
        hidden = [tuple(int((x[i], x[j]) == s) for i, j in pairs for s in symbols)
                  for x in product((0, 1), repeat=5)]
        dim = len(hidden[0])
    r = [ZERO]*dim
    direct = [ZERO]*len(hidden)
    trials = 50
    for t in range(trials):
        if dense:
            v = POOL[(5*t+1) % len(POOL)]
            features = [tuple([Q(1, 2)] + [Q(sign*e, 2) for e in v])
                        for sign in (-1, 1)]
        else:
            features = [tuple(int(j == (t % len(pairs))*len(symbols) + i)
                              for j in range(dim)) for i in range(len(symbols))]
        deltas = list(response(r, features, t))
        dr = [ZERO]*dim
        for phi, delta in zip(features, deltas):
            dr = [add(row, delta, c) for row, c in zip(dr, phi)]
        assert sum(dot(row, step) for row, step in zip(r, dr)) <= 0
        r = [add(row, step) for row, step in zip(r, dr)]
        for j, theta in enumerate(hidden):
            weights = [dot(phi, theta) for phi in features]
            assert min(weights) >= 0 and sum(weights) == 1
            for prob, delta in zip(weights, deltas):
                direct[j] = add(direct[j], delta, prob)
            assert direct[j] == project(r, theta)
    sq = sum(dot(row, row) for row in r)
    assert 0 < sq <= 16*16*trials  # N=2, W=4
    return {"trials": trials, "hidden_choices": len(hidden), "dimension": dim,
            "matrix_squared_norm": str(sq), "checks": trials*len(hidden)}


if __name__ == "__main__":
    print(json.dumps({"overlapping": test(False), "dense": test(True)},
                     indent=2, sort_keys=True))
