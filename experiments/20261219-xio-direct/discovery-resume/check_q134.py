"""Independent finite regressions for Q134. No imports from the author checks."""

import json
from collections import Counter, deque
from itertools import combinations, permutations, product
from math import factorial


def cyc(n, *labels):
    p = list(range(n))
    for i, j in zip(labels, labels[1:] + labels[:1]):
        p[i] = j
    return tuple(p)


def compose(*ps):
    p = ps[-1]
    for x in reversed(ps[:-1]):
        p = tuple(x[i] for i in p)
    return p


def inverse(p):
    return tuple(map(p.index, range(len(p))))


def conj(p, q):
    return compose(p, q, inverse(p))


def comm(p, q):
    return compose(conj(p, q), inverse(q))


def blocks(edges):
    parts = [{i} for i in range(4)]
    for edge in edges:
        meet = [s for s in parts if s.intersection(edge)]
        parts = [s for s in parts if s not in meet] + [set.union(*meet)]
    return {frozenset(s) for s in parts}


def forests(stats):
    pairs = list(combinations(range(4), 2))
    cases = []
    for flags in product(range(2), repeat=len(pairs)):
        edges = [e for e, flag in zip(pairs, flags) if flag]
        kept = []
        for e in edges:
            if blocks(kept + [e]) != blocks(kept):
                kept.append(e)
        solutions = sum(all(c[x] == c[y] for x, y in edges)
                        for c in product(range(2), repeat=4))
        assert solutions == 2 ** (4-len(kept))
        cases.append((edges, kept))
        stats["one_bit_graphs"] += 1
    for first, second in product(cases, repeat=2):
        # Arbitrary extra marks at endpoints 1 and 2, also across trials.
        marks = ({0}, {1, 2}, {2, 0}, {3})
        full = [marks[x] | marks[y] for x, y in first[0]+second[0]]
        kept = [marks[x] | marks[y] for x, y in first[1]+second[1]]
        assert blocks(full) == blocks(kept)
        stats["forest_pairs"] += 1


def trial(v, starts):
    def row(*labels):
        return compose(*(cyc(16, *(i+x for x in labels)) for i in starts))
    inner = comm(conj(v, row(0, 1, 2)), row(0, 3, 4))
    return compose(row(3, 0, 4), inverse(comm(inner, row(3, 4, 5))))


def raw(stats):
    # All cross-row matchings of up to three pairs. No alignment of
    # labels, truth bits or external images between the two rows.
    for size in range(4):
        for left in combinations(range(8), size):
            for right in permutations(range(8, 16), size):
                v = compose(cyc(16), *(cyc(16, x, y) for x, y in zip(left, right)))
                ideal = []
                for i in (0, 8):
                    g = cyc(16, i+3, i, i+4) if v[i] != i else cyc(16)
                    assert trial(v, [i]) == g
                    ideal.append(g)
                diff = sum(a != b for a, b in zip(trial(v, [0, 8]), compose(*ideal)))
                assert diff <= 18
                stats["raw_matchings"] += 1
                stats["faulty"] += diff > 0
                stats["max_disagreement"] = max(stats["max_disagreement"], diff)


def source_hash(stats):
    # Source row 2 contributes a crossing triple to the component
    # of rows 0,1. Hash injectivity just on 0,1 would not isolate it.
    triples = [cyc(24, i+3, i+1, i+2) for i in (0, 8, 16)]
    d = compose(*triples)
    e = compose(*(cyc(24, i, i+6, i+7) for i in (0, 8, 16)))
    bad = compose(cyc(24, 1, 9), *(cyc(24, i, i+16) for i in (1, 2, 3)))
    comp = set(range(16))
    assert {bad[i] for i in comp} != comp
    support = lambda p: {i for i in comp if p[i] != i}
    assert [support(conj(bad, t)) for t in triples] == [set(), {1, 10, 11}, {2, 3, 9}]
    for bits in product(range(2), repeat=3):
        good = compose(cyc(24), *(cyc(24, i+3, i, i+4)
                                  for i in (0, 8, 16) if bits[i//8]))
        target = compose(cyc(24), *(cyc(24, i, i+1, i+6)
                                    for i in (0, 8, 16) if bits[i//8]))
        votes = []
        for a in (good, bad, good):
            for t in triples:
                gt = conj(a, t)
                assert {gt[i] for i in comp} == comp
            votes.append(comm(conj(a, d), e))
        assert votes.count(target) >= 2
        stats["outside_source_votes"] += 1


def inv_word(w):
    return tuple(-j for j in w[::-1])


def evaluate(gs, w):
    return compose(cyc(len(gs[0])), *(gs[i-1] if i > 0 else inverse(gs[-i-1]) for i in w))


def project(n, offset):
    # Both generators of the winning child are available. At the
    # other inputs below at least one of the two is identity.
    s = cyc(n, *range(n-1))
    t = cyc(n, n-1, 0, 1)
    a, b = 1+offset, 2+offset
    left, right = (b,), (a, a, b, -a, -a)
    gate = left + right + inv_word(left) + inv_word(right)
    start = (n-1, 0, 2)
    assert comm(t, conj(compose(s, s), t)) == cyc(n, *start)
    # Conjugate this commutator to each needed triple, without
    # searching the whole product group. Ranks of the two actions
    # differ; the same formal word is evaluated in either one.
    q, words = deque([start]), {start: ()}
    while q:
        old = q.popleft()
        for letter, g in ((a, s), (b, t)):
            new = tuple(g[x] for x in old)
            if new not in words:
                words[new] = (letter,) + words[old]
                q.append(new)
    assert len(words) == factorial(n) // factorial(n-3)

    def one(trip):
        w = words[trip]
        return w + gate + inv_word(w)

    long = sum((one((i, i+1, i+2)) for i in range(0, n-2, 2)), ())
    return (s, t, cyc(n, *start)), (long, one((n-1, 0, 1)), gate)


def mixed(stats):
    p, x = project(8, 0)
    q, y = project(16, 3)
    words = [a+b for a, b in zip(x, y)]
    stats["merge_lengths"] = list(map(len, words))
    i, j = cyc(8), cyc(16)
    joint_loss = (p[0], i, i, i, p[1], i)
    small = p + (i,)*3
    embed = lambda g: g + tuple(range(8, 16))
    inputs = ((small, p), ((j,)*3 + q, q), (joint_loss, (i,)*3),
              (tuple(map(embed, small)), tuple(map(embed, p))))
    for gs, expected in inputs:
        for relabel in (cyc(len(gs[0])), cyc(len(gs[0]), 0, 1)):
            got = tuple(evaluate(tuple(conj(relabel, g) for g in gs), w) for w in words)
            assert got == tuple(conj(relabel, v) for v in expected)
            stats["mixed_checks"] += 1


if __name__ == "__main__":
    counts = Counter()
    for check in (forests, raw, source_hash, mixed):
        check(counts)
    print(json.dumps(counts, indent=2, sort_keys=True))
