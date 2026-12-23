"""Exact small controls for simultaneous reading. No tests of cryptographic hardness."""
from collections import Counter
from itertools import combinations, permutations, product
from fractions import Fraction as Q
import json


def emit(kind, **fields):
    print(json.dumps({"check": kind, **fields}, sort_keys=True))


S4 = tuple(permutations(range(4)))
ID = S4[0]


def apply(p, v):
    return tuple(v[i] for i in p)


def change(v, i, j):
    a = list(v)
    a[i], a[j] = a[j], a[i]
    return tuple(a)


def decomposition(p):
    a = ID
    result = []
    for i in range(4):
        if a[i] != p[i]:
            j = a.index(p[i])
            result.append((i, j))
            a = change(a, i, j)
    assert a == p and len(result) <= 3
    return tuple(result)


WORDS = {p: decomposition(p) for p in S4}


def toffoli(cmds, n):
    # Truth tables as integer columns, bit 0 is the all-zero input.
    x = [(1 << (1 << n))-1]*n
    for i in range(n):
        k = 1 << i
        x[i] = (x[i] // ((1 << k)+1)) << k
    for i, j, k in reversed(cmds):
        x[k] ^= x[i] & x[j]
    return tuple(x)


def local_control():
    examples = [
        ((0, 1, 2), (3, 4, 5), (6, 7, 8), (9, 10, 11)),
        ((0, 1, 2), (2, 4, 5), (6, 7, 8), (9, 10, 11)),
        ((0, 1, 2), (0, 4, 5), (6, 7, 8), (9, 10, 11)),
        ((0, 1, 2), (3, 4, 2), (6, 7, 8), (9, 10, 11)),
    ]
    nchecks = 0
    for e_idx, gates in enumerate(examples):
        tt = {p: toffoli(apply(p, gates), 12) for p in S4}
        assert len(set(tt.values())) == 1+(e_idx == 1)
        for t in set(tt.values()):
            fibre = {p for p in S4 if tt[p] == t}
            counts = {p: Counter() for p in fibre}
            for u in S4:
                images = set()
                for p in fibre:
                    r = apply(u, p)
                    if e_idx == 1 and (r.index(0) < r.index(1)) != (p.index(0) < p.index(1)):
                        r = change(r, r.index(0), r.index(1))
                    assert tt[r] == t
                    images.add(r)
                    counts[p][r] += 1
                    nchecks += 1
                assert images == fibre
            assert all(len(c) == len(fibre) and len(set(c.values())) == 1 for c in counts.values())
    emit("Local order correction, truth tables on twelve wires", comparisons=nchecks, types=4)


def run(size, ops, order=None):
    v = tuple(range(size)) if order is None else order
    for i, u in ops:
        v = v[:i] + apply(u, v[i:i+4]) + v[i+4:]
    return v


def transform(size, ops, a, b):
    # First contact of two slots in the ideal reference stream.
    x, y = a, b
    for t, (i, p) in enumerate(ops):
        hit_x, hit_y = i <= x < i+4, i <= y < i+4
        if hit_x and hit_y:
            # p maps old list to new list by v'[j]=v[p[j]].
            pp = tuple(y-i if j == x-i else x-i if j == y-i else j for j in p)
            return ops[:t]+((i, pp),)+ops[t+1:], True
        if hit_x:
            x = i+p.index(x-i)
        if hit_y:
            y = i+p.index(y-i)
    return ops, False


def transport(size, ops, steps, pos=0):
    ok = True
    for a, b in steps:
        ops, hit = transform(size, ops, pos+a, pos+b)
        ok &= hit
    return ops, ok


def lifts():
    # The middle proposal overlaps two groups of four. Exhaust all
    # permutations at two updates, including starts on both boundaries.
    checked = successful = simultaneous = 0
    original = tuple(range(8))
    for dates in [(0, 4), (2, 1), (3, 0), (1, 2), (4, 3)]:
        for ps in product(S4, repeat=len(dates)):
            tape = tuple(zip(dates, ps))
            identity = run(8, tape)
            for i in (0, 4):
                for p in S4:
                    changed, done = transport(8, tape, WORDS[p], i)
                    rev, _ = transport(8, changed, WORDS[p][::-1], i)
                    assert rev == tape
                    alternative = original[:i]+tuple(i+j for j in p)+original[i+4:]
                    if done:
                        assert run(8, changed, alternative) == identity
                        successful += 1
                    checked += 1
            for a, b in product(combinations(range(4), 2), repeat=2):
                new, h0 = transform(8, tape, *a)
                changed, h1 = transform(8, new, 4+b[0], 4+b[1])
                other, hh1 = transform(8, tape, 4+b[0], 4+b[1])
                alt, hh0 = transform(8, other, *a)
                assert (h0, h1, changed) == (hh0, hh1, alt)
                simultaneous += 1
    emit("All initial orders, inverse tapes and simultaneous switches",
         comparisons=checked, meeting_successes=successful, commuting=simultaneous)


def exposure():
    # Four prefixes with varying potential resolutions. Check uniformity
    # of each hidden assignment conditional on a fixed reference shuffle
    # path and relative ordering, before any queried letters are used.
    count = 0
    for relative in S4:
        for t in [(), ((1, S4[7]),), ((3, S4[19]), (1, S4[16]), (2, S4[2])),
                  ((0, S4[21]), (2, S4[17]), (4, S4[4]))]:
            tr, good = transport(8, t, WORDS[relative])
            positions = [i for i, j in enumerate(run(8, tr)) if j < 4]
            assert positions == [i for i, j in enumerate(run(8, t)) if j < 4]
            vals = Counter()
            for reference in S4:
                true = apply(relative, reference)+tuple(range(4, 8))
                v = run(8, tr, true)
                vals[tuple(v[j] for j in positions)] += 1
                if good:
                    assert v == run(8, t, reference+tuple(range(4, 8)))
                count += 1
            assert vals == Counter(S4)
    for i, j in product(range(4), repeat=2):
        hit = sum(p[i] == 0 and r[j] == 1 for p, r in product(S4, repeat=2))
        assert Q(hit, 24**2) == Q(1, 16)
    emit("Uniform assignment after a history, one and two active groups",
         assignments=count, sharing_probability="1/16")


def drift():
    states = 0
    smallest = None
    worst = None
    for size in range(4, 33):
        for x, y in combinations(range(size), 2):
            v = y-x+30
            drift1 = drift2 = 0
            for j in range(size-3):
                ax, ay = j <= x < j+4, j <= y < j+4
                if ax and ay:
                    drift1 -= 4*v
                    drift2 += 4*v*v
                elif ax or ay:
                    for z in range(j, j+4):
                        new = (abs(y-z) if ax else abs(x-z))+30
                        drift1 += new-v
                        drift2 += (new-v)**2
            assert drift1 <= 0 and drift2 >= 2
            smallest = min(smallest or 10**9, drift2)
            worst = drift1 if worst is None else max(worst, drift1)
            states += 1
    emit("Nonwrapping two-label drift including boundary", states=states,
         max_drift_times_w=str(Q(worst, 4)), min_second_times_w=str(Q(smallest, 4)))


def active_schedules():
    # Every tape of length three in a 6-position ideal shuffle at a fixed
    # schedule. Envelope for all 24 initial relative orders.
    cases = 0
    dates = (1, 2, 0)
    resolved = 0
    for ps in product(S4, repeat=3):
        ops = tuple(zip(dates, ps))
        table = [transport(6, ops, WORDS[p]) for p in S4]
        if all(ok for _, ok in table):
            resolved += 1
        for p, (other, ok) in zip(S4, table):
            assert transport(6, other, WORDS[p][::-1])[0] == ops
            if ok:
                assert run(6, other, p+(4, 5)) == run(6, ops)
            cases += 1
    assert 0 < resolved < 24**3
    emit("All three-proposal tapes for one schedule", tests=cases,
         schedule=dates, resolved=resolved, tapes=24**3)


if __name__ == "__main__":
    local_control()
    lifts()
    exposure()
    drift()
    active_schedules()
