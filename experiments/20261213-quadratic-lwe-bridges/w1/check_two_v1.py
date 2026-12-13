"""Exhaustive two-turn weights and small concatenation controls at p=7.

A cyclic shift changes J to J+2 modulo 7. Thus one fixed value J=0
suffices for rotation-invariant counts. The rank and weight tests use full
data-permutation multiplication, separately for q=2 and q=4.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product

import c1_exact_v1 as exact
import c1_law_v1 as law
from check_law_v1 import emit
from literal_v1 import Data


class CachedDataDP:
    """Intern identical endpoint count vectors. No rank or pivot inputs."""

    def __init__(self, q):
        self.data = Data(q)
        self.width = len(self.data.elements)
        point_mass = (1,) + (0,)*(self.width - 1)
        self.vecs = [point_mass]
        self.ids = {point_mass: 0}
        self.transitions = [[None]*7]

    def count(self, row):
        vec = 0
        for tag in row:
            nxt = self.transitions[vec][tag]
            if nxt is None:
                counts = [0]*self.width
                for state, mult in enumerate(self.vecs[vec]):
                    if mult:
                        for endpoint in self.data.step[state][tag]:
                            counts[endpoint] += mult
                key = tuple(counts)
                if key not in self.ids:
                    if len(self.vecs) >= 32768:
                        raise RuntimeError("diagnostic vector cap")
                    self.ids[key] = len(self.vecs)
                    self.vecs.append(key)
                    self.transitions.append([None]*7)
                nxt = self.ids[key]
                self.transitions[vec][tag] = nxt
            vec = nxt
        return self.vecs[vec][0]


def check(q, dp, r, all_schedules):
    m = law.Model(1, 1, q)
    stats = Counter()
    witnesses = {}
    free_normalizer = 0
    base = q**(7*r-4)
    if all_schedules:
        assert r == 2
        alphabet = range(7)
    else:
        assert r == 3
        alphabet = (2, 3)
    for free in product(alphabet, repeat=(r-1)*7):
        row = law.complete(m, r, 0, free)
        W = dp.count(row)
        assert W == law.weight(m, row)
        d = len(law.classes(m, row))
        h0 = 4 - len(law.classes(m, free))
        y = int(6 in row)
        dim = law.rank(m, row)
        assert base <= W <= q**(len(row)-d)
        if y:
            assert W == q**(len(row)-d)
        key = (d, y, dim, W)
        stats[key] += 1
        witnesses.setdefault(key, row)
        free_normalizer += q**h0
        # The q^h0 proposal multiplier, the q^(4-d-h0) thinning, and
        # the q^(-(L-d)) linear or solved pivot probability give 1/base.
        assert 4-d <= h0
        assert q**h0 * base == q**(h0 - (4-d)) * q**(len(row)-d)
    record = dict(q=q, r=r, J=0, alphabet=list(alphabet), checked=sum(stats.values()),
                  histogram=[dict(d=d, Y=bool(y), rho=dim, W=W, count=count,
                                  example=witnesses[d, y, dim, W])
                             for (d, y, dim, W), count in sorted(stats.items())],
                  cached_vectors=len(dp.vecs))
    if not all_schedules:
        return record
    # r=2. Every rotation by j slots maps J=0 to J=2j mod 7.
    schedules = 7**8
    Z = 7*sum(count*key[-1] for key, count in stats.items())
    good_schedules = 7*sum(count for key, count in stats.items() if key[0] == 4)
    good_words = base*good_schedules
    beta = 1-F(good_schedules, schedules)
    bad = 1-F(good_words, Z)
    assert 0 < beta <= bad < 1
    sched_tv = sum(7*c*abs(F(key[-1], Z) - F(1, schedules))
                   for key, c in stats.items())/2
    assert free_normalizer == sum(mass for _, _, mass in exact.masks(m, r))
    tilt = F(free_normalizer, 7**7)
    assert sched_tv <= tilt-1 and bad <= beta + tilt-1
    acceptance = F(Z, base*schedules)/tilt
    assert 0 < acceptance <= 1

    # Strict sampler uses one three-bit trial per free digit at k=1.
    plain = F(1, 8**8*base)
    extra = 1 - plain*good_words
    assert extra == (1-F(7, 8)**8) + F(7, 8)**8*beta
    strict_tv = (bad + (good_words-1)*abs(plain-F(1, Z)) + abs(plain+extra-F(1, Z)))/2
    assert strict_tv <= 1-F(7, 8)**8+beta+bad
    local = F((7*q**3)**2, Z)
    assert F(1, 7**6*q**8) <= local <= F(1, 7**6*q**4)
    record.update(schedules=schedules, good_schedules=good_schedules,
                  identities=Z, good_identities=good_words,
                  beta=str(beta), U_bad=str(bad), schedule_tv=str(sched_tv),
                  proposal_tilt=str(tilt), exact_trial_acceptance=str(acceptance),
                  strict_tv=str(strict_tv), strict_fallback=str(extra),
                  fixed_p_window=str(local))
    return record


def concat():
    m = law.Model(1, 1, 2)
    data = Data(2)
    words = [word for j in range(7)
             for word in data.returns(tuple((j+h) % 7 for h in range(7)))]
    assert len(set(words)) == 56
    rotated = set()
    shifted = set()
    offset_hist = Counter()
    identity = law.endpoint(m, ())
    for left, right in product(words, repeat=2):
        joined = left + right
        legal_offsets = []
        for j in range(7):
            rotation = joined[j:] + joined[:j]
            assert law.endpoint(m, rotation) == identity
            first_ok = law.endpoint(m, rotation[:7]) == identity
            assert first_ok == (law.endpoint(m, rotation[7:]) == identity)
            if first_ok:
                legal_offsets.append(j)
            rotated.add(rotation)
        equal = left[0][0] == right[0][0]
        if not equal:
            assert legal_offsets == [0]
        offset_hist[str((int(equal), len(legal_offsets)))] += 1
        for delta in range(2):
            changed = tuple((index, c ^ int(index == 0 and delta == 1)) for index, c in joined)
            assert data.evaluate(changed) == 0 and law.endpoint(m, changed) == identity
            assert law.endpoint(m, changed[:7])[2] == (delta,)
            assert changed not in shifted
            shifted.add(changed)
    assert len(shifted) == 2 * len(words)**2
    assert len(words)**2 <= len(rotated) <= 7*len(words)**2
    return dict(pairs=len(words)**2, shifted=len(shifted), some_p_window=len(rotated),
                same_initial_index_and_number_of_closed_offsets=offset_hist)


def repeated():
    # r=3 distinct initial offsets and repeated offsets, q=4 opposite shifts.
    m = law.Model(1, 1, 4)
    identity = law.endpoint(m, ())
    words = [law.word_from_free(m, law.complete(m, 1, h, ()), (h % 4, 1, 2))
             for h in range(7)]
    seen = set()
    for rows in product(words, repeat=3):
        for x, y in product(range(4), repeat=2):
            ds = (x, y, -x-y)
            shifted = tuple((i, (c + d*(i == 0)) % 4)
                            for row, d in zip(rows, ds, strict=True) for i, c in row)
            assert shifted not in seen
            seen.add(shifted)
            assert law.endpoint(m, shifted) == identity
            assert tuple(law.endpoint(m, shifted[7*j:7*j+7])[2][0]
                         for j in range(3)) == (x, y, (-x-y) % 4)
    assert len(seen) == 7**3 * 4**2
    return dict(triples=7**3, shifted=len(seen))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    payload = []
    for q in (2, 4):
        dp = CachedDataDP(q)
        payload.append(check(q, dp, 2, True))
        payload.append(check(q, dp, 3, False))
    emit(dict(checks=payload, two=concat(), three=repeated()))
