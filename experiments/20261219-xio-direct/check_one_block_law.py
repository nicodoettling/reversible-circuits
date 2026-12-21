"""Forward identities for Q237 at R=2, two y positions and one x."""
from collections import Counter
from itertools import product
import json
from math import comb


def dot(a, b):
    return (a & b).bit_count() & 1


def pair(j, value):
    return j + 2 * (1 - ((value >> j) & 1))


def main():
    bit = range(2)
    right = range(4)
    lanes = range(16)
    # Build the exact change of coordinates, including biased noise
    # multiplicities by number of fired bits, for every selection.
    multiplicities = Counter()
    orders = 0
    for b in right:
        at = tuple(pair(j, b) for j in bit)
        mask = b | ((3 ^ b) << 2)
        assert sum(1 << i for i in at) == mask
        assert mask.bit_count() == 2
        for h, e in product(lanes, repeat=2):
            x = dot(h, mask)
            chosen = ((e >> at[0]) & 1) | (((e >> at[1]) & 1) << 1)
            rem_h = h & ~(1 << at[0])
            rem_e = e & ~mask
            rebuilt_h = rem_h | ((x ^ dot(mask, rem_h)) << at[0])
            rebuilt_e = rem_e | sum(((chosen >> j) & 1) << at[j] for j in bit)
            assert (rebuilt_h, rebuilt_e) == (h, e)
            key = b, x, chosen, rem_e.bit_count()
            multiplicities[key] += 1
            orders += 1
    for b, x, chosen, weight in product(right, bit, right, range(3)):
        assert multiplicities[b, x, chosen, weight] == 8 * comb(2, weight)

    # Every active right pair can also arise with repeated or zero columns.
    # Check the elementary transformation before the masked panel step.
    pairs = set()
    for a, u in product(right, repeat=2):
        aprime = (a ^ u) | (u << 2)
        pairs.add(aprime)
        for b in right:
            bp = b | ((3 ^ b) << 2)
            assert dot(aprime, bp) == dot(a, b) ^ dot(u, 3)
    assert pairs == set(lanes)

    # D has a single column G. Two y positions share one P and H.
    forward = 0
    for b0, b1, flags in product(right, repeat=3):
        b = (b0 & flags, b1 & flags)
        bp = [v | ((3 ^ v) << 2) for v in b]
        for p, h, e in product(bit, lanes, lanes):
            aprime = (p * h) ^ e
            u = aprime >> 2
            a = (aprime & 3) ^ u
            corr = dot(u, 3) * 3
            prod = dot(a, b[0]) | (dot(a, b[1]) << 1)
            x = dot(h, bp[0]) | (dot(h, bp[1]) << 1)
            selected = dot(e, bp[0]) | (dot(e, bp[1]) << 1)
            assert prod ^ corr == (p * x) ^ selected
            for g, z, s, f in product(right, bit, bit, right):
                y = (g * z) ^ prod
                left = (g * s) ^ f
                z0 = (g * z) ^ left
                z1 = y ^ corr ^ (g * z) ^ left
                assert z0 == (g * (z ^ s)) ^ f
                assert z1 == (g * s) ^ (p * x) ^ selected ^ f
                assert z0 ^ z1 ^ corr == y
                forward += 1
    print(json.dumps({
        "balanced_columns": len(right),
        "left_pair_images": len(pairs),
        "short_orders": orders,
        "weighted_bins": len(multiplicities),
        "forward_checks": forward,
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
