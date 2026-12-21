"""Finite accounting checks for Q177. No cryptographic experiment."""

import json
from fractions import Fraction as F
from itertools import product
from math import exp, log, sqrt


def paths():
    # One head and two bonds of dimension two, no dependence on amplitudes.
    # Enumerate binary words and paths for comparison with the counting recursion.
    cases = 0
    for code in range(256):
        def step(t, w, a, b):
            if (code >> ((t + 3*a + 4*b + w) % 8)) & 1:
                return None
            return (-1)**(t+w+b), 3*w+b-a+t*b

        sums = {(0, 0): (1, 0, 0)}
        for t in range(3):
            new = {}
            dst = range(2 if t < 2 else 1)
            for (a, b), (count, s, q) in sums.items():
                for w, c, d in product((0, 1), dst, dst):
                    i, j = step(t, w, a, c), step(t, w, b, d)
                    if i is None or j is None:
                        continue
                    v = i[1]-j[1]
                    k, u, z = new.get((c, d), (0, 0, 0))
                    new[c, d] = k+count, u+s+count*v, z+q+2*s*v+count*v*v
            sums = new

        direct = []
        for word in product((0, 1), repeat=3):
            vals = []
            for a, b in product((0, 1), repeat=2):
                way = (0, a, b, 0)
                edges = [step(t, w, way[t], way[t+1]) for t, w in enumerate(word)]
                if None not in edges:
                    vals.append(sum(e[1] for e in edges))
            direct.extend(x-y for x, y in product(vals, repeat=2))
        assert sums.get((0, 0), (0, 0, 0)) == (
            len(direct), sum(direct), sum(z*z for z in direct))
        cases += 1
    # Cancelled entry: derivative zero alone need not preserve cancellation.
    weights, features = (1, -2, 1), (0, 1, 2)
    assert sum(weights) == sum(a*b for a, b in zip(weights, features)) == 0
    assert sum(a*2**b for a, b in zip(weights, features)) == 1
    assert sum((a-b)**2 for a, b in product(features, repeat=2)) > 0
    return cases


def pair():
    raw, mass = [], F(73, 4)
    for k in range(3):
        row = []
        for sign in (-1, 1):
            total = 0
            for word in product((-1, 1), repeat=2):
                amp = 2**sum(b == -sign for b in word)
                opposite = 2**sum(b == sign for b in word)
                assert amp*opposite == 4
                total += amp*amp*F(2)**(sign*sum(word[:k]))
            row.append(total)
        assert row[0] == row[1]
        raw.append(row[0])
    assert raw == [25, 20, 16] and raw[1] > mass > raw[2]
    return [str(x/mass) for x in raw]


def smoothed():
    cases = 0
    for m in (1, 2, 4):
        for k in (1, 2, 3):
            e, delta = 1/32, 2.**-k
            tau = 2.**(-m*(3+5+k))
            for r in product((0, tau/4, 1/8, 1, 2), repeat=m):
                z = [v+tau for v in r]
                mean = exp(sum(map(log, z))/m)
                old = exp(sum(map(log, r))/m) if min(r) else 0
                assert mean <= old+e*delta+1e-14
                factors = [sqrt(mean/v) for v in z]
                assert abs(sum(map(log, factors))) < 1e-12
                assert max(p*y*y for p, y in zip(r, factors)) <= mean+1e-14
                cases += 1
    return cases


if __name__ == "__main__":
    print(json.dumps({"path_patterns": paths(), "joint_ratios": pair(),
                      "smoothed_batches": smoothed()}, indent=2))
