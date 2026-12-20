"""Small exact checks of the combinatorial routing identities in Q31."""

import json
from collections import Counter, defaultdict
from itertools import permutations, product


def basis(rows):
    pivots = {}
    chosen = []
    for i, x in enumerate(rows):
        while x:
            t = x.bit_length()-1
            if t not in pivots:
                pivots[t] = x
                chosen.append(i)
                break
            x ^= pivots[t]
    return chosen


def inverse(rows):
    n = len(rows)
    a = [row | (1 << (i+n)) for i, row in enumerate(rows)]
    for i in range(n):
        pos = next(k for k in range(i, n) if (a[k] >> i) & 1)
        a[i], a[pos] = a[pos], a[i]
        for j in range(n):
            if j != i and (a[j] >> i) & 1:
                a[j] ^= a[i]
    return [v >> n for v in a]


def matrix(edges, A, B):
    rows = [0]*(A*A)
    for u, v in edges:
        x, y = divmod(u, B)
        a, b = divmod(v, B)
        rows[A*x+a] |= 1 << (B*y+b)
    return rows


def labels(seq, indices, width):
    groups = defaultdict(list)
    incident = Counter()
    for pos, mask in enumerate(seq):
        if not mask:
            continue
        x, y = divmod(pos, width)
        tags = [i for i, j in enumerate(indices) if (mask >> j) & 1]
        assert tags
        for u in {x, y}:
            incident[u] += len(tags)
        d = 1 << (len(tags).bit_length()-1)
        colors = groups[d, x == y]
        for color in colors:
            if all(not ({x, y} & {u, v}) for u, v, _ in color):
                break
        else:
            color = []
            colors.append(color)
        color.append((x, y, tags + [len(indices)]*(2*d-len(tags))))
    assert max(incident.values(), default=0) <= 2*len(indices)
    return [c for colors in groups.values() for c in colors]


def render(edges, A, B, count):
    rows = matrix(edges, A, B)
    cols = [sum(((v >> t) & 1) << j for j, v in enumerate(rows))
            for t in range(B*B)]
    S, T = basis(rows), basis(cols)
    assert len(S) == len(T)
    J = inverse([sum(((rows[s] >> t) & 1) << l
                     for l, t in enumerate(T)) for s in S]) + [0]
    X, Y = labels(rows, T, A), labels(cols, S, B)
    actual = list(range(A*B))
    for L, R in product(X, Y):
        count["color_pairs"] += 1
        for i, j in product(range(len(L[0][2])), range(len(R[0][2]))):
            for (x, u, a), (y, v, b) in product(L, R):
                if (J[a[i]] >> b[j]) & 1:
                    src, dst = x*B+y, u*B+v
                    actual[src], actual[dst] = actual[dst], actual[src]
                    count["swaps"] += int(src != dst)
    correct = list(range(A*B))
    for u, v in edges:
        correct[u], correct[v] = v, u
    assert actual == correct
    count["retained_swaps"] += len(edges)
    count["partial_lists"] += 1


def matchings(items):
    if not items:
        yield []
        return
    x = items[0]
    yield from matchings(items[1:])
    for j in range(1, len(items)):
        y = items[j]
        for rest in matchings(items[1:j]+items[j+1:]):
            yield [(x, y)] + rest
            yield [(y, x)] + rest


def transfer(P, A, B, D, count):
    n = A*B
    w = n//D
    r = len(basis(matrix(enumerate(P), A, B)))
    swaps = []
    overlap = 0
    for i in range(D):
        Z = [x for x in range(n) if P[x]//w == i]
        size, j = min((sum(x//w == j for x in Z), j) for j in range(D))
        overlap += size
        edges = [(x, P[x] ^ ((i ^ j)*w)) for x in Z if x//w != j]
        assert 2*len(edges) == len({p for e in edges for p in e})
        assert len(basis(matrix(edges, A, B))) <= 2*r
        S = list(range(n))
        for x, y in edges:
            S[x], S[y] = y, x
        swaps.append((S, j))
    assert overlap <= w
    count["partitions"] += 1
    count["overlap_partitions"] += overlap > 0
    inv = [P.index(x) for x in range(n)]
    for k in range(w.bit_length()-1):
        bit = 1 << k
        actual = list(range(n))
        for S, j in swaps:
            actual = [S[y ^ bit] if y//w == j else S[y]
                      for y in (S[x] for x in actual)]
        target = [inv[y ^ bit] for y in P]
        error = sum(x != y for x, y in zip(actual, target))
        assert error <= 4*overlap
        count["conjugates"] += 1
        count["need_repair"] += error > 0
        count["sharp_nonzero"] += error == 4*overlap and error > 0


def main():
    count = Counter()
    for edges in matchings(list(range(8))):
        render(edges, 2, 4, count)
    for P in permutations(range(8)):
        for D in (2, 4):
            transfer(P, 2, 4, D, count)
    # A larger deterministic sample of matchings exercises cancellations.
    for a in range(1, 16, 2):
        for b in range(16):
            P = tuple((a*x+b) % 16 for x in range(16))
            for D in (2, 4, 8):
                transfer(P, 4, 4, D, count)
            render(list(zip(P[::2], P[1::2])), 4, 4, count)
    assert count["swaps"] > count["retained_swaps"]
    print(json.dumps(dict(sorted(count.items())), indent=2))


if __name__ == "__main__":
    main()
