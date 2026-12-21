"""Forward identities for Q236, two addresses sharing P, one slot."""
from collections import Counter
from itertools import product
import json


def times(columns, x):
    return (columns[0] * (x & 1)) ^ (columns[1] * (x >> 1))


def main():
    # z and the two D columns have two bits. Each block has scalar
    # r, v and X entries. P is a single shared scalar on both blocks.
    t = range(4)
    bit = range(2)
    orders = [set() for _ in range(3)]
    marginals = [Counter() for _ in range(3)]
    small_joint = Counter()
    tapes = list(product(t, bit, t, t, t))
    for z, s, r, v, x in tapes:
        a = z ^ s
        c = r ^ (s * 3)
        w = x ^ v
        orders[0].add((a, s, r, v, x))
        orders[1].add((z, s, c, v, x))
        orders[2].add((z, s, r, w, x))
        assert (a ^ s, c ^ (s * 3), w ^ x) == (z, r, v)
        marginals[0][a] += 1
        marginals[1][c, v] += 1
        marginals[2][r, w] += 1
        small_joint[c, v, r, w] += 1
    assert all(order == set(tapes) for order in orders)
    for count, size in zip(marginals, (4, 16, 16), strict=True):
        assert len(count) == size and set(count.values()) == {len(tapes) // size}
    assert set(small_joint) == {
        (c, v, r, w) for c, v, r, w in product(t, repeat=4) if (c ^ r) in (0, 3)
    }
    assert set(small_joint.values()) == {4}

    checks = 0
    # Use a basis and zero for the five additive two-cell noise tables.
    # Q235 separately enumerates all scalar noise assignments.
    noises = [(0,) * 5] + [
        tuple(u if i == j else 0 for i in range(5))
        for j in range(5) for u in (1, 2)
    ]
    for g0, g1, p in product(t, t, bit):
        d = (g0, g1)
        for z, s, r, v, x in tapes:
            dz = times(d, z)
            c, w = r ^ (s * 3), x ^ v
            for star, e, f, g, h in noises:
                y = dz ^ (p * x) ^ e
                left = (g0 * s) ^ f ^ star
                right = (g0 & r) ^ (p * v) ^ g
                y0 = dz ^ left ^ h
                y1 = left ^ right
                y2 = y ^ dz ^ right ^ h
                assert y0 == times(d, z ^ s) ^ star ^ f ^ h
                assert y1 == (g0 & c) ^ (p * v) ^ star ^ f ^ g
                assert y2 == (g0 & r) ^ (p * w) ^ e ^ g ^ h
                assert y0 ^ y1 ^ y2 == y
                checks += 1

    print(json.dumps({
        "forward_checks": checks,
        "distinct_tapes_in_each_order": [len(o) for o in orders],
        "marginal_support_sizes": [len(c) for c in marginals],
        "marginal_multiplicities": [max(c.values()) for c in marginals],
        "joint_small_support": len(small_joint),
        "unrestricted_pair_space": 16 * 16,
        "noise_assignments": len(noises),
    }, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
