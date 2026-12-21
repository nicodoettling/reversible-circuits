"""Q220: finite checks of arc paths, radii and component sizes."""

from collections import defaultdict, deque
from itertools import combinations
import json


I = tuple(range(8))
T = (1, 0, 2, 4, 3, 5, 6, 7)
X = tuple(i ^ 1 for i in I)
Y = tuple(i ^ 2 for i in I)
C = tuple(i ^ (2 if i & 1 else 0) for i in I)


def action(word, mask):
    out = I
    for i, g in enumerate(word):
        if (mask >> i) & 1:
            out = tuple(out[y] for y in g)
    return out


def check(template):
    m = len(template)
    block = template[::-1] + (T,) + template
    offset = len(block)
    word = block * 2
    mirror = [(1 << (m - 1 - i)) | (1 << (m + 1 + i)) for i in range(m)]
    center = (1 << m) | (1 << (offset + m))
    arcs = mirror + [pair << offset for pair in mirror] + [center]
    all_arcs = [(1 << i) | (1 << j) for i, j in combinations(range(len(word)), 2)]
    products = [action(word, b) for b in range(1 << len(word))]

    def root(mask):
        return ((1 << m) | sum(pair for i, pair in enumerate(mirror)
                                if (mask >> i) & 1)) << offset

    def bfs(start, moves):
        q = deque([start])
        dist = {start: 0}
        while q:
            u = q.popleft()
            for e in moves:
                v = u ^ e
                if v not in dist and products[u] == products[v]:
                    dist[v] = dist[u] + 1
                    q.append(v)
        return dist

    fibers = defaultdict(list)
    for w in range(1 << m):
        fibers[products[root(w)]].append(w)
    pairs = steps = unequal = 0
    for fiber in fibers.values():
        for w in fiber:
            start = root(w)
            small = bfs(start, arcs)
            assert len(small) == (1 << (m+1)) * len(fiber)
            assert max(small.values()) <= 3*m + 2
            large = bfs(start, all_arcs)
            assert small.keys() <= large.keys()
            for z in fiber:
                if w == z:
                    continue
                a = min((w, z), key=int.bit_count)
                d = (w ^ z).bit_count()
                left = [e for i, e in enumerate(mirror) if (a >> i) & 1]
                right = [e << offset for i, e in enumerate(mirror) if ((w ^ z) >> i) & 1]
                moves = left + [center] + right + [center] + left
                u = start
                for e in moves:
                    u ^= e
                    assert products[u] == products[start]
                assert u == root(z)
                assert d <= large[u] <= small[u] <= len(moves) <= 2*m + 2
                assert len(moves) <= 4*max(w.bit_count(), z.bit_count())+2
                pairs += 1
                steps += len(moves)
                unequal += w.bit_count() != z.bit_count()
    return dict(m=m, fibers=len(fibers), ordered_pairs=pairs,
                unequal_weights=unequal, edits=steps)


if __name__ == "__main__":
    print(json.dumps([check(t) for t in ((X,), (X, X), (X, C, X),
                                         (X, Y, C), (C, C, C))], indent=2))
