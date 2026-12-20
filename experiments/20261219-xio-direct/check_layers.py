"""Deterministic small identities for Q22, not a test of a security premise."""

import json
from itertools import combinations, permutations


def dot(x, y):
    return (x & y).bit_count() & 1


def signed(v):
    return 1-2*v


def affine_systems():
    # Simultaneous parity tests, including repeated and inconsistent ones.
    count = 0
    for i in range(32):
        for j in range(32):
            for x in range(16):
                a, b = dot(i, x+16), dot(j, x+16)
                assert 1 + signed(a) + signed(b) + signed(a ^ b) == 4*(not (a or b))
                count += 1
    return count


def coeffs(labels):
    out = list(labels)
    m = 1
    while m < len(out):
        for i in range(0, len(out), 2*m):
            for j in range(i, i+m):
                x, y = out[j], out[j+m]
                out[j], out[j+m] = x+y, x-y
        m *= 2
    return out


def vote(n, target, embedding, dimension, W, exceptions):
    N = 1 << n
    m = 8*W*exceptions
    T = 128*n*W*W
    weights = [1]*N
    votes = [0]*N
    total = N
    retired = 0
    for _ in range(T):
        while m and m*max(weights) > total:
            x = next(i for i, v in enumerate(weights) if m*v > total)
            total -= weights[x]
            weights[x] = 0
            retired += 1
        assert total > 0
        # The signed correlations with the full span, in fixed order.
        f = [0]*(1 << dimension)
        for x, z in enumerate(embedding):
            f[z] += signed(target[x])*weights[x]
        scores = coeffs(f)
        k = max(range(len(scores)), key=lambda j: abs(scores[j]))
        assert 2*W*abs(scores[k]) >= total
        neg = int(scores[k] < 0)
        for x, z in enumerate(embedding):
            prediction = dot(k, z) ^ neg
            votes[x] += prediction
            weights[x] *= 4*W + (prediction != target[x])
        total = sum(weights)
    answer = [int(2*v > T) for v in votes]
    errors = [x for x in range(N) if answer[x] != target[x]]
    assert all(not weights[x] for x in errors)
    assert retired <= m*(T+1)+1
    return answer, T, retired, errors


def triangle():
    # Two distinct consecutive controlled flips. Use published table columns
    # to form the intermediate feature and check both orientations.
    n = 5
    def raw(x):
        y = x ^ (8 if x & 3 == 3 else 0)
        return y ^ (16 if y & 12 == 12 else 0)
    forward = [raw(x) for x in range(32)]
    backward = [forward.index(x) for x in range(32)]
    rounds = 0
    checks = 0
    for side, expected in enumerate([forward, backward]):
        features = list(range(32))
        for i, j in enumerate([3, 4]):
            target = [(x >> j) & 1 for x in expected]
            column, T, retired, errors = vote(n, target, features, n+i, 2, 0)
            assert not errors and not retired
            rounds += T
            features = [z | b << (n+i) for z, b in zip(features, column)]
        for x, z in enumerate(features):
            val = x & 7 | ((z >> n) << 3)
            assert val == expected[x]
            assert [backward, forward][side][val] == x
            checks += 1
    return checks, rounds


def exceptional():
    features = list(range(64))
    target = [int(x & 3 == 3) ^ (x == 7) for x in features]
    out, T, removed, errors = vote(6, target, features, 6, 2, 1)
    assert removed >= 1
    for err in errors:
        out[err] ^= 1
    assert out == target
    return T, removed, len(errors)


def triples():
    # Enumerate the 3-cycles obtained by the commutator and all choices of
    # two independent image differences under affine coordinate changes.
    def t1(x):
        return x ^ (4 if x & 3 == 3 else 0)

    def t2(x):
        return x ^ (1 if x & 12 == 12 else 0)

    comm = [t1(t2(t1(t2(x)))) for x in range(16)]
    moved = [x for x in range(16) if x != comm[x]]
    a, b, c = moved
    assert comm[comm[comm[a]]] == a
    assert len({0, a ^ b, a ^ c, b ^ c}) == 4
    triples = {(x, x ^ u, x ^ v)
               for x in range(16) for u, v in permutations(range(1, 16), 2)}
    assert len(triples) == 16*15*14
    # Each pair of disjoint swaps can be realized with two triples.
    checks = 0
    for a, b, c, d in combinations(range(16), 4):
        left = {a: c, c: b, b: a}
        right = {a: c, c: d, d: a}
        swap = {a: b, b: a, c: d, d: c}
        for x in range(16):
            y = right.get(x, x)
            assert left.get(y, y) == swap.get(x, x)
            checks += 1
    return moved, len(triples), checks


if __name__ == "__main__":
    print(json.dumps({"systems": affine_systems(), "triangle": triangle(),
                      "exception": exceptional(), "triples": triples()}))
