"""Q135 incidence, affine conditioning and vote identities, not a sampler test."""

from collections import Counter, defaultdict
from fractions import Fraction
import json


def mean(xs):
    return sum(xs, Fraction(0)) / len(xs)


def spot_value(x):
    return (x & 1) ^ ((x >> 1) & (x >> 2) & 1) ^ (x >> 3)


def signs(f, votes):
    # One row bit u, one slot i and two ignored bits; deterministic data
    # for the averaging identity. The vote itself may use all four bits.
    table = [spot_value(x) for x in f]
    target = {}
    oriented = {}
    for mask in range(4):
        for u in range(2):
            target[u, mask] = (table[2*u] & mask) ^ (table[2*u+1] & (mask >> 1))
        raw = [((a*a + mask*f[2]+f[0]) >> (1 + (f[1] & 1))) & 1 for a in range(16)]
        bad = sum(bit != target[a >> 3, mask] for a, bit in enumerate(raw))
        oriented[mask] = [bit ^ (bad > 8) for bit in raw]
        votes["orientations"] += 1
    result = []
    for u in range(2):
        expected = sum((-1)**(oriented[m][8*u+c] ^ target[u, m])
                       for m in range(4) for c in range(8))
        for i in range(2):
            for junk in range(4):
                obtained = sum(
                    (-1)**(oriented[m ^ (1 << i)][8*u+((4*i+junk) ^ c)]
                           ^ target[u, m] ^ table[2*u+i])
                    for m in range(4) for c in range(8))
                assert obtained == expected
                votes["slot_shift_identities"] += 1
        result.append(Fraction(expected, 32))
    return result


def affine_check(counts):
    # n=4, l=3, k=2, r=1 tests the incidence argument, not the
    # asymptotic price parameters. Fix slice t=1 and outer coset 0.
    by_challenge = defaultdict(Counter)
    stats = defaultdict(list)
    g = {}
    for a in range(1, 16):
        for b in range(1, 16):
            if a == b:
                continue
            u = (0, a, b, a ^ b)
            for c in range(1, 16):
                if c in u:
                    continue
                s = tuple(sorted((*u, *(x ^ c for x in u))))
                for off in range(16):
                    f = tuple(off ^ c ^ j for j in u)
                    by_challenge[f][s] += 1
                    if f not in g:
                        g[f] = signs(f, counts)
                    for i, point in enumerate(f):
                        stats[point, s].append(g[f][i >> 1])
                    # The true slice index, including on an off-slice
                    # input, keeps the full address injective.
                    images = {off ^ j ^ (c if t else 0)
                              for t in range(2) for j in u}
                    assert len(images) == 8
                    counts["affine_frames"] += 1
    assert len(by_challenge) == 16*15*14
    for f, possibilities in by_challenge.items():
        assert len(possibilities) == 3 and set(possibilities.values()) == {4}
        assert all(all((x ^ f[0]) in s for x in f) for s in possibilities)
    counts["conditional_injections"] = len(by_challenge)
    avg = mean([v for pair in g.values() for v in pair])
    means = {key: mean(ls) for key, ls in stats.items()}
    assert mean(list(means.values())) == avg
    by_point = {p: mean([v for (x, _), v in means.items() if x == p]) for p in range(16)}
    row_var = mean([(v-avg)**2 for v in by_point.values()])
    space_var = mean([(v-by_point[x])**2 for (x, _), v in means.items()])
    assert row_var + space_var == mean([(v-avg)**2 for v in means.values()])
    assert 0 < row_var <= Fraction(1, 2) and 0 < space_var <= Fraction(1, 2)
    counts["row_variance"] = str(row_var)
    counts["space_variance"] = str(space_var)


def bounds(counts):
    for n in range(4, 101):
        lower = Fraction(1)
        for j in range(1, (n+1)//2):
            a = Fraction(1, (1 << (j+1))-1)
            b = Fraction(1, (1 << (n-j+1))-1)
            lower *= (1-a)/(1-b)
            assert lower >= Fraction(1 << j, (1 << (j+1))-1) > Fraction(1, 2)
            counts["incidence_bounds"] += 1
    for r in range(1, 100000):
        d = r // 4096
        assert 402*d <= Fraction(r, 2)
        assert 5*Fraction(r+1, 64) < Fraction(r, 2)
        counts["leading_price_bounds"] += 1


if __name__ == "__main__":
    counts = Counter()
    affine_check(counts)
    bounds(counts)
    print(json.dumps(counts, sort_keys=True, indent=2))
