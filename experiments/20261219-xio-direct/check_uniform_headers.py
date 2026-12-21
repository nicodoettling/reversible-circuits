"""Finite forward calculations for Q230, in column notation."""

from collections import Counter
from itertools import product
import json


def dot(x, y):
    return (x & y).bit_count() & 1


def mat(cols, x):
    y = 0
    for i, v in enumerate(cols):
        if x >> i & 1:
            y ^= v
    return y


def row(r, cols):
    return sum(dot(r, v) << i for i, v in enumerate(cols))


def compose(a, b):
    return tuple(mat(a, v) for v in b)


def frames(q, s):
    if s == 0:
        yield ()
        return
    for prev in frames(q, s - 1):
        used = {mat(prev, x) for x in range(1 << (s-1))}
        for v in range(1, 1 << q):
            if v not in used:
                yield prev + (v,)


def inverse(a):
    indices = {mat(a, x): x for x in range(1 << len(a))}
    return tuple(indices[1 << j] for j in range(len(a)))


def header_counts(q, s):
    # A non-coordinate starting frame, not aligned with the key pivots.
    basis = tuple((1 << j) | 1 for j in range(1, q)) + (1,)
    p = basis[:s]
    counts = Counter(compose(o, p) for o in frames(q, q))
    assert set(counts) == set(frames(q, s))
    assert len(set(counts.values())) == 1
    fiber = next(iter(counts.values()))
    assert fiber == sum(1 for _ in frames(q-s, q-s)) * (1 << (s*(q-s)))
    rows = 0
    for h in counts:
        # Count y for each f under a single constraint on E.
        responses = [row(e, h) for e in range(1 << q)]
        for f in range(1 << s):
            hist = Counter(t ^ f for t in responses if dot(t ^ f, 3) == 0)
            assert len(hist) == 1 << (s-1)
            assert set(hist.values()) == {1 << (q-s)}
            rows += len(responses)
    return dict(q=q, s=s, full_frames=len(counts), multiplicity=fiber,
                checked_row_assignments=rows)


def recover():
    q = 3
    k = q - 1
    keys = recovered = restored = 0
    # H=[D | u+D z*], first and second messages have products differing
    # by u on the reserve. Exercise every invertible [D_P | u].
    for base in frames(q, q):
        d, u = base[:-1], base[-1]
        for z in range(1 << k):
            hp = d + (u ^ mat(d, z),)
            ip = inverse(hp)
            for x, b in product(range(1 << k), (0, 1)):
                hr = x | ((b ^ dot(x, z)) << k)
                for o in frames(q, q):
                    e = row(row(hr, ip), inverse(o))
                    assert dot(e, mat(o, u)) == b
                    assert row(row(e, o), d) == x
                    recovered += 1
                keys += 1
                # e O = H_R H_P^-1, already verified above.
                r = row(hr, ip)
                for p, c in product(range(1 << q), repeat=2):
                    yp = p ^ mat(hp, c)
                    assert (dot(r, p) ^ dot(hr, mat(ip, yp))) == dot(hr, c)
                    restored += 1
    return dict(key_cases=keys, forward_dictionary=recovered,
                restoration=restored)


if __name__ == "__main__":
    print(json.dumps({"headers": [header_counts(q, s) for q, s in
                                  ((3, 2), (3, 3), (4, 3))],
                      "restoration": recover()}, indent=2))
