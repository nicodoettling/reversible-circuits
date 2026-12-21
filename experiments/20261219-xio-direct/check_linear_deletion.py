"""Finite forward calculations of Q234 only."""

from collections import Counter
from itertools import product
import json

from check_flat_records import buckets
from check_uniform_headers import frames, mat, compose, inverse


def basis():
    # k=1,d=2,p=3,W=2. Exhaust basis action, verify the full
    # (P,H) counts and each masked column identity.
    keys = list(frames(3, 3))
    hist = Counter()
    direct = 0
    for o in keys:
        oi = inverse(o)
        for g, v0, v1 in product(range(4), repeat=3):
            p = compose((g, v0, v1), oi)
            for s, t in product((0, 1), repeat=2):
                h = compose(o, (2+s, 4+t))
                hist[p, h] += 1
                for v, bit, coeff in ((v0, s, h[0]), (v1, t, h[1])):
                    for e in range(4):
                        a = v ^ (g*bit) ^ e
                        assert mat(p, coeff) ^ e == a
                        direct += 1
    assert len(hist) == 64 * 42 and set(hist.values()) == {16}
    return dict(invertible=len(keys), panel_frames=len(hist),
                multiplicity=16, raw_columns=direct)


def vote():
    # A full bit at one address. Check all answer values y=0,..,255
    # using cancellation: each vote's difference from y_j depends
    # only on the residual bits on the other positions.
    l, n = 8, 2
    c, count, shared = buckets(l, n)
    votes, shifts = 0, 0
    errors = [x for x in range(1 << l) if x.bit_count() <= n]
    sums = []
    for x in range(1 << l):
        acc = 0
        for i in range(l):
            if x >> i & 1:
                acc ^= c[i]
        sums.append(acc)
    peak = 0
    for y in range(1 << l):
        for e in errors:
            w = y ^ e
            for j in range(l):
                # Full bucket parity plus the record sum excluding j.
                bad = (sums[y] ^ sums[w & ~(1 << j)]) & c[j]
                if (y >> j) & 1:
                    bad ^= c[j]
                assert bad == sums[e & ~(1 << j)] & c[j]
                votes += 1
    for e, delta in product(errors, repeat=2):
        for j in range(l):
            wrong = sums[(e ^ delta) & ~(1 << j)] & c[j]
            peak = max(peak, wrong.bit_count())
            assert wrong.bit_count() <= 2*n*n
            shifts += 1

    # Eight distinct formal records: compare the full combination
    # associated to each displayed vote, not just its evaluations.
    records = 0
    for i, j in product(range(l), repeat=2):
        common = 0
        for b in range(count):
            if not (c[j] >> b & 1):
                continue
            r = sum(1 << h for h in range(l) if h != j and (c[h] >> b & 1))
            change = r ^ (r & ~(1 << i))
            assert change == (1 << i if i != j and (c[i] >> b & 1) else 0)
            common += int(change != 0)
            records += 1
        assert common == 0 if i == j else common <= shared
    return dict(ordinary=votes, shifted=shifts, max_bad=peak,
                literal_vote_pairs=records, max_shared=shared)


if __name__ == "__main__":
    print(json.dumps({"basis": basis(), "vote": vote()}, indent=2))
