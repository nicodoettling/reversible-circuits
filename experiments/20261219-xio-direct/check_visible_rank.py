"""Q44 integer price tests and finite selector-list identities. No randomness."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd
import json


def entropy_below(p, q, a, b):
    # H_2(p/q)<a/b after clearing the logs and all denominators.
    m = gcd(q, b)
    b1 = b // m
    return q**(q*b1) < 2**(q*a//m) * p**(p*b1) * (q-p)**((q-p)*b1)


def dot(a, v):
    return (a & v).bit_count() & 1


def check():
    assert entropy_below(1, 250, 19, 500)
    assert entropy_below(221, 1000, 77, 100)
    frac = Fraction
    beta = frac(1, 2**25)
    r, a, u = frac(1, 256), frac(216, 1000), frac(39, 1000)
    t = 4*(u+r) + frac(2, 1000)
    assert t == frac(173625, 10**6)
    assert t < frac(174, 1000) < a-u
    assert a+r < frac(221, 1000) and r < frac(4, 1000)
    end = a+frac(77, 100)+8200*beta
    mid = 1-u+frac(19, 500)+8200*beta
    assert max(end, mid) < frac(99925, 100000) < 1-frac(1, 2**28)
    assert beta/2 > frac(1, 2**28)

    # Larger range in review-q9-q11/visible.md.
    assert entropy_below(201, 10000, 143, 1000)
    assert 12*frac(1, 10000) + frac(2, 4096) < frac(2, 1000)
    r2, a2, u2 = frac(20, 1000), frac(475, 1000), frac(144, 1000)
    assert 2*(u2+r2)+frac(2, 1000)+u2 < a2
    end2 = 2*(a2+r2)+frac(2, 1000)
    assert end2 == frac(992, 1000)
    assert max(a2+frac(143, 1000), end2, 1-u2+frac(143, 1000))+8200*beta < frac(99925, 100000)

    # Ambient rows (x_0..x_3, y_3), y_3=x_3+x_0 x_1.
    # Slice z=x_0. Address has two linear bits from the full ambient.
    points = range(32)
    rows = {x | ((((x >> 3) ^ (x & (x >> 1))) & 1) << 4) for x in range(16)}
    spans = []
    slices = []
    for z in range(2):
        check_mask = 24 ^ (z << 1)
        spans.append({0, 1, check_mask, check_mask ^ 1})
        slices.append({v for v in points if v & 1 == z and dot(v, check_mask) == 0})
    assert slices[0].isdisjoint(slices[1]) and set.union(*slices) == rows
    stats, counts = Counter(), Counter()
    for a0, a1 in product(points, repeat=2):
        sums = (0, a0, a1, a0 ^ a1)
        losses = [sum(v in space for v in sums) for space in spans]
        stats["loss_total"] += sum(losses)
        stats["all_address_lists"] += 1
        if len(set(sums)) != 4:
            continue
        stats["independent_lists"] += 1
        if losses[0] != losses[1]:
            stats["unequal_losses"] += 1
        counts[tuple(losses)] += 1
        for address in product(range(2), repeat=2):
            bucket = {v for v in points if (dot(v, a0), dot(v, a1)) == address}
            combined = set()
            for subset, loss in zip(slices, losses):
                # If compatible, the formal list length is 2^(5-2-2) L.
                matches = bucket & subset
                if not matches:
                    stats["incompatible"] += 1
                else:
                    assert len(matches) == 2*loss
                    stats["compatible"] += 1
                assert combined.isdisjoint(matches)
                combined.update(matches)
            assert combined == rows & bucket
            stats["buckets"] += 1
    assert frac(stats["loss_total"], 2*stats["all_address_lists"]) == frac(11, 8)
    # On end slices all assignments in 'slices' are true, no membership
    # test. Use first address row from X, second from the end extension.
    # Enumerate both one-bit and three-bit selectors, including t>b+1.
    end_lists = {}
    for selector in (1, 7):
        total = 0
        groups = [{v for v in rows if v & selector == s} for s in range(selector+1)]
        for a0, a1 in product(range(16), range(32)):
            for group in groups:
                rank_loss = sum(len({dot(v, mask) for v in group}) == 1
                                for mask in (0, a0, a1, a0 ^ a1))
                formal = frac(len(group)*rank_loss, 4)
                loads = Counter((dot(v, a0), dot(v, a1)) for v in group)
                assert set(loads.values()) == {formal}
                total += formal
        mean = frac(total, 16*32)
        assert mean == 4 + frac(3*len(groups), 4)
        end_lists[str(selector.bit_count())] = str(mean)
    return {"entropy_tests": 3, "end_exponent_bound": str(end),
            "mean_end_lists_by_selector_bits": end_lists,
            "middle_exponent_bound": str(mid), "counts": dict(stats),
            "losses": [[x, y, v] for (x, y), v in sorted(counts.items())]}


if __name__ == "__main__":
    print(json.dumps(check(), sort_keys=True, indent=2))
