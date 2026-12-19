"""Exact small arithmetic checks for Q5. No cryptographic primitives."""

import itertools
import json
import math
from functools import reduce
from operator import xor


def subsets(n, limit):
    for k in range(min(limit, n) + 1):
        for chosen in itertools.combinations(range(n), k):
            yield sum(1 << i for i in chosen)


def indices(mask):
    return [i for i in range(mask.bit_length()) if (mask >> i) & 1]


def parity(items):
    return reduce(xor, items, 0)


def eval_form(form, value):
    return parity(int(term & value == term) for term in form)


def det(rows):
    a = rows.copy()
    for i in range(len(a)):
        j = next((j for j in range(i, len(a)) if (a[j] >> i) & 1), None)
        if j is None:
            return 0
        a[i], a[j] = a[j], a[i]
        for j in range(i + 1, len(a)):
            if (a[j] >> i) & 1:
                a[j] ^= a[i]
    return 1


def mixed(forms):
    size = 2 * len(forms)
    mats = []
    for form in forms:
        a = [0] * size
        for edge in form:
            i, j = indices(edge)
            a[i] ^= 1 << j
            a[j] ^= 1 << i
        mats.append(a)
    out = 0
    for select in range(1 << len(mats)):
        rows = [parity(mats[i][j] for i in indices(select)) for j in range(size)]
        out ^= det(rows)
    return out


def multilinear(forms, free):
    # Coefficient in the ordinary product, without reducing repeated powers.
    rest = len(free)
    polys = []
    for f in forms:
        parts = [set(), set(), set()]
        for t in f:
            mono = sum(1 << j for j, i in enumerate(free) if (t >> i) & 1)
            parts[mono.bit_count()].symmetric_difference_update([mono])
        polys.append(parts)
    answer = 0
    for deg in itertools.product(range(3), repeat=len(forms)):
        if sum(deg) != rest or any(not p[j] for p, j in zip(polys, deg)):
            continue
        quads = []
        dummy = rest
        for p, j in zip(polys, deg):
            if j == 2:
                quads.append(p[2])
            if j == 1:
                quads.append({term | (1 << dummy) for term in p[1]})
                dummy += 1
        assert dummy == 2 * len(quads)
        answer ^= mixed(quads)
    return answer


def coeff(forms, n):
    s = 2 * len(forms) - n
    if s < 0:
        return 0
    # In small examples the excess can exceed the ambient dimension.
    s = min(s, n)
    w = [0] * (s + 1)
    for j in reversed(range(s + 1)):
        w[j] = 1 ^ parity(
            (math.comb(n - j, k - j) & 1) & w[k] for k in range(j + 1, s + 1)
        )
    result = 0
    for repeat in subsets(n, s):
        if not w[repeat.bit_count()]:
            continue
        free = indices(((1 << n) - 1) ^ repeat)
        for v in range(1 << repeat.bit_count()):
            zeroes = sum(
                1 << i for j, i in enumerate(indices(repeat)) if not ((v >> j) & 1)
            )
            result ^= multilinear(
                [[t for t in f if not (t & zeroes)] for f in forms], free
            )
    return result


def direct(forms, n):
    return parity(int(all(eval_form(f, x) for f in forms)) for x in range(1 << n))


def check_coeffs():
    out = {}
    for n, count in [(0, 0), (1, 1), (2, 1), (3, 2), (4, 2), (5, 3), (6, 3), (7, 3)]:
        mons = list(subsets(n, 2))
        if n <= 3:
            pool = [[mons[i] for i in indices(j)] for j in range(1 << len(mons))]
        else:
            pool = [[m] for m in mons] + [mons, mons[::2], mons[2::3]]
        ones = checked = 0
        for forms in itertools.combinations_with_replacement(pool, count):
            actual = coeff(forms, n)
            assert actual == direct(forms, n), (n, forms)
            checked += 1
            ones += actual
        out[f"{n}_variables_{count}_factors"] = dict(checked=checked, odd=ones)
    return out


def check_tables():
    # Coordinates are lists of squarefree monomial masks, including 0 for 1.
    charts = [
        (3, [[1], [2], [4, 3]]),
        (4, [[1, 6], [2], [4], [8, 3, 5]]),
        (4, [[1, 2, 9], [4, 0], [8, 6]]),
        (4, [[1, 2], [4], [6]]),
    ]
    total = 0
    slots = [0, 0, 0]
    for n, q in charts:
        width = len(q)
        for filters in [[], [[0, 1]], [[2, 4]]]:
            c = {}
            for s in range(1 << width):
                factors = [f + [0] for i, f in enumerate(q) if not ((s >> i) & 1)]
                c[s] = coeff(filters + factors, n)
            for z in range(1 << width):
                exact = parity(
                    int(all(eval_form(f, t) for f in filters))
                    for t in range(1 << n)
                    if sum(eval_form(f, t) << i for i, f in enumerate(q)) == z
                )
                for lo in range(width + 1):
                    for hi in range(lo, width + 1):
                        low = parity(c[s] for s in c if s & z == s and s.bit_count() < lo)
                        slots[0] += 1
                        if z.bit_count() > hi:
                            rem = parity(c[s] for s in c if s & z == s and s.bit_count() >= lo)
                            slots[1] += 1
                        else:
                            rem = parity(
                                c[z ^ a] for a in subsets(width, hi - lo)
                                if a & z == a and (z ^ a).bit_count() >= lo
                            )
                            slots[2] += 1
                        assert (low ^ rem) == exact
                        total += 1
    return dict(checks=total, low=slots[0], exceptional=slots[1], ordinary=slots[2])


def check_price():
    beta = 1e-6
    terms = [v * math.log2(math.e * u / v) for u, v in
             ((1 + beta, .015), (1.012, .011), (1, .022))]
    caps = [.114, .089, .154]
    assert all(t < cap for t, cap in zip(terms, caps))
    tails = [1 + beta - 2 * h * h / ((1 + beta) * math.log(2)) for h in (.005, .009)]
    assert max(tails) < 1 - 60 * beta
    return dict(subset_bounds=terms, tail_bounds=tails,
                high_band_cap=sum(caps) + .011 + .022 + .506)


if __name__ == "__main__":
    print(json.dumps(dict(coefficients=check_coeffs(), queries=check_tables(),
                          exponents=check_price()), indent=2))
