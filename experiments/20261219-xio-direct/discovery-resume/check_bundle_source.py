"""Exact small checks for the bundle codebook and binary path relaxation."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json


def selector(out):
    # d=2, w=2, b=2, two output wires, four cache and three scan bits.
    # Bits 0..1: selector. Bits 2..4: scan. Bits 5..8: cache.
    table = [((3*j+1) ^ (j//3)) % 4 for j in range(16)]
    for v in range(16):
        p, q = divmod(v, 4)
        for start in range(512):
            dirty = start

            def dfs(depth, prefix):
                nonlocal dirty
                if depth == 2:
                    for j in range(2):
                        idx = sum(((table[4*prefix+base+i] >> j) & 1) << i
                                  for i in range(2))
                        if (dirty >> 4) & (dirty >> (5+idx)) & 1:
                            dirty ^= 1 << j
                    return
                for bit in (0, 1):
                    toggle = (((p >> (1-depth)) & 1) == bit) and ((dirty >> (2+depth)) & 1)
                    dirty ^= toggle << (3+depth)
                    dfs(depth+1, 2*prefix+bit)
                    dirty ^= toggle << (3+depth)

            for base in (0, 2):
                for _ in range(2):
                    dfs(0, 0)
                    dirty ^= 4
                    dfs(0, 0)
                    dirty ^= 4
                    if base <= q < base+2:
                        for idx in range(4):
                            dirty ^= ((idx >> (q-base)) & 1) << (5+idx)
            assert dirty == start ^ table[v]
            out["dirty_selectors"] += 1


def codes(out):
    # A two-bit index, a two-bit output.
    menu = [[b ^ (x if j & 1 else 0) ^ (y if j & 2 else 0) for j in range(4)]
            for b, x, y in product(range(4), repeat=3)]
    for i, j in product(range(4), repeat=2):
        if i != j:
            assert Counter((m[i], m[j]) for m in menu) == Counter(
                {pair: 4 for pair in product(range(4), repeat=2)})
            out["independent_pairs"] += 1
        for m in menu:
            for z in range(4):
                assert z ^ m[i] ^ m[i ^ j] ^ m[0] == z ^ m[j]
                out["dirty_decodings"] += 1
    # J/2=2 designated slots; t=1. Compare exact two-moment estimator.
    p = F(7, 16)
    c = 1/(8*p)
    for x, y in product(range(4), repeat=2):
        score = 0
        for m, n in product(menu, repeat=2):
            z = sum(m[j] == x or n[j] == y for j in range(4))
            est = c*z - c*c*z*(z-1)/2
            assert est <= (z >= 1)
            score += est
            out["pair_estimators"] += 1
        assert score/len(menu)**2 == F(1, 2) - c*c*6*p*p >= F(3, 8)


def reachable(words, target):
    have = {0}
    for w in words:
        have |= {w ^ v for v in have}
    return target in have


def impasse(out):
    # All positive gates on two wires plus a blank. Initial target identity.
    gates = [(0, 1, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1),
             (0, 1, 3, 2), (0, 3, 2, 1)]
    def bits(p):
        return sum(y << (2*i) for i, y in enumerate(p))

    def compose(p, q):
        return tuple(q[y] for y in p)

    prefix = compose(gates[1], gates[2])
    target = bits(gates[0])
    residuals = [target ^ bits(compose(prefix, g)) for g in gates]
    for a in range(1, 256):
        for b in range(1, a):
            r = [((a & y).bit_count() & 1) + 2*((b & y).bit_count() & 1)
                 for y in residuals]
            if 0 in r or not reachable([1 + 2*v for v in r], 1):
                continue
            assert set(r) == {1, 2, 3}
            z = [v & -v for v in r]
            # One selected nonzero equation for each possible final gate.
            assert all((choice & v).bit_count() == 1 for choice, v in zip(z, r))
            tagged = [1 + 2*v + (v << (3+2*i)) for i, v in enumerate(r)]
            assert not reachable(tagged, 1)
            out["strict_degree_cases"] += 1
    assert out["strict_degree_cases"]


if __name__ == "__main__":
    counts = Counter()
    selector(counts)
    codes(counts)
    impasse(counts)
    print(json.dumps(counts, sort_keys=True, indent=2))
