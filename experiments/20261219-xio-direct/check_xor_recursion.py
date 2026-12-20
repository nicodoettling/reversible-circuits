"""Finite algebra checks for Q48-Q50. No PRGs, issuers or security tests."""

import json
from itertools import combinations, product
from math import comb


def field_product(x, y):
    result = 0
    while y:
        if y & 1:
            result ^= x
        y >>= 1
        x <<= 1
        if x & 16:
            x ^= 0b10011  # X^4+X+1
    return result


MUL = [[field_product(x, y) for y in range(16)] for x in range(16)]
P = 15


def field_checks():
    for x in range(1, 16):
        assert len(set(MUL[x])) == 16
    powers = [1] * 16
    for degree in range(15):
        total = 0
        for x in range(1, 16):
            total ^= powers[x]
            powers[x] = MUL[powers[x]][x]
        assert total == (degree == 0)
    pairs = 0
    for x, y in combinations(range(1, 16), 2):
        for c in range(16):
            values = {(c ^ MUL[a][x] ^ MUL[b][MUL[x][x]],
                       c ^ MUL[a][y] ^ MUL[b][MUL[y][y]])
                      for a, b in product(range(16), repeat=2)}
            assert len(values) == 256
            pairs += 1
    return dict(power_sums=15, interpolation_pairs=pairs)


def graph_checks():
    vertices = set(range(P))
    edges = {(x, y) for x, y in combinations(vertices, 2)
             if (x // 3 - y // 3) % 5 in (1, 4)}
    neighbors = {x: {y for y in vertices if tuple(sorted((x, y))) in edges}
                 for x in vertices}
    assert all(len(v) == 6 for v in neighbors.values())
    small = 0
    for size in range(3):
        for deleted in combinations(vertices, size):
            remaining = vertices.difference(deleted)
            seen = {min(remaining)}
            while True:
                more = remaining.intersection(set.union(*(neighbors[v] for v in seen)))
                if not more - seen:
                    break
                seen |= more
            assert seen == remaining
            # The edge incidence columns must span exactly the even words.
            space = {0}
            for a, b in edges:
                if a in remaining and b in remaining:
                    col = (1 << a) ^ (1 << b)
                    space |= {s ^ col for s in space}
            assert len(space) == 1 << (len(remaining) - 1)
            assert all(s.bit_count() % 2 == 0 for s in space)
            small += 1
    triples = 0
    for triple in combinations(vertices, 3):
        assert any(e not in edges for e in combinations(triple, 2))
        triples += 1
    return dict(vertices=P, edges=len(edges), deletions=small, triples=triples)


def expansions():
    # Coefficients in a formal basis with one choice of R or S per vertex.
    weights = [0] * (1 << P)
    terms = 0
    for size in range(4):
        for diff in combinations(range(P), size):
            rest = range(diff[-1] + 1, P) if size == 3 else ()
            for positive in range(1 << size):
                mask = sum(1 << i for i in rest)
                mask += sum(1 << v for j, v in enumerate(diff) if positive >> j & 1)
                weights[mask] += (-1)**(size - positive.bit_count())
                terms += 1
    assert weights[-1] == 1 and not any(weights[:-1])
    assert terms == sum(comb(P, s) * 2**s for s in range(4))
    return dict(basis_terms=len(weights), signed_terms=terms)


def cube_checks():
    cases = 0
    for d in (1, 2, 3, 4):
        m = d + 1
        for c, linear in product((0, 1), range(1 << m)):
            # One affine bit times every monomial of degree at most d-1.
            for f in range(1 << m):
                if f.bit_count() >= d:
                    continue
                total = 0
                for a in range(1, 1 << m):
                    if (a & f) == f:
                        total ^= c ^ ((a & linear).bit_count() & 1)
                assert total == (c if f == 0 else 0)
                cases += 1
    return dict(binary_cases=cases)


def charges():
    layers = 0
    for m in (4, 8, 12, 16):
        parties = (1 << m) - 1
        assert parties % 5 == 0
        low = 1 + 2 * parties + 4 * comb(parties, 2)
        assert 2 * parties + 2 * (parties - 1) * low < 128 * (parties + 1)**3
        assert 32 * comb(parties, 3) < 128 * (parties + 1)**3
        for n in (128, 256, 511, 512, 1024, 2048):
            for c in range(1, 65):
                top = ((c + 4) * n - 1).bit_length()
                assert top <= 2 * (n + 1).bit_length()
                assert sum(2**j for j in range(1, top + 1)) < 4 * (c + 4) * n
                layers += 1
    return dict(size_cases=layers)


if __name__ == "__main__":
    print(json.dumps({**field_checks(), **graph_checks(), **expansions(),
                      **cube_checks(), **charges()}, indent=2, sort_keys=True))
