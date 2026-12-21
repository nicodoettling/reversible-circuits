"""Q141, exact finite checks of gated prefix expansions and signed voting."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, permutations
from math import comb, gcd
import json


def step(x, q):
    return tuple(q[y] for y in x)


def matrix(p):
    return tuple(tuple(F(i == j) for j in range(len(p))) for i in p)


def row_product(a, b):
    return tuple(tuple(sum(u*v for u, v in zip(row, col)) for col in zip(*b))
                 for row in a)


def add(a, b, weight=1):
    return tuple(tuple(u + weight*v for u, v in zip(x, y)) for x, y in zip(a, b))


def expansion(words, n):
    # Uniform law on an explicit list; words are in chronological order.
    size = 1 << n
    ident = tuple(range(size))
    one = matrix(ident)
    zero = tuple((F(0),) * size for _ in range(size))
    t = len(words[0])
    products = []
    for w in words:
        cur = [ident]
        for g in w:
            cur.append(step(cur[-1], g))
        products.append(cur)

    @lru_cache(None)
    def exact(i, pool):
        m = zero
        for a in pool:
            m = add(m, matrix(products[a][i]), F(1, len(pool)))
        return m

    @lru_cache(None)
    def visit(i, pool, depth):
        parts = []
        means = []
        for j in range(i):
            blocks = {}
            for a in pool:
                blocks.setdefault(words[a][j], []).append(a)
            parts.append({g: tuple(ids) for g, ids in blocks.items()})
            m = zero
            for g, ids in blocks.items():
                m = add(m, matrix(g), F(len(ids), len(pool)))
            means.append(m)
        suffix = [one] * (i + 1)
        for j in reversed(range(i)):
            suffix[j] = row_product(means[j], suffix[j + 1])
        approx = suffix[0]
        mass = F(1)
        residual = add(exact(i, pool), approx, -1) if not depth else zero
        if depth:
            for j in range(1, i):
                for g, ids in parts[j].items():
                    p = F(len(ids), len(pool))
                    child, charge, error = visit(j, ids, depth - 1)
                    tail = row_product(add(matrix(g), means[j], -1), suffix[j + 1])
                    approx = add(approx, row_product(child, tail), p)
                    residual = add(residual, row_product(error, tail), p)
                    mass += 2 * p * charge
        assert add(approx, residual) == exact(i, pool)
        assert mass == sum(2**j * comb(max(0, i-1), j) for j in range(depth+1))
        return approx, mass, residual

    all_ids = tuple(range(len(words)))
    values = [visit(t, all_ids, d) for d in range(t)]
    assert values[-1][0] == exact(t, all_ids)
    return values, visit.cache_info().currsize


def correlated():
    # The last bit of the program is determined by all earlier coin flips.
    rows = []
    for t in range(2, 8):
        gates = ((0, 1), (1, 0))
        words = [tuple(gates[i] for i in v) for v in product(range(2), repeat=t)
                 if sum(v) % 2 == 1]
        vals, checks = expansion(words, 1)
        assert all(m[0][1] == F(1, 2) for m, _, _ in vals[:-1])
        assert vals[-1][0] == matrix(gates[1])
        rows.append(dict(length=t, subproblems=checks, exact_depth=t-1,
                         unpruned_mass=int(vals[-1][1])))
    return rows


def anchored():
    n = 3
    target = tuple(((i << 1) & 7) + (i >> 2) for i in range(8))
    # A conditional permutation followed by its compensating suffix.
    words = []
    for mask in range(8):
        g = tuple(i ^ mask for i in range(8))
        words.append((g, step(g, target)))
    vals, _ = expansion(words, n)
    assert all(v == F(1, 8) for row in vals[0][0] for v in row)
    assert vals[1][0] == matrix(target)
    return dict(independent_entry="1/8", conditional_depth=1, mass=int(vals[1][1]))


def signs(x, y):
    return 1 if x == y else -1


def signed_rounding():
    n = 3
    target = tuple(((i << 1) & 7) + (i >> 2) for i in range(8))
    def both(p):
        return p, tuple(p.index(i) for i in range(8))

    # Neither half-gate nor both gates followed by the target is the target itself.
    paths = [(1 if c < 3 else -1, tuple(target[x ^ ((c >> (x >> 2)) & 1)]
                                           for x in range(8))) for c in (1, 2, 3)]
    m = add(add(matrix(paths[0][1]), matrix(paths[1][1])), matrix(paths[2][1]), -1)
    assert m == matrix(target)
    assert all(w != target for _, w in paths)
    assert all(sum(w[x] == target[x] for _, w in paths) == 1 for x in range(8))
    labels = [(d, x, j) for d in range(2) for x in range(8) for j in range(n)]
    def bits(p):
        a = both(p)
        return [(a[d][x] >> j) & 1 for d, x, j in labels]
    rows = [[s * signs(u, v) for u, v in zip(bits(p), bits(target))] for s, p in paths]
    weights, scores = [1] * len(labels), [0] * len(labels)
    chosen = Counter()
    # lambda=1/6, common denominators suppressed.
    for _ in range(200):
        gains = [sum(w*a for w, a in zip(weights, r)) for r in rows]
        j = max(range(3), key=gains.__getitem__)
        assert 3 * gains[j] >= sum(weights)
        chosen[j] += 1
        weights = [w * (6 - a) for w, a in zip(weights, rows[j])]
        scores = [v + a for v, a in zip(scores, rows[j])]
    assert min(scores) > 0
    return dict(bit_tests=len(labels), uses=[chosen[i] for i in range(3)],
                minimum_signed_gap=min(scores))


def crt():
    # Combine the small residues before testing the sign of a count.
    total = 0
    for b in range(1, 12):
        powers = []
        for p in range(2, 2*b + 5):
            if all(p % q for q in range(2, p)):
                u = p
                while u*p <= 2*b + 4:
                    u *= p
                powers.append(u)
        k = 1
        for u in powers:
            assert gcd(k, u) == 1
            k *= u
        assert k > 2**(b + 1)
        for s in range(-2**b + 1, 2**b):
            h = sum((s % u) * pow(k//u, -1, u) * (k//u) for u in powers)
            assert h < sum(powers) * k
            assert (0 < 2*(h % k) < k) == (s > 0)
            total += 1
    return total


def varied():
    # A finite collection of noncommuting examples, including nonuniform marginals.
    maps = list(permutations(range(4)))
    count = 0
    for i in range(12):
        words = [tuple(maps[(3*i + (j+1)*v + j*j) % len(maps)] for j in range(4))
                 for v in (0, 1, 2, 2, 4)]
        _, checks = expansion(words, 2)
        count += checks
    return count


if __name__ == "__main__":
    print(json.dumps(dict(parity=correlated(), translations=anchored(),
                          signed=signed_rounding(), residue_cases=crt(),
                          noncommuting_subproblems=varied()), indent=2))
