"""Exhaustive small transport and restriction identities, not a sampler test."""

from collections import Counter
from itertools import permutations, product
import json


def mode(values):
    hist = Counter(values)
    return min(hist, key=lambda v: (-hist[v], v))


def act(table, action, h):
    # Layout: state a, controls x,y. Bit h is read. Two states.
    return tuple(table[(a ^ action[(t >> h) & 1][0]) * 4 + t]
                 ^ action[(t >> h) & 1][1 + a]
                 for a in range(2) for t in range(4))


def distance(a, b):
    return sum(x != y for x, y in zip(a, b))


def step(a, b, h):
    actions = []
    for v in range(2):
        opts = []
        for flip in range(2):
            errors = 0
            shifts = []
            for s in range(2):
                diffs = [a[s*4 + t] ^ b[(s ^ flip)*4 + t]
                         for t in range(4) if (t >> h) & 1 == v]
                shifts.append(mode(diffs))
                errors += sum(d != shifts[-1] for d in diffs)
            opts.append((errors, (flip, *shifts)))
        actions.append(min(opts))
    return sum(e for e, _ in actions), tuple(p for _, p in actions)


def fix_x(table, v):
    return tuple(table[t ^ (t & 1) ^ v] for t in range(8))


def two_controls(out):
    zero = (0,) * 8
    letters = list(product(range(2), range(4), range(4)))
    hidden = set()
    for tail in product(range(4), repeat=4):
        b = tuple(tail[i >> 1] for i in range(8))
        for action in product(letters, repeat=2):
            hidden.add(act(b, action, 0))
    out["distinct_hidden_tables"] = len(hidden)
    # Exact distance to the entire latent class under whole-row errors.
    dist = dict.fromkeys(hidden, 0)
    queue = list(hidden)
    for table in queue:
        for j in range(8):
            for d in (1, 2, 3):
                other = table[:j] + (table[j] ^ d,) + table[j+1:]
                if other not in dist:
                    dist[other] = dist[table] + 1
                    queue.append(other)
    assert len(dist) == 4**8
    for table, best in dist.items():
        candidates = []
        for v in range(2):
            anchor = fix_x(table, v)
            err, op = step(table, anchor, 0)
            assert step(anchor, zero, 1)[0] == 0
            assert err == distance(table, act(anchor, op, 0))
            candidates.append(err)
        assert best <= min(candidates) <= 3 * best
        assert (min(candidates) == 0) == (table in hidden)
        out["all_tables"] += 1
        out["exact_optimal_anchor"] += int(best == min(candidates))


def revisit(out):
    # a,x,y single bits. A literal restriction of xy never involves a.
    zero = (0,) * 8
    target = tuple((t & 1) & (t >> 1) for t in range(8))
    restrictions = {zero, target}
    for u, v in product((0, 1, None), repeat=2):
        restrictions.add(tuple(((t & 1) if u is None else u)
                               & (((t >> 1) & 1) if v is None else v)
                               for t in range(8)))
    for b in restrictions - {target}:
        assert all(step(target, b, h)[0] > 0 for h in range(2))
    ay = tuple((t >> 2) & (t >> 1) for t in range(8))
    shear = tuple(v ^ w for v, w in zip(target, ay))
    assert step(target, shear, 1)[0] == 0
    assert step(shear, ay, 0)[0] == 0
    assert step(ay, zero, 1)[0] == 0
    out["restriction_neighbors_blocked"] = len(restrictions) - 1
    out["shear_path_length"] = 3


def align(rows):
    # Recover the relative translations by unique alignments of >=3 values.
    n = len(rows)
    sets = list(map(set, rows))
    links = [[] for _ in rows]
    for a in range(n):
        for b in range(a):
            hist = Counter(x ^ y for x in sets[a] for y in sets[b])
            labels = [v for v, k in hist.items() if k >= 3]
            if len(labels) == 1:
                links[a].append((b, labels[0]))
                links[b].append((a, labels[0]))
    offsets = {0: 0}
    queue = [0]
    for a in queue:
        for b, d in links[a]:
            if b not in offsets:
                offsets[b] = offsets[a] ^ d
                queue.append(b)
            assert offsets[b] == offsets[a] ^ d
    if len(offsets) < n:
        return False
    cols = list(zip(*[[v ^ offsets[a] for v in row] for a, row in enumerate(rows)]))
    return all(sorted(col) == sorted(cols[0]) for col in cols)


def alignment(out):
    n = 5
    profiles = (0, 1, 2, 4, 8)
    # Each a sees only 4 of 5 profiles. Neighboring sets share three.
    for perm in permutations(range(n)):
        for shifts in product(range(2), repeat=n):
            rows = [[profiles[perm[(a + x) % n]] ^ (shifts[a] * (a + 9))
                     for x in range(4)] for a in range(n)]
            assert align(rows)
            out["aligned_without_full_orbit"] += 1
    assert not align([[i ^ x for x in range(4)] for i in range(4)])
    out["ambiguous_alignment_rejected"] = True


def fibers(out):
    # L,A,R have one bit each. Construct every exact two-factor table,
    # then all single output swaps. The extracted vertex uses P only.
    counts = Counter()
    for front, back in product(permutations(range(4)), repeat=2):
        prefix = tuple(2 * front[x >> 1] + x % 2 for x in range(8))
        suffix = tuple((x & 4) + back[x % 4] for x in range(8))
        exact = tuple(suffix[y] for y in prefix)
        for i, j in [(0, 0), *((i, j) for i in range(8) for j in range(i))]:
            p = list(exact)
            p[i], p[j] = p[j], p[i]
            costs = 0
            for b, c in product(range(2), repeat=2):
                group = [w for w in range(4) if (p[2*w+b] >> 2) == c]
                if len(group) != 2:
                    counts["fiber_adjustments"] += 1
                group.extend(w for w in range(4) if w not in group)
                z = [(y & 4) + p[2*group[(y >> 1) & 1] + y % 2] % 4
                     for y in range(8)]
                costs += min(sum(z[y ^ flip] != suffix[y] for y in range(8))
                             for flip in (0, 2))
            assert costs <= 4 * 3 * distance(exact, p)
            counts["exact_fibers" if i == j else "perturbed_fibers"] += 1
    out.update(counts)


if __name__ == "__main__":
    counts = Counter()
    two_controls(counts)
    revisit(counts)
    alignment(counts)
    fibers(counts)
    print(json.dumps(counts, sort_keys=True, indent=2))
