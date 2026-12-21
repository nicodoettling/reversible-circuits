"""Exact finite checks of Q145. No randomness or security experiments."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
import json

from check_flat_vote import mean, spot_value


def label(row, mask):
    result = 0
    for i, v in enumerate(mask):
        if (row >> i) & 1:
            result ^= v
    return result


def entries(row, mask, z):
    # Arbitrary deterministic lists, including blanks and repetitions.
    value = sum((i+1)*v for i, v in enumerate(mask)) + 3*z + row
    if value % 11 == 0:
        return ()
    return (value % 4, ((value >> 2) ^ z) % 4)


def hidden_column(stats):
    masks = list(product(range(4), repeat=4))
    for row in range(16):
        desired = sizes = 0
        for a in masks:
            for z in range(16):
                guesses = entries(row, a, z)
                desired += label(row, a) in guesses
                sizes += len(set(guesses))
                stats["empty"] += not guesses
                stats["repeated"] += len(guesses) > len(set(guesses))
        for i in range(4):
            bit = (row >> i) & 1
            right = wrong = 0
            for a in masks:
                ref = label(row, a)
                for v in range(4):
                    modified = a[:i]+(a[i] ^ v,)+a[i+1:]
                    assert label(row, modified) == (ref ^ (v if bit else 0))
                    for shift in range(16):
                        z = ((i << 2) | (row % 4)) ^ shift
                        guesses = entries(row, modified, z)
                        votes = ref in guesses, (ref ^ v) in guesses
                        right += votes[bit]
                        wrong += votes[1-bit]
                        stats["both"] += all(votes)
                        stats["neither"] += not any(votes)
                        stats["column_trials"] += 1
            assert right == 4*desired and wrong == sizes
            stats["count_identities"] += 2


def incidence(stats):
    # n=4,l=3,k=2,r=1. Use a sparse, not translation-invariant,
    # conditional hit rate. Test the bound with second moment retained.
    buckets = defaultdict(list)
    for a in range(1, 16):
        for b in range(1, 16):
            if a == b:
                continue
            flat = (0, a, b, a ^ b)
            for c in range(1, 16):
                if c in flat:
                    continue
                space = tuple(sorted((*flat, *(x ^ c for x in flat))))
                for off in range(16):
                    f = tuple(off ^ y for y in flat)
                    for i, x in enumerate(f):
                        u = i >> 1
                        p = int((a & 2) and (b & 1) and not u and not spot_value(f[0]))
                        buckets[x, space].append(p)
                    stats["frames"] += 1
    values = {k: mean(v) for k, v in buckets.items()}
    avg = mean(list(values.values()))
    by_x = {x: mean([p for (y, _), p in values.items() if y == x]) for x in range(16)}
    v1 = mean([(p-avg)**2 for p in by_x.values()])
    v2 = mean([(p-by_x[x])**2 for (x, _), p in values.items()])
    assert 0 < v1 <= avg/2 and 0 < v2 <= avg/2
    assert v1 + v2 == mean([(p-avg)**2 for p in values.values()])
    stats["mean_hit"] = str(avg)
    stats["row_variance"] = str(v1)
    stats["space_variance"] = str(v2)


def price(stats):
    for den in (4, 5, 8, 11, 40):
        for r in range(den*4, 20000):
            log_k = r//den
            log_t = ((den-2)*r)//den
            assert log_k + log_t <= r-log_k
            assert log_k-r <= -log_t-4
            assert -r+log_t <= -2*log_k
            assert 5*(r+1) < 128*den*log_k
            stats["price_checks"] += 1
    # i,t,z0 stay live even at another requested slice or candidate.
    for shift in range(16):
        mapped = {(u << 4) | (((i << 2) | (t << 1) | z0) ^ shift)
                  for u in range(4) for i in range(4)
                  for t in range(2) for z0 in range(2)}
        assert mapped == set(range(64))
        stats["affine_bijections"] += 1


if __name__ == "__main__":
    counts = Counter()
    hidden_column(counts)
    incidence(counts)
    price(counts)
    print(json.dumps(counts, indent=2, sort_keys=True))
