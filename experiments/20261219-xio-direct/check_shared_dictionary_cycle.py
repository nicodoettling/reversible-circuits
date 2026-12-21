"""Forward five-cube sharing identities, layout and ring checks for Q238."""
from collections import Counter
from itertools import combinations, product
import json


def cube():
    points = range(1, 32)
    forms = [
        sum((((x & mask).bit_count() & 1) ^ c) << (x - 1) for x in points)
        for c, mask in product(range(2), range(32))
    ]
    assert len(set(forms)) == 64
    for i, j in combinations(points, 2):
        for c in range(2):
            outcomes = Counter(
                ((u >> (i-1)) & 1, (u >> (j-1)) & 1)
                for u in forms[32*c:32*(c+1)]
            )
            assert len(outcomes) == 4 and set(outcomes.values()) == {8}

    # Every product term of two matrix-vector entries expands into
    # monomials of four affine forms. Group identical pair functions.
    pairs = Counter()
    for i, j in product(range(64), repeat=2):
        bits = forms[i] & forms[j]
        constant = (i >> 5) & (j >> 5)
        assert bits.bit_count() % 2 == constant
        pairs[bits, constant] += 1
    total = 0
    for ((x, a), n), ((y, b), m) in product(pairs.items(), repeat=2):
        assert (x & y).bit_count() % 2 == a * b
        total += n * m
    assert total == 64**4
    return {"two_point_conditionals": 2 * 31 * 30 // 2,
            "affine_pair_checks": 64**2, "affine_quartet_checks": total,
            "distinct_pair_functions": len(pairs)}


def rank_schedule(n):
    # ceil(log2(log2(n+4))) using only positive integers.
    t0 = ((n + 3).bit_length() - 1).bit_length()
    k = (1 << (2*t0 + 1)) - 1
    m = (12*n - 1).bit_length()
    q = (14 + k - 1)*n
    initial = q
    low = None
    for i in range(m, 1, -1):
        cap = n if i > m // 2 else 16
        q = (q + 63) // 64 + 2 * cap
        if i - 1 == m // 2:
            low = q
    assert (q + 63)//64 == 1
    return {"n": n, "height": m, "q_top": initial, "q_midpoint": low,
            "q_before_terminal": q}


def ring():
    p = 31 * 64
    holes = ((0,), (2,), (0, 2))
    check(p, 0, 0, holes)
    count = 1
    for start, length in product(range(p), (1, 2)):
        check(p, start, length, holes)
        count += 1
    assert count == 1 + 2*p
    return {"vertices": p, "completed_sets": count}


def check(p, start, length, holes):
    exposed = {(start + i) % p for i in range(length)}
    weight = sum(sign for sign, h in zip((1, 1, -1), holes, strict=True)
                 if not exposed.intersection(h))
    assert weight == 1
    # The unexposed cyclic arc has a spanning path, even across groups.
    first = (start + length) % p
    path = [(first + i) % p for i in range(p - length)]
    assert set(path).isdisjoint(exposed) and len(set(path)) == p - length
    assert all((u + 1) % p == v for u, v in zip(path, path[1:]))


def terminal():
    checks = 0
    # Two-bit scalar dictionaries with both incident edge tapes retained.
    for a, b, d, g, h in product(range(4), repeat=5):
        for u, v, w, s, t in product(range(4), repeat=5):
            out = ((a & u).bit_count() & (b & v).bit_count()) & 1
            lhs = out ^ (((d & w).bit_count() + (g & s).bit_count()
                         + (h & t).bit_count()) & 1)
            dictionary = d | (g << 2) | (h << 4)
            coeff = w | (s << 2) | (t << 4)
            assert lhs == out ^ ((dictionary & coeff).bit_count() & 1)
            checks += 1
    return checks


if __name__ == "__main__":
    print(json.dumps({"cube": cube(), "ring": ring(),
                      "rank_schedules": [rank_schedule(n) for n in
                                         (512, 65536, 2**40, 2**128)],
                      "terminal_affine_checks": terminal()},
                     indent=2, sort_keys=True))
