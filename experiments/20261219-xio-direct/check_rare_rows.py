"""Q146: exact E=GF(4) incidence, projection and cover identities."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import combinations, product
import json

FIELD = range(4)
SPACE = range(256)
OUT = range(128)
TIMES = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))


def scale(a, v):
    return sum(TIMES[a][(v >> pos) & 3] << pos for pos in (0, 2, 4, 6))


def subspaces(k):
    for pivots in combinations(range(4), k):
        free = [(i, j) for i in range(k) for j in range(pivots[i]+1, 4) if j not in pivots]
        for values in product(FIELD, repeat=len(free)):
            rows = [1 << (2*p) for p in pivots]
            for (i, j), a in zip(free, values):
                rows[i] ^= a << (2*j)
            span = {0}
            for row in rows:
                span = {x ^ scale(a, row) for x in span for a in FIELD}
            assert len(span) == 4**k
            yield frozenset(span)


def cosets(space):
    seen = set()
    for x in SPACE:
        if x not in seen:
            part = frozenset(x ^ s for s in space)
            seen.update(part)
            yield part
    assert seen == set(SPACE)


def pi(x):
    return x & 127


def mean(data):
    return F(sum(data), len(data))


def geometry():
    lines, flats, spaces = [list(subspaces(k)) for k in (1, 2, 3)]
    assert [len(set(xs)) for xs in (lines, flats, spaces)] == [85, 357, 85]
    rows = [[i for i, line in enumerate(lines) if line <= flat] for flat in flats]
    planes = [[i for i, flat in enumerate(flats) if flat <= space] for space in spaces]
    assert all(len(v) == 5 for v in rows) and all(len(v) == 21 for v in planes)
    # A row flag may depend on the 2-space, line direction and offset
    # modulo the line. It cannot single out a point on that line.
    good = {}
    counts = [[0]*256 for _ in flats]
    for j, flat in enumerate(flats):
        for i in rows[j]:
            pts = set()
            for row in cosets(lines[i]):
                v = min(row)
                if 128 not in flat and (v*v+3*i+13*j+i*j) % 23 < 2:
                    pts.update(row)
            good[j, i] = pts
            for x in pts:
                counts[j][x] += 1
    probs = [[F(sum(counts[j][x] for j in plane), 105) for x in SPACE]
             for plane in planes]
    p = [mean([ps[x] for ps in probs]) for x in SPACE]
    mu = mean(p)
    assert mu == F(sum(map(len, good.values())), len(flats)*5*256)
    centered = mean([(v-mu)**2 for v in p])
    conditional = mean([(ps[x]-p[x])**2 for ps in probs for x in SPACE])
    assert 0 < centered <= mu/4 and 0 < conditional <= mu/4
    assert centered + conditional == mean([(v-mu)**2 for ps in probs for v in ps])
    injective = [s for s, sp in enumerate(spaces) if 128 not in sp]
    assert F(len(spaces)-len(injective), len(spaces)) == F(63, 255)
    lift_count = added = exceptions = offered = 0
    for s in injective:
        lifts = defaultdict(list)
        for coset in cosets(spaces[s]):
            domain = frozenset(map(pi, coset))
            assert len(domain) == len(coset)
            lifts[domain].append(coset)
        assert sorted(map(len, lifts.values())) == [2, 2]
        bad = {x for x in SPACE if probs[s][x] < mu/2}
        used = covered = 0
        flags = [good[j, i] for j in planes[s] for i in rows[j]]
        for choices in lifts.values():
            lift_count += len(choices)
            coset = min(choices, key=lambda a: len(a & bad))
            used += len(coset & bad)
            covered += len(coset)
            remaining = set(coset - bad)
            while remaining:
                best = max(flags, key=lambda v: len(v & remaining))
                assert len(best & remaining) >= (mu/2)*len(remaining)
                remaining -= best
                added += 1
                offered += len(flags)
        assert covered == len(OUT) and 2*used <= len(bad)
        exceptions += used
    return dict(mean=str(mu), point_variance=str(centered),
                direction_variance=str(conditional), frames=len(flats)*5,
                point_space_pairs=len(spaces)*256, injective=len(injective),
                lifted_cosets=lift_count, exceptions=exceptions,
                greedy_steps=added, candidate_checks=offered)


def weights():
    # Test the averaged vote selection rule on a bank with zero votes,
    # row sign changes and overlapping good sets.
    votes = [[(0 if (i+j) % 7 == 0 else (-1 if (i*3+j) % 5 == 0 else 1))
              for i in range(25)] for j in range(35)]
    rho = F(1, 2)
    assert min(map(mean, zip(*votes))) >= rho/8
    missed = last = 0
    for count in range(1, len(votes[0])+1):
        weights = [1] * count
        combined = [0] * count
        bound = 2048*6*4
        for step in range(1, bound+1):
            def utility(row):
                return sum(w*v for w, v in zip(weights, row))

            best = max(votes, key=utility)
            assert utility(best) >= (rho/8)*sum(weights)
            combined = [i+j for i, j in zip(combined, best)]
            # Scale all weights by the same denominator 64.
            weights = [w*(64-v) for w, v in zip(weights, best)]
            if step == 64 and min(combined) <= 0:
                missed += 1
            if step >= 64 and min(combined) > 0:
                last = max(last, step)
                break
        assert min(combined) > 0
    assert missed > 0
    return dict(cases=len(votes[0]), missed_at_64=missed,
                latest_exit=last, bound=bound)


def exponents():
    checks = 0
    for r in range(128, 512):
        for extra in (0, 1, 63, 127):
            n = 128*r + extra
            assert 129*r >= n
            for den in (4, 5, 8, 11, 40):
                eta = F(1, 2048*den)
                assert 63*r <= n*(F(1, 2)-eta)
                assert n/(2**20*den) < eta*n/32
                assert r/den - 5*eta*n/16 > n/(2**20*den)
                assert (n-62*r) + ((den-1)*r)//den + 61*r <= n-F(r, den)
                checks += 1
    return checks


if __name__ == "__main__":
    print(json.dumps(dict(geometry=geometry(), weight_cases=weights(),
                          exponent_cases=exponents()), indent=2))
