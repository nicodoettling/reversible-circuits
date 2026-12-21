"""Q194 finite checks in chart coordinates, switches indexed from zero."""

import json
from collections import Counter
from itertools import product
from random import Random

from check_sparse_routes import dot, split


def apply(first, m, c, x):
    if x >> m not in (c, c ^ 1):
        return x
    for j, (_, changes) in enumerate(first):
        pre, _, post = split(x, j, m)
        x ^= changes[pre, post] << j
    return x


def route(m, k, f, g, labels, c, d, small, full, stats):
    size = 1 << (m+2)
    mask = (1 << k)-1
    layers = []
    for j in range(m):
        if j == k:
            early = [apply(layers, m, c, x) for x in range(size)]
            assert sorted(early) == list(range(size))
            assert all(x >> k == v >> k for x, v in enumerate(early))
            inverse = [0]*size
            for x, v in enumerate(early):
                inverse[v] = x
        label = j < k
        forward = not label and j < k+(m-k)//2
        width = j+1 if label else j-k+1 if forward else m-j
        count, change = Counter(), Counter()
        for i in range(size):
            if label:
                x, y = i, labels[i]
                if x >> m != c or not small(x):
                    continue
            else:
                x, y = (i, f[i]) if forward else (g[i], i)
                if (x >> m, y >> m) != (c, d) or not full(x, y):
                    continue
                if forward and early[x] & mask != y & mask:
                    stats["excluded_by_prefix"] += 1
                    continue
            pre, ybit, _ = split(y, j, m)
            _, xbit, post = split(x, j, m)
            count[pre, post] += 1
            change[pre, post] ^= xbit ^ ybit

        # Independently complete every address. In the later forward
        # scan the original x is obtained only by undoing the first word.
        seen = [set() for _ in range(1 << width)]
        for pre, post in product(range(1 << j), range(1 << (m-1-j))):
            total = parity = 0
            addresses = set()
            for h in range(1 << width):
                if label:
                    address = (c << m) | (post << (j+1)) | (h ^ pre)
                    x, y = address, labels[address]
                    ok = small(x)
                elif forward:
                    address = ((c << m) | (post << (j+1)) |
                               ((h ^ (pre >> k)) << k) | (pre & mask))
                    x = inverse[address]
                    y = f[x]
                    ok = y >> m == d and full(x, y)
                    stats["undo_changed"] += x != address
                else:
                    address = (d << m) | ((h ^ post) << j) | pre
                    x, y = g[address], address
                    ok = x >> m == c and full(x, y)
                seen[h].add(address)
                addresses.add(address)
                if ok and (y % (1 << j), (x % (1 << m)) >> (j+1)) == (pre, post):
                    parity ^= (x ^ y) >> j & 1
                    total += 1
                stats["completions"] += 1
            assert len(addresses) == 1 << width
            assert (total, parity) == (count[pre, post], change[pre, post])
        assert all(len(s) == 1 << (m-1) for s in seen)
        layers.append((count, change))

    out = [apply(layers, m, c, x) ^ ((c ^ d) << m) for x in range(size)]
    assert sorted(out) == list(range(size))
    stats["permutations"] += 1
    stats["inputs"] += size
    for x, y in enumerate(f):
        if (x >> m, y >> m) != (c, d) or not (small(x) and full(x, y)):
            continue
        if labels[x] != y & mask or g[y] != x:
            stats["not_mutual"] += 1
            continue
        if not all(count[split(y, j, m)[0], split(x, j, m)[2]] == 1
                   for j, (count, _) in enumerate(layers)):
            stats["nonisolated"] += 1
            continue
        assert out[x] == y
        stats["isolated"] += 1


def check():
    stats = Counter()
    for n, k in ((5, 1), (6, 2), (7, 2), (8, 3)):
        size = 1 << n
        for seed in range(3):
            rng = Random(194*n + seed)
            f = list(range(size))
            rng.shuffle(f)
            g = [f.index(y) for y in range(size)]
            labels = [y % (1 << k) for y in f]
            if seed:
                for i in range(0, size, 4):
                    labels[i] = 0
                for i in range(0, size, 5):
                    f[i] = 0
                for i in range(0, size, 7):
                    g[i] = 0
            for mask1, mask2 in ((0, 0), (3, 5+3*size), (17, 7+11*size)):
                def small(x):
                    return not dot(x, mask1)

                def full(x, y):
                    return not dot(x | (y << n), mask2)

                for c, d in product(range(4), repeat=2):
                    route(n-2, k, f, g, labels, c, d, small, full, stats)
    assert min(stats.values()) > 0
    return {"seed_rule": "194*n+[0,1,2]", "counts": stats}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2, sort_keys=True))
