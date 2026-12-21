"""Exact local components and parabolic weights used in Q218."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json


def mul(left, right):
    return tuple(left[x] for x in right)


def component(n):
    npts = 1 << n
    one = tuple(range(npts))
    small = {one}
    for wire in range(n):
        others = [j for j in range(n) if j != wire]
        for k in range(3):
            for controls in combinations(others, k):
                mask = sum(1 << j for j in controls)
                small.add(tuple(x ^ (1 << wire) if x & mask == mask else x for x in one))
    marker = (1, 0, 2, 4, 3, 5, 6, 7)
    for level in range(n-2):
        for label in range(1 << level):
            small.add(tuple((x & ~7) | marker[x & 7] if x >> (n-level) == label else x
                            for x in one))
    gate = tuple(x ^ 8 if x & 1 else x for x in one)
    tag = tuple((x & ~7) | marker[x & 7] if x < 16 else x for x in one)
    total = mul(gate, tag)

    def supports(p):
        return [i for i in one if p[i] != i]

    def letter(p):
        if p in small:
            return True
        support = supports(p)
        return len(support) == 4 and all(p[p[i]] == i for i in support)

    cache = {}

    def pairs(p):
        if p in cache:
            return cache[p]
        answers = set()
        for x in small:
            y = mul(x, p)
            if letter(y):
                answers.add((x, y))
            z = mul(p, x)
            if letter(z):
                answers.add((z, x))
        # Two double swaps cover at most eight points. On exactly eight
        # points their four disjoint edges must be the cycles of p.
        moved = supports(p)
        assert len(moved) >= 8
        if len(moved) == 8 and all(p[p[i]] == i for i in moved):
            edges = [(i, p[i]) for i in moved if i < p[i]]
            for subset in combinations(edges, 2):
                first = list(one)
                for i, j in subset:
                    first[i], first[j] = j, i
                x = tuple(first)
                answers.add((x, mul(x, p)))
        cache[p] = answers
        return answers

    stack = [(gate, tag, one)]
    seen = set()
    while stack:
        a, b, c = stack.pop()
        if (a, b, c) in seen:
            continue
        seen.add((a, b, c))
        assert mul(a, mul(b, c)) == total
        stack.extend((x, y, c) for x, y in pairs(mul(a, b)))
        stack.extend((a, x, y) for x, y in pairs(mul(b, c)))

    left = Counter(a for a, b, c in seen)
    right = Counter(c for a, b, c in seen)
    assert sorted(left.values()) == [1]+[2]*6+[10]
    assert sorted(right.values()) == [1]*3+[2]*7+[6]
    assert left[gate] == 10 and right[gate] == 6 and left[one] == 1
    # Row-stochastic two-step incidence walk, lumped by first symbol type.
    def kind(x):
        return 0 if x == gate else 1 if x != one else 2

    compressed = {}
    for a in left:
        row = tuple(sum(Fraction(1, left[a] * right[c])
                        for x, _, c in seen if x == a
                        for z, _, d in seen if d == c and kind(z) == j)
                    for j in range(3))
        assert row == compressed.setdefault(kind(a), row)
    matrix = [compressed[j] for j in range(3)]
    assert matrix == [(Fraction(13, 20), Fraction(3, 10), Fraction(1, 20)),
                      (Fraction(1, 4), Fraction(3, 4), 0),
                      (Fraction(1, 2), 0, Fraction(1, 2))]
    # Each nonhub, nonblank first letter returns to itself via exactly
    # one private right label of degree two; all share the other hub.
    for a in left:
        if kind(a) == 1:
            targets = [c for x, _, c in seen if x == a]
            assert gate in targets
            for c in targets:
                if c != gate:
                    assert {x for x, _, d in seen if d == c} == {gate, a}
    return dict(n=n, words=len(seen), left=len(left), right=len(right),
                adjacent_products=len(cache))


def parabolic(edges, b):
    # All centers are doubled; the p and u below are four times the
    # coefficients in the proof. Only increasingly distant pairs commute.
    c = [j * (b + 1 - j) for j in range(1, b + 1)]
    a = sum(x*y for x, y in zip(c, c[1:]))
    v = sum(x*y*(2*j-b)**2 for j, (x, y) in enumerate(zip(c, c[1:]), 1))
    radius = 4 * a * (b+edges)**2
    u = [a*(4*radius - (2*i-edges-1)**2 + 1) - v for i in range(1, edges+1)]
    diag = [0]*edges
    cross = Counter()
    for s in range(1-b, edges):
        p = 4*radius - (2*s+b-edges)**2
        assert p > 0
        block = [(s+h, val) for h, val in enumerate(c) if 0 <= s+h < edges]
        for i, x in block:
            diag[i] += p*x*(x-1)
        for (i, x), (j, y) in combinations(block, 2):
            cross[i, j] += 2*p*x*y
    for i, x in enumerate(u):
        assert 0 < x <= 4*a*(radius+1) and x-diag[i] == 2*a
        for j in range(i+1, edges):
            assert (x + u[j] == cross[i, j]) if j == i+1 else (x + u[j] > cross[i, j])


if __name__ == "__main__":
    data = [component(n) for n in (6, 7, 8, 9)]
    sizes = [(edges, b) for edges in range(2, 42) for b in range(2, 15)]
    for args in sizes:
        parabolic(*args)
    print(json.dumps(dict(components=data, coefficient_cases=len(sizes)), indent=2))
