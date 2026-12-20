"""Q128: finite direction ranks, visible equations, and joint cut fibers."""

from collections import Counter
from itertools import product
import json


def dot(a, b):
    return (a & b).bit_count() & 1


def extend(span, x):
    return span | {v ^ x for v in span}


def basis(vectors):
    span = {0}
    out = []
    for v in vectors:
        if v not in span:
            out.append(v)
            span = extend(span, v)
    return out


def annihilator(vectors):
    return [a for a in range(1, N) if all(not dot(a, v) for v in vectors)]


def visible(vectors):
    found, span = {}, {0}
    for i in reversed(range(len(vectors))):
        v = vectors[i]
        if v not in span:
            found[i] = next(a for a in annihilator(span) if dot(a, v))
            span = extend(span, v)
    return found


def update(x, v):
    a, b = controls[v]
    return x ^ (v * (dot(x, a) & dot(x, b)))


def scan(sequence, forms, x, y):
    z = x
    for j, v in enumerate(sequence):
        old = z
        z = update(z, v)
        if j in forms:
            a = forms[j]
            assert dot(a, v) and dot(a, y) == dot(a, z)
            assert z == old ^ (v * (dot(a, y) ^ dot(a, old)))
            stats["visible_equations"] += 1
        yield z
    assert z == y


def check(seq):
    f = visible(seq)
    rev = seq[::-1]
    b = visible(rev)
    r = len(basis(seq))
    assert len(f) == len(b) == r
    shared = basis(annihilator(seq))
    assert len(basis(shared + list(f.values()))) == n
    assert len(basis(shared + list(b.values()))) == n
    p = r//2
    j = next(i for i in range(len(seq)+1) if len(basis(seq[:i])) == p)
    q = len(basis(seq[j:]))
    delta = p+q-r
    assert 0 <= delta <= len(seq)-r
    split = (n-r+1)//2
    front = shared[:split] + [a for i, a in f.items() if i < j]
    back = shared[split:] + [a for i, a in b.items() if i < len(seq)-j]
    assert max(len(front), len(back)) <= (n+1)//2
    assert len(basis(front + back)) == n-delta
    counts = Counter()
    for x in range(N):
        y = x
        for v in seq:
            y = update(y, v)
        left = [x, *scan(seq, f, x, y)]
        right = [y, *scan(rev, b, y, x)]
        assert left == right[::-1]
        cut = left[j]
        keys = tuple(dot(a, y) for a in front) + tuple(dot(a, x) for a in back)
        assert keys == tuple(dot(a, cut) for a in front+back)
        counts[keys] += 1
        stats["cut_checks"] += 1
    assert set(counts.values()) == {1 << delta}
    stats["schedules"] += 1
    stats["positive_overlap"] += delta > 0
    stats["dependent_distinct"] += len(seq) > r and len(set(seq)) == len(seq)


stats = Counter()
for n in (3, 4):
    N = 1 << n
    controls = {v: basis(annihilator([v]))[:2] for v in range(1, N)}
    alphabet = range(1, N) if n == 3 else (1, 3, 5, 6, 9)
    for m in range(5 if n == 3 else 6):
        for directions in product(alphabet, repeat=m):
            check(directions)
assert stats["positive_overlap"] and stats["dependent_distinct"]
print(json.dumps(stats, indent=2, sort_keys=True))
