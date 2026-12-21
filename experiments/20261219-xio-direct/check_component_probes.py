"""Q134 finite checks: unpowered faults, split components, mixed simple groups."""

from collections import Counter
from itertools import product
import json

from check_exact_probes import comm, evaluate, inv, mul, perm, probe, separate, word_inverse


def conjugate(g, p):
    return mul(mul(g, p), inv(g))


def difference(a, b):
    return sum(x != y for x, y in zip(a, b))


def unpowered(counts):
    for flags in product((False, True), repeat=6):
        v = perm(16, *((i, 8+i) for i, move in enumerate(flags) if move))
        clean = mul(probe(v, [0], 8), probe(v, [1], 8))
        assert clean == (perm(16, (3, 0, 4), (11, 8, 12)) if flags[0] else perm(16))
        faulty = probe(v, [0, 1], 8)
        assert difference(clean, faulty) <= 18
        counts["two_row_trials"] += 1
        counts["changed_trials"] += faulty != clean


def restriction(p, indices):
    local = {x: j for j, x in enumerate(indices)}
    return tuple(local[p[x]] for x in indices)


def components(counts):
    # One bad permutation may move entire rows. Conjugated triples need
    # not link those rows, and can link only a proper subset of them.
    swap_rows = perm(24, *((i, i+8) for i in range(8)))
    e = perm(24, *((j, j+6, j+7) for j in (0, 8, 16)))
    d = perm(24, *((j+3, j+1, j+2) for j in (0, 8, 16)))
    for bits in product((False, True), repeat=3):
        true = [8*i for i, on in enumerate(bits) if on]
        good = perm(24, *((j+3, j, j+4) for j in true))
        target = perm(24, *((j, j+1, j+6) for j in true))
        for defect in (perm(24), perm(24, (1, 17)), perm(24, (2, 20))):
            bad = mul(defect, swap_rows)
            trials = (good, bad, good)
            parts = [set(range(i, i+8)) for i in (0, 8, 16)]
            for a in trials:
                for j in (0, 8, 16):
                    image = {a[j+3], a[j+1], a[j+2]}
                    joined = set.union(*(part for part in parts if part & image))
                    parts = [part for part in parts if not part & image] + [joined]
            for part in parts:
                indices = sorted(part)
                votes = Counter(restriction(comm(conjugate(a, d), e), indices)
                                for a in trials)
                assert votes[restriction(target, indices)] >= 2
                counts["proper_components"] += len(part) < 24
                counts["raw_noninvariance"] += {bad[x] for x in part} != part
                counts["component_votes"] += 1
    assert counts["raw_noninvariance"] > 0


def generated(gs):
    pending = [perm(len(gs[0]))]
    seen = set(pending)
    while pending:
        p = pending.pop()
        for g in gs:
            q = mul(p, g)
            if q not in seen:
                seen.add(q)
                pending.append(q)
    return len(seen)


def mixed_merge(counts):
    # A5 and A6 stand in for the larger simple groups. The third tuple
    # generates jointly, but neither child generates on its own.
    a = perm(5, (0, 1, 2))
    b = perm(5, (0, 3, 4))
    c = perm(6, (0, 1, 2, 3, 4))
    d = perm(6, (0, 1, 5))
    i, j = perm(5), perm(6)
    tuples = [(a, b, a, i, i, i), (j, j, j, c, d, d), (a, a, i, b, b, i)]
    for gs, size, winners in zip(tuples, (60, 360, 60), ((1, 0), (0, 1), (0, 0))):
        assert generated(gs) == size
        assert tuple(generated(gs[t:t+2]) == size for t in (0, 3)) == winners
    word = ()
    for k, (x, y, z) in enumerate(((0, 1, 2), (0, 1, 5))):
        good = tuples[k]
        rivals = [r for h, r in enumerate(tuples) if h != k]
        m = len(good[0])
        u, v = sorted(set(range(m)) - {x, y, z})[:2]
        left = separate(good, rivals[0], perm(m, (x, y, u)))
        right = separate(good, rivals[1], perm(m, (x, z, v)))
        assert left and right
        word += left + right + word_inverse(left) + word_inverse(right)
    for gs, value in zip(tuples, (a, d, i)):
        assert evaluate(gs, word) == value
        flip = perm(len(value), (0, 1))
        assert evaluate([conjugate(flip, g) for g in gs], word) == conjugate(flip, value)
        counts["merge_prescriptions"] += 1
    # No prescription on this tuple: every coordinate stays in its
    # proper subgroup, so even a nonidentity output cannot win.
    loser = (a, i, a, i, a, i)
    assert generated((*loser, evaluate(loser, word))) == 3
    counts["merge_word_length"] = len(word)


if __name__ == "__main__":
    counts = Counter()
    unpowered(counts)
    components(counts)
    mixed_merge(counts)
    print(json.dumps(counts, sort_keys=True, indent=2))
