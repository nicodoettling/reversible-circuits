"""Finite arithmetic for Q187. No assumption or security testing."""

import json
from fractions import Fraction as Q
from itertools import product

from word_filter import (act, alphabet, compress, constant, extract, score,
                         search, select)


def value(word, x):
    for g in reversed(word):
        x = act(x, g)
    return 1-2*(x >> 2)


def table(mask):
    return [(-1)**((x >> 2) ^ ((mask >> (x & 3)) & 1)) for x in range(8)]


def score_direct(word, truth):
    return Q(sum(value(word, x)*t for x, t in enumerate(truth)), 8)


def full_gate():
    letters = alphabet(3)
    count = lookups = 0
    for m in range(16):
        truth = table(m)
        s = score(3, truth, 3, letters)
        total = 0
        for path in product(range(len(letters)), repeat=3):
            word = [letters[i] for i in reversed(path)]
            expected = score_direct(word, truth)
            assert s.value(path) == expected
            total += expected**2
            count += 1
        assert s.norm2() == total
        if total:
            path = extract(constant(3, len(letters)), s, Q(1, 16))
            assert path and s.value(path)**2 * len(letters)**3 >= total
            lookups += 1
    return {"paths": count, "extractions": lookups}


def fits():
    letters = [None, (2, 0), (2, 1), (2, 2), (2, 3)]
    h = 4
    paths = list(product(range(len(letters)), repeat=h))
    exact_pass = checked = truncated = 0
    scores = []
    p = Q(1, 5)
    for m in range(16):
        truth = table(m)
        s = score(3, truth, h, letters)
        true = [score_direct([letters[i] for i in reversed(w)], truth) for w in paths]
        assert max(true) == 1
        packed, full = compress(s, 16)
        assert full and [packed.value(w) for w in paths] == true
        b, full = compress(s, 1, 7, Q(len(paths), 16))
        actual = [b.value(w) for w in paths]
        assert sum(x*x for x in actual) == b.norm2() <= Q(len(paths), 16)
        checked += len(paths)
        truncated += not full
        answer = search(3, truth, h, 16, p, gates=letters, exact=True)
        assert answer is not None and abs(score_direct(answer, truth)) >= 4*p
        exact_pass += 1
        # Fixed points in the grid, not a random trial of the error bound.
        outcomes = []
        for cap in (1, 2):
            for level in (0, 3):
                answer = search(3, truth, h, cap, p, gates=letters,
                                rounds=4, precision=12,
                                draw=lambda bits: level << (bits-2))
                ok = answer is not None
                if ok:
                    assert abs(score_direct(answer, truth)) >= 4*p
                outcomes.append(int(ok))
        scores.append(outcomes)
    assert truncated
    return {"paths_per_representation": checked, "rank_losses": truncated,
            "exact_search_successes": exact_pass,
            "damped_successes_by_cap_and_tape": [sum(s) for s in zip(*scores)]}


def grid():
    count = 0
    for j in (3, 5, 7):
        size = 1 << j
        for z in [Q(i, 8) for i in range(-48, 49)]:
            for u in range(j+1):
                width = Q(1, 1 << u)
                hit = sum(abs(z+1+Q(i, size)) < width for i in range(size))
                assert Q(hit, size) <= 2*width + Q(1, size)
                count += 1
    # The first eligible one-dimensional basis must be exchanged.
    chosen, coeff, exact = select([[1, 3], [3, 9]], 1)
    assert exact and chosen == [1] and coeff == [[Q(1, 3)], [1]]
    return count


if __name__ == "__main__":
    print(json.dumps({"score": full_gate(), "fits": fits(), "tails": grid()},
                     sort_keys=True, indent=2))
