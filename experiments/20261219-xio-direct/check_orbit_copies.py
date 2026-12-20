"""Colored matchings, canonical rows, and replicated-swap identities in Q24."""

import json
from collections import defaultdict, deque


def matchings(items):
    if not items:
        yield []
        return
    a, *rest = items
    for i, b in enumerate(rest):
        for later in matchings(rest[:i]+rest[i+1:]):
            yield [(a, b)]+later


def matching(n, pairs):
    p = {}
    for x, y in pairs:
        assert x != y and x not in p and y not in p
        p[x], p[y] = y, x
    return [p[x] for x in range(1 << n)]


def rooted(C, k, root):
    order = [root]
    labels = {root: 0}
    queue = deque(order)
    edges = []
    while queue:
        x = queue.popleft()
        for y in [C[x]] + [x ^ (1 << i) for i in range(k)]:
            if y not in labels:
                labels[y] = len(order)
                order.append(y)
                queue.append(y)
            edges.append(labels[y])
    return tuple(edges), order


def group(C, k):
    groups = defaultdict(list)
    todo = set(range(len(C)))
    while todo:
        comp = rooted(C, k, min(todo))[1]
        typ, order = min(rooted(C, k, x) for x in comp)
        groups[typ].append(order)
        todo.difference_update(comp)
    return list(groups.values())


def analyze(C, k):
    mask = (1 << k)-1
    N = len(C)
    types = group(C, k)
    S = sum(len(t[0]) for t in types)
    segments = []
    for copies in types:
        r = 0
        for j in range(len(copies).bit_length()):
            if len(copies) >> j & 1:
                last = r+(1 << j)
                segments.append((j, copies[0], copies[r:last]))
                r = last
        assert r == len(copies)

    forward = {}
    actions = []
    start = 0
    for j, rep, chunk in sorted(segments, reverse=True):
        assert start % (1 << j) == 0
        rows = sorted({x >> k for x in rep})
        for i, vertices in enumerate(chunk):
            rename = dict(zip(vertices, rep))
            for x, y in rename.items():
                assert rename[C[x]] == C[y]
                for a in range(1 << k):
                    assert rename[x ^ a] == y ^ a
                z = start+(rows.index(y >> k) << j)+i
                forward[x] = (z << k) | (y & mask)
        def address(x):
            return ((start+(rows.index(x >> k) << j)) << k) | (x & mask)
        for x in rep:
            if x < C[x]:
                actions.append((j, address(x), address(C[x])))
        start += len(rows) << j
    assert start << k == N
    assert set(forward.values()) == set(range(N))
    out = list(range(N))
    singles = []
    for j, x, y in actions:
        if j == 0:
            singles.append((x, y))
            continue
        for i in range(1 << j):
            a, b = x | i << k, y | i << k
            assert out[a] == a and out[b] == b
            out[a], out[b] = b, a
    assert len(singles) % 2 == 0 and 2*len(singles) <= S
    for (a, b), (c, d) in zip(singles[::2], singles[1::2]):
        # (a c b)(a c d) as composition on outputs.
        for u, v, w in [(a, c, d), (a, c, b)]:
            out = [{u: v, v: w, w: u}.get(z, z) for z in out]
    for x in range(N):
        assert out[forward[x]] == forward[C[x]]
    return S, len(segments), len(actions)-len(singles), len(singles)


def structured():
    # Five connected three-row copies and a different single-row type,
    # scrambled by an independent offset per row and a row permutation.
    def name(r, v):
        return 4*((7*r+3) % 16) + (v ^ ((r*r+3*r+1) % 4))
    pairs = []
    for start in range(0, 15, 3):
        for i in range(3):
            r = start+i
            pairs.append((name(r, 0), name(start+(i+1) % 3, 1)))
            pairs.append((name(r, 2), name(r, 3)))
    pairs += [(name(15, 0), name(15, 1)), (name(15, 2), name(15, 3))]
    result = analyze(matching(6, pairs), 2)
    assert result == (16, 3, 6, 8)
    return result


if __name__ == "__main__":
    small = [analyze(matching(3, p), 2) for p in matchings(list(range(8)))]
    assert len(small) == 105
    repeat = analyze([x ^ 1 for x in range(64)], 2)
    print(json.dumps({"small": len(small), "compressed": sum(s < 8 for s, *_ in small),
                      "replicated": repeat, "mixed": structured()}))
