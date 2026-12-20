"""Deterministic finite checks of Q114 hash tags, row spans, and exceptions."""

from collections import Counter
from itertools import combinations
import json


def monomial(x, n, degree):
    return sum(1 << m for m in range(1 << n)
               if m.bit_count() <= degree and x & m == m)


def reduce_row(value, basis):
    while value and value.bit_length() in basis:
        value ^= basis[value.bit_length()]
    return value


def span(rows):
    basis = {}
    for value in rows:
        rem = reduce_row(value, basis)
        if rem:
            basis[rem.bit_length()] = rem
    return basis


def label(x, tag):
    return sum(((x & m).bit_count() & 1) << j for j, m in enumerate(tag))


def family(n, d):
    # 2^k >= 16d^2. Use minimal such k. Potential scaled by 2^k.
    k = (16*d*d-1).bit_length()
    m = 16*(n+1)*d*d
    hits = {z: 0 for z in range(1, 1 << n)}
    seen = set()
    for _ in range(m):
        tag = [0]*k
        live = set(hits)
        for j in range(k):
            for i in range(n):
                def score(b):
                    total = 0
                    for z in live:
                        if z >> (i+1):
                            total += 1 << hits[z]
                        elif not (z & (tag[j] | (b << i))).bit_count() % 2:
                            total += 2 << hits[z]
                    return total
                tag[j] |= int(score(1) < score(0)) << i
            live = {z for z in live if not (z & tag[j]).bit_count() % 2}
        for z in live:
            hits[z] += 1
        seen.add(tuple(tag))
    assert max(hits.values()) * 2*d*d < m
    return sorted(seen)


def check(n, d, tags, damaged, variant, stats):
    points = range(1 << n)
    # Three vector-valued affine functions. Selection can be nonlinear.
    funcs = [(x, (x ^ (x >> 1) ^ 3), ((x << 1) ^ 5) % (1 << n))[:d]
             for x in points]
    answer = [row[((x*x >> 1) + variant + x.bit_count()) % d]
              for x, row in enumerate(funcs)]
    bad = {0, 1, 2} if damaged else set()
    for x in bad:
        answer[x] ^= 1 << (n-1)
    small = [monomial(x, n, 1) for x in points]
    basis = span(small[x] for x in bad)
    excluded = {x for x in points if not reduce_row(small[x], basis)}
    assert len(excluded) * (n+1) <= len(basis) * len(points)
    stats['exceptional_rows'] += len(bad)
    stats['span_closure'] += len(excluded)
    rows = [monomial(x, n, d+1) for x in points]
    covered = set()
    isolated = set()
    for tag in tags:
        ytags = [label(y, tag) for y in answer]
        # Only the actual bucket of x can be the isolating one.
        for bucket in set(ytags):
            addresses = [x for x in points if ytags[x] == bucket]
            bases = [span(rows[u] for u in addresses if answer[u] >> j & 1)
                     for j in range(n)]
            for x in addresses:
                proposal = sum((not reduce_row(rows[x], b)) << j
                               for j, b in enumerate(bases))
                assert answer[x] & ~proposal == 0
                stats['row_bit_tests'] += n
                if proposal == answer[x]:
                    covered.add(x)
                current = set(funcs[x])
                if len({label(y, tag) for y in current}) == len(current):
                    isolated.add(x)
                    if x not in excluded:
                        assert proposal == answer[x]
                        stats['correct_isolating_tests'] += 1
    assert len(isolated) == len(points)
    assert set(points) - covered <= excluded
    stats['promised_rows'] += len(points) - len(excluded)
    stats['tables'] += 1


stats = Counter()
for n, d in ((5, 2), (6, 3), (7, 2)):
    tags = family(n, d)
    stats['distinct_maps'] += len(tags)
    for values in combinations(range(1 << n), d):
        assert any(len({label(v, tag) for v in values}) == d for tag in tags)
        stats['sets_separated'] += 1
    for damaged in (False, True):
        for variant in range(d):
            check(n, d, tags, damaged, variant, stats)
print(json.dumps(stats, sort_keys=True, indent=2))
