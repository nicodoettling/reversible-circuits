"""Tiny exact checks for local-graphs.md, not a gate implementation."""

from collections import Counter
from itertools import combinations, permutations, product
from math import factorial
import json


def project(x, forms):
    return sum(((x & f).bit_count() & 1) << j for j, f in enumerate(forms))


def independent(forms):
    pivots = {}
    keep = []
    for f in forms:
        a = f
        while a:
            p = a.bit_length()
            if p not in pivots:
                pivots[p] = a
                keep.append(f)
                break
            a ^= pivots[p]
    return tuple(keep)


def learn(points, width, d):
    # Patterns absorb offsets and dependent forms. Bits of masks name assignments.
    universe = range(1 << width)
    basis = {}
    tests = []
    for forms in combinations(range(1, 1 << width), d):
        if independent(forms) != forms:
            continue
        images = {project(x, forms) for x in points}
        v = sum(1 << x for x in universe if project(x, forms) not in images)
        while v:
            p = v.bit_length()
            if p not in basis:
                basis[p] = v
                tests.append((forms, images))
                break
            v ^= basis[p]
    closure = {x for x in universe if all(project(x, f) in a for f, a in tests)}
    return tests, closure


def choose_prefix(items, order, t):
    used = ()
    chosen = []
    for j in order[:t]:
        new = used + items[j]
        if independent(new) != new:
            break
        used = new
        chosen.append(j)
    live = [i for i, b in enumerate(items) if independent(used + b) == used + b]
    return chosen, live


def check_prefix():
    # All families of up to six distinct lines/planes on a small list, all orders.
    pool = [(1,), (2,), (3,), (4,), (1, 2), (2, 4), (3, 5)]
    cases = orders = 0
    for m in range(1, 7):
        for items in combinations(pool, m):
            for t in (1, 2, 3):
                good = 0
                for order in permutations(range(m)):
                    chosen, live = choose_prefix(items, order, t)
                    good += len(chosen) == t or 4 * t * (m - len(live)) >= m
                    orders += 1
                assert 2 * good >= factorial(m)
                cases += 1
    # The small cases above have m <= 4t when t >= 2. Include nontrivial
    # progress thresholds with duplicated lines and many independent items.
    for m in (13, 19, 25):
        for bundle in (1, 3, 5):
            items = [(1 << (i // bundle),) for i in range(m)]
            t = 3
            good = total = 0
            for order in permutations(range(m), t):
                chosen, live = choose_prefix(items, order, t)
                good += len(chosen) == t or 4 * t * (m - len(live)) >= m
                total += 1
            assert 2 * good >= total
            cases += 1
            orders += total
    return dict(cases=cases, orders=orders)


def enumerate_labels(points, tests, d, g, counts, last_rank=None):
    """Follow all valid index paths. Positions on the affine fiber are explicit."""
    if not points:
        return []
    origin = min(points)
    directions = independent(x ^ origin for x in sorted(points))
    assert len(points) == 1 << len(directions)
    active = []
    for forms, valid in tests:
        values = {project(x, forms) for x in points}
        accept = values & valid
        if not accept:
            counts["infeasible"] += 1
            return []
        if accept != values:
            coeff = [project(f, directions) for f in forms]
            chosen = independent(coeff)
            selected = tuple(forms[coeff.index(b)] for b in chosen)
            patterns = sorted({project(x, selected) for x in points
                               if project(x, forms) in valid})
            assert 0 < len(patterns) < 1 << len(chosen)
            active.append((chosen, selected, patterns))
    if not active:
        counts["all_free"] += 1
        return sorted(points)
    rank = max(len(a[0]) for a in active)
    assert rank < (d + 1 if last_rank is None else last_rank)
    # A maximal independent list; the rank progress does not need a specific order.
    selected = []
    used = ()
    for item in active:
        if independent(used + item[0]) == used + item[0]:
            used += item[0]
            selected.append(item)
    if len(selected) < g:
        counts["small"] += 1
        forms = tuple(f for item in selected for f in item[1])
        return [v for i in range(1 << len(forms)) for v in enumerate_labels(
            {x for x in points if project(x, forms) == i}, tests, d, g, counts, rank)]
    counts["large"] += 1
    selected = selected[:g]
    codes = []
    p = 1 << d
    for offset in range(0, len(selected), p):
        group = selected[offset:offset + p]
        bits = sum(len(item[0]) for item in group)
        if len(group) == p:
            words = list(product(*(item[2] for item in group)))
            assert len(words) <= 1 << (bits - 1)
            counts["saved_bits"] += 1
        else:
            words = list(product(*(range(1 << len(item[0])) for item in group)))
        codes.append(words)
    answer = []
    for chunks in product(*codes):
        code = sum(chunks, ())
        for x in points:
            if all(project(x, item[1]) == value for item, value in zip(selected, code)):
                if all(project(x, f) in a for f, a in tests):
                    answer.append(x)
    return answer


def check_fibers():
    counts = Counter()
    closures = Counter()
    for perm in permutations(range(4)):
        records = {x + (y << 2) for x, y in enumerate(perm)}
        for d in (1, 2, 3):
            tests, closure = learn(records, 4, d)
            closures[(d, len(closure))] += 1
            assert records <= closure
            for f in (1, 2, 3):
                for h in (4, 8, 12):
                    for tag in range(4):
                        points = {x for x in range(16) if project(x, (f, h)) == tag}
                        for g in (1, 2, 3):
                            got = enumerate_labels(points, tests, d, g, counts)
                            assert sorted(got) == sorted(points & closure)
                            counts["fibers"] += 1
    # Affine inputs allow a product relation even at arity two.
    records = {x + ((x ^ (4 if x & 3 == 3 else 0)) << 3) for x in range(8)}
    two = learn(records, 6, 2)[1]
    tests, three = learn(records, 6, 3)
    assert records == two == three
    long_toggle = {x + ((x ^ (8 if x & 7 == 7 else 0)) << 4) for x in range(16)}
    wider = learn(long_toggle, 8, 2)[1]
    assert long_toggle < wider
    for f in combinations(range(6), 3):
        for tag in range(8):
            points = {x for x in range(64) if project(x, [1 << i for i in f]) == tag}
            for g in (1, 2, 3):
                got = enumerate_labels(points, tests, 3, g, counts)
                assert sorted(got) == sorted(points & records)
                counts["fibers"] += 1
    # Four independent disallow-11 tests: one full group for D=2, with free tail.
    tests = [((1 << j, 2 << j), {0, 1, 2}) for j in range(0, 8, 2)]
    got = enumerate_labels(set(range(512)), tests, 2, 4, counts)
    assert sorted(got) == [x for x in range(512) if not (x & (x >> 1) & 85)]
    assert len(got) == 162
    return dict(counts=dict(counts), group_outputs=len(got),
                two_wire_closures={f"D{d}_size{m}": c for (d, m), c in closures.items()},
                toffoli_closures=[len(two), len(three)], three_control_D2_size=len(wider))


if __name__ == "__main__":
    print(json.dumps(dict(prefix=check_prefix(), labels=check_fibers()),
                     indent=2, sort_keys=True))
