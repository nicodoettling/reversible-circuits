"""Exact four-wire tests of relative-track synthesis, not security tests."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from json import dumps

from check_anchor_checksum import step
from check_row_curves import FIELD, at

LETTERS = list(product(range(2), repeat=2))
GATES = [(2, (0, 1)), (3, (1, 2)), (2, (0, 1))]
X = range(16)
WORDS = list(product(LETTERS, repeat=len(GATES)))
PAIRS = [(1, 4), (2, 8), (3, 5), (9, 15), (0, 0), (6, 14)]
TARGET = ((1, 0), (0, 1), (0, 1))


def bit(x, j):
    return (x >> j) & 1


def trace(b, x):
    flip, states = [], []
    for g, uv in zip(GATES, b):
        states.append(x)
        y = step(x, g, uv)
        flip.append(int(x != y))
        x = y
    return tuple(flip), states, x


def xor(f, g):
    return tuple(a ^ b for a, b in zip(f, g))


T = {(b, x): trace(b, x) for b in WORDS for x in X}
P = [T[TARGET, x][2] for x in X]
TRUE = [b for b in WORDS if [T[b, x][2] for x in X] == P]


def w(b, e):
    x, y = e
    return xor(T[b, x][0], T[b, y][0])


def solve(obs):
    # No witness, only the independent pairs and proposed changes.
    live = {(): F(1)}
    diff = [x ^ y for (x, y), _ in obs]
    deficit = 0
    for i, (j, (a, c)) in enumerate(GATES):
        rows = [(bit(r, c), bit(r, a)) for r in diff]
        deficit += 2 - min(2, len(set(rows) - {(0, 0)}))
        nxt = {}
        for prefix, mass in live.items():
            allowed = set(LETTERS)
            for ((x, _), changes), (p, q) in zip(obs, rows):
                for g, uv in zip(GATES, prefix):
                    x = step(x, g, uv)
                rhs = changes[i] ^ (p*q) ^ (p*bit(x, a)) ^ (q*bit(x, c))
                allowed &= {(u, v) for u, v in LETTERS if (p*u ^ q*v) == rhs}
            for uv in allowed:
                nxt[prefix + (uv,)] = mass / len(allowed)
        live = nxt
        for k, (_, changes) in enumerate(obs):
            diff[k] ^= changes[i] << j
    direct = {b for b in WORDS if all(w(b, e) == z for e, z in obs)}
    assert set(live) == direct
    assert all(v == F(1, 2**deficit) for v in live.values())
    return deficit, sum((live.get(b, 0) for b in TRUE), F(0))


def probability():
    # Test ambiguous direct lists from profiles of individual pairs.
    offers = {}
    for e in PAIRS:
        x, y = e
        counts = Counter(w(b, e) for b in WORDS
                         if T[b, x][2] == P[x] and T[b, y][2] == P[y])
        # Include deliberate abstention on each pair.
        for z, count in counts.items():
            offers[e, z] = F(count, (1 + sum(counts.values())) * len(PAIRS))
    direct, via, disjoint = F(0), F(0), 0
    for f, g in product(offers, repeat=2):
        deficit, mass = solve([f, g])
        direct += offers[f] * offers[g] * mass
        if not deficit and mass and not set(f[0]) & set(g[0]):
            disjoint += 1
    for b in TRUE:
        wb = sum(offers[e, w(b, e)] for e in PAIRS)
        nu = {e: offers[e, w(b, e)] / wb for e in PAIRS}
        mean = F(0)
        for e, f in product(PAIRS, repeat=2):
            deficit = 0
            for i, (_, (a, c)) in enumerate(GATES):
                rows = set()
                for x, y in (e, f):
                    r = T[b, x][1][i] ^ T[b, y][1][i]
                    rows.add((bit(r, c), bit(r, a)))
                deficit += 2 - min(2, len(rows - {(0, 0)}))
            mean += nu[e] * nu[f] / (2**deficit)
        via += wb**2 * mean
    assert direct == via and direct > 0 and disjoint > 0 and len(TRUE) > 1
    return dict(solutions=len(TRUE), proposals=len(offers), checks=len(offers)**2,
                disjoint_full_rank=disjoint, probability=str(direct))


def moments():
    # Build the endpoint-only signed bank, grouping duplicate masks exactly.
    masks = Counter(tuple((at(tuple(int(i == k) for i in range(len(GATES))), t)
                           & a).bit_count() % 2 for k in range(len(GATES)))
                    for t, a in product(FIELD, repeat=2))

    def char(b, x, mask):
        return (-1)**sum(v*z for v, z in zip(T[b, x][0], mask))

    h = {}
    for mask in masks:
        for x in X:
            vote = sum(char(b, x, mask) for b in WORDS if T[b, x][2] == P[x])
            h[mask, x] = ((vote > 0) - (vote < 0)) * char(TARGET, x, mask)
    weights = {(x, y): sum(count*h[m, x]*h[m, y] for m, count in masks.items())**2
               for x, y in product(X, repeat=2)}

    def moment(sign):
        return sum(masks[m] * masks[k]
                   * sum(sign[x] * h[m, x] * h[k, x] for x in X)**2
                   for m, k in product(masks, repeat=2))

    total = sum(weights.values())
    assert total == moment([1]*len(X))
    frac = []
    for i, (_, (a, c)) in enumerate(GATES):
        for u, v in LETTERS[1:]:
            sign = [(-1)**(u*bit(T[TARGET, x][1][i], c)
                           ^ v*bit(T[TARGET, x][1][i], a)) for x in X]
            cross = sum(weight for (x, y), weight in weights.items() if sign[x] != sign[y])
            assert 2*cross == total - moment(sign)
            frac.append(F(cross, total))
    return dict(masks=sum(masks.values()), cuts=len(frac), least=str(min(frac)),
                mean_square=str(F(total, (len(X)*sum(masks.values()))**2)))


if __name__ == "__main__":
    print(dumps(dict(branches=probability(), moments=moments()), sort_keys=True, indent=2))
