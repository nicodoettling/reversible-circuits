"""Small Q32 linear-map, coset and probability identities."""

import json
from collections import Counter
from itertools import product


def rank(xs):
    pivots = {}
    for u in xs:
        while u:
            k = u.bit_length()
            if k not in pivots:
                pivots[k] = u
                break
            u ^= pivots[k]
    return len(pivots)


def maps(n, z, V):
    q = 1 << n
    for cols in product(*(V if j < z else range(q) for j in range(n))):
        values = [0]
        for col in cols:
            values += [x ^ col for x in values]
        yield values


def extensions(n, z, h, V, counts):
    q = 1 << n
    tables = list(maps(n, z, V))
    good = [table for table in tables if len(set(table)) == q]
    expected = 1
    for j in range(n):
        expected *= (1 << (h if j < z else n)) - (1 << j)
    assert len(good) == expected
    counts["full_rank"] += len(good)
    # Condition on any one prior response of an independent pair.
    for u, v in product(range(1, q), repeat=2):
        if u == v:
            continue
        joint = Counter((f[u], f[v]) for f in tables)
        outside = rank([u, v] + list(V0(z))) > rank([u] + list(V0(z)))
        moves = range(q) if outside else V
        for (x, y), c in joint.items():
            for dy in moves:
                assert joint[x, y ^ dy] == c
                counts["extension_checks"] += 1
    # Cover all supplied sets of bits containing the V positions.
    mask = 0
    for v in V:
        mask |= v
    for chosen in range(q):
        if (chosen & mask) != mask:
            continue
        for f in good:
            for start in range(0, q, 1 << z):
                proj = [f[start ^ t] & chosen for t in range(1 << z)]
                assert len(set(proj)) == len(proj)
                counts["injective_restrictions"] += 1


def V0(z):
    return (1 << j for j in range(z))


def variance(counts):
    n, m, h, z = 4, 3, 1, 1
    q = 1 << n
    # Bit positions 0..m-1 are main, bit m is the tag.
    for i, extra in product(range(m+1), (0, 1)):
        mask_in = ((1 << m)-(1 << i)) | (extra << m)
        mask_out = (1 << i)-1
        for P in [list(range(q)), [(5*x+3) % q for x in range(q)],
                  [(x//4) ^ (4*(x % 4)) for x in range(q)]]:
            # Accumulate exact doubled-record probabilities using counts
            # of constraint responses, not a random sample of maps.
            probs = []
            for mask, space in [(mask_in, (0, 4)), (mask_out, (0, 1))]:
                probs.append([sum(1 for y in (space if x < 2 else range(q))
                                  if not (y & mask)) *
                              (q//len(space) if x < 2 else 1)
                              for x in range(q)])
            e = m+extra
            total = 0
            for x, y in product(range(q), repeat=2):
                if x == y:
                    continue
                u, v = x ^ y, P[x] ^ P[y]
                numer = probs[0][u]*probs[1][v]
                if u >= 2 and v >= 2:
                    assert numer*(1 << e) == q*q
                else:
                    assert numer*(1 << h) <= q*q
                total += numer
                counts["ordered_pairs"] += 1
            size = q >> e
            var_scaled = (size-size*size)*(1 << e)*q*q + total
            assert 0 <= var_scaled <= 3*size*(1 << e)*q*q
            counts["variances"] += 1


def main():
    counts = Counter()
    for st in [(3, 1, 1, (0, 4)), (3, 1, 2, (0, 2, 4, 6)),
               (3, 2, 2, (0, 1, 4, 5)), (4, 2, 2, (0, 2, 8, 10))]:
        extensions(*st, counts)
    variance(counts)
    print(json.dumps(dict(sorted(counts.items())), indent=2))


if __name__ == "__main__":
    main()
