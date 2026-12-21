"""Exact finite checks of the history frame bounds in Q169."""

import json
from fractions import Fraction
from itertools import product


def toeplitz(b, p, k, bits, offset):
    out = offset
    for i, j in product(range(k), range(p)):
        out ^= ((b >> j) & (bits >> (i - j + p - 1)) & 1) << i
    return out


def transform(vec, seed):
    d = len(vec)
    sign, shift = divmod(seed, d)
    return tuple((-1)**((j & sign).bit_count()) * vec[(j-shift) % d] for j in range(d))


def dot(v, w):
    return sum(a * b for a, b in zip(v, w, strict=True))


def check_average():
    cases = trials = 0
    p = 2
    for k in (0, 1, 2):
        d = 2**k
        for b, c in product(range(4), repeat=2):
            h = tuple(1 + b - i * i for i in range(d))
            g = tuple(2 - c * i for i in range(d))
            total = count = 0
            seeds = product(range(1 << (p + 2*k - 1)), range(d*d))
            for bits, offset in seeds:
                hh = transform(h, toeplitz(b, p, 2*k, bits, offset))
                gg = transform(g, toeplitz(c, p, 2*k, bits, offset))
                y = dot(hh, gg)
                if b == c:
                    assert y == dot(h, g)
                total += y*y
                count += 1
            if b != c:
                assert d * total == count * dot(h, h) * dot(g, g)
            cases += 1
            trials += count
    return cases, trials


def rank(rows):
    basis = {}
    for row in rows:
        a = list(map(Fraction, row))
        for i in range(len(a)):
            x = a[i]
            if not x:
                continue
            if i not in basis:
                basis[i] = [y / x for y in a]
                break
            a = [y - x * t for y, t in zip(a, basis[i], strict=True)]
    return len(basis)


def profile(values):
    width = len(values).bit_length() - 1
    assert len(values) == 1 << width
    ranks = []
    for cut in range(1, width):
        stride = 1 << (width-cut)
        ranks.append(rank(values[j:j+stride] for j in range(0, len(values), stride)))
    return ranks


def check_other_cut():
    # Two-bit labels b,c with two inner bits u,v. Center after b,u.
    basis = [(1, 0), (0, 1)]
    old, new = [], []
    for b, u, v, c in product(range(4), range(2), range(2), range(4)):
        old.append(Fraction(2**b, 2**c) * int(u == v))
        new.append(dot(transform(basis[u], b), transform(basis[v], c)))
        if b == c:
            assert old[-1] == new[-1]
    assert dot(old, old) > dot(new, new)
    assert max(profile(old)) == 2
    assert profile(new)[2] == 2 and profile(new)[1] == 4
    return {"ranks_before": profile(old), "ranks_after": profile(new),
            "mass_before": str(dot(old, old)), "mass_after": str(dot(new, new))}


def check_initial():
    cases = 0
    for a, b in product(range(9), repeat=2):
        labels = (a*b, (8-a)*(8-b))
        misses = a*(8-b) + (8-a)*b
        assert sum(labels) + misses == 64
        if not misses:
            continue
        mu = min(Fraction(1), Fraction(misses * 8, 3 * 64))
        d = 1
        while d < 32/mu:
            d *= 2
        upper = sum(labels) * (1 + Fraction(4, d))
        assert upper <= 64*(1 - mu/4)
        cases += 1
    return cases


if __name__ == "__main__":
    pairs, trials = check_average()
    print(json.dumps({
        "label_pairs": pairs,
        "signed_permutation_trials": trials,
        "initial_nonempty_misses": check_initial(),
        "neighbor_rank_example": check_other_cut(),
    }, indent=2))
