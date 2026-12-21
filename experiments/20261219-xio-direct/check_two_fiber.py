"""Exact dependent rounding, random pairing and two-class identities (Q205)."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from json import dumps
from math import prod


def rounding(p):
    stack = [(p, F(1))]
    dist = Counter()
    while stack:
        state, prob = stack.pop()
        fractional = [i for i, t in enumerate(state) if t not in (0, 1)]
        if not fractional:
            dist[tuple(i for i, t in enumerate(state) if t)] += prob
            continue
        i, j = fractional[:2]
        up = min(1 - state[i], state[j])
        down = min(state[i], 1 - state[j])
        for move, weight in [(up, down), (-down, up)]:
            nxt = list(state)
            nxt[i] += move
            nxt[j] -= move
            stack.append((nxt, prob * weight / (up + down)))
    return dist


def check_rounding():
    cases = 0
    sizes = []
    for p in [(F(2, 3),) * 6,
              tuple(F(t, 12) for t in (12, 11, 9, 8, 6, 2, 0)),
              tuple(F(t, 12) for t in (10, 9, 9, 9, 8, 3))]:
        dist = rounding(p)
        assert sum(dist.values()) == 1
        assert all(len(s) == sum(p) == 4 for s in dist)
        assert all(sum(pr for s, pr in dist.items() if i in s) == x
                   for i, x in enumerate(p))
        sizes.append(len(dist))
        for selected in product((0, 1), repeat=len(p)):
            for rate in (F(1, 3), F(2, 3), F(1), F(3, 2), F(3)):
                lhs = sum(pr * rate ** sum(selected[i] for i in s)
                          for s, pr in dist.items())
                rhs = prod(1 + x * (rate - 1) for i, x in enumerate(p) if selected[i])
                assert lhs <= rhs
                cases += 1
    return dict(moment_tests=cases, support_sizes=sizes)


def check_pairing(j):
    def row(k):
        return (1,) * k + (-1,) * (j-k)

    orderings = list(permutations(range(j)))
    correction = 0
    opposite = 0
    for k in range(j+1):
        a = row(k)
        mean = F(sum(a), j)
        within = sum(sum(a[t[i]] * a[t[i+1]] for i in range(0, j, 2))
                     for t in orderings)
        assert F(2*within, j*len(orderings)) == (j*mean**2 - 1)/(j-1)
        correction += 1
        for ell in range(j+1):
            b = row(ell)
            other = F(sum(b), j)
            cross = sum(sum(a[i] * b[t[i]] for i in range(j)) for t in orderings)
            assert F(cross, j*len(orderings)) == mean * other
            variance = (mean**2 + other**2)/2 - ((mean+other)/2)**2
            assert variance == ((mean-other)/2)**2 >= -mean*other
            opposite += 1
    return dict(points=j, permutations=len(orderings), within=correction, cross=opposite)


if __name__ == "__main__":
    print(dumps(dict(rounding=check_rounding(), pairing=[check_pairing(j) for j in (2, 4, 6)]),
                sort_keys=True, indent=2))
