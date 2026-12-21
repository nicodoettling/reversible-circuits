"""Forward algebra for Q240. All 4-column lists in 4 dimensions."""
from collections import Counter, defaultdict
from itertools import product
import json

from check_one_multiplexer import project


def pair_columns(u, v, d):
    return tuple((u if v >> i & 1 else 0) ^ (v if u >> i & 1 else 0)
                 for i in range(d))


def add(a, b):
    return tuple(x ^ y for x, y in zip(a, b, strict=True))


def canonical(cols, width):
    out = []
    for _ in range(width):
        if not any(cols):
            out.append((0, 0))
            continue
        i = next(i for i, col in enumerate(cols) if col)
        j = (cols[i] & -cols[i]).bit_length() - 1
        assert j > i
        u, v = cols[i], cols[j]
        out.append((u, v))
        cols = add(cols, pair_columns(u, v, len(cols)))
        assert cols[i] == cols[j] == 0
    assert not any(cols)
    return tuple(out)


def quadratic(cols, linear):
    tab = 0
    for i, col in enumerate(cols):
        for j in range(i+1, len(cols)):
            if (col >> j) & 1:
                tab ^= linear[1 << i] & linear[1 << j]
    return tab


def main():
    d = 4
    space = range(1 << d)
    linear = [sum(((x & a).bit_count() & 1) << x for x in space) for a in space]
    forms = {(u, v): pair_columns(u, v, d) for u, v in product(space, repeat=2)}
    canonical_records = {}
    fibers = defaultdict(Counter)
    ranks = Counter()
    # Full evaluation grid, fixed nonzero error and one additional control.
    error = 0b100010
    helper = 0b1100111000010100
    cols = [linear[1 << i] for i in range(d)] + [helper]
    for u, v, s, t in product(space, repeat=4):
        left, right = forms[u, v], forms[s, t]
        polar = add(left, right)
        raw = (linear[u] & linear[v]) ^ (linear[s] & linear[t])
        diag = (u & v) ^ (s & t)
        assert raw == quadratic(polar, linear) ^ linear[diag]
        pairs = canonical(polar, 2)
        direct = 0
        for p, q in pairs:
            direct ^= linear[p] & linear[q]
        desired = project(raw ^ error, cols)
        correction = (direct ^ error) ^ project(direct ^ error, cols)
        assert direct ^ correction ^ error == desired
        record = pairs, correction, error
        assert canonical_records.setdefault(polar, record) == record
        rank = 2 * sum(p != 0 for p, _ in pairs)
        ranks[rank] += 1
        if rank == 4:
            # Distinct half-spaces are represented by their alternating
            # forms, not by a choice of basis inside either half.
            fibers[polar][left, right] += 1
    assert len(canonical_records) == 64
    assert ranks[4] == 20160 and len(fibers) == 28
    for counter in fibers.values():
        assert len(counter) == 20 and set(counter.values()) == {36}
        for left, right in counter:
            assert counter[right, left] == 36 and left != right
            a, b = canonical(left, 1)[0]
            c, e = canonical(right, 1)[0]
            h, k = {0, a, b, a ^ b}, {0, c, e, c ^ e}
            assert len(h) == len(k) == 4 and h.intersection(k) == {0}
    print(json.dumps({"rank_counts": dict(sorted(ranks.items())),
                      "canonical_records": len(canonical_records),
                      "nonsingular_forms": len(fibers),
                      "ordered_decompositions_per_form": 20,
                      "ordered_frames_per_decomposition": 36,
                      "forward_assignments": sum(ranks.values())},
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
