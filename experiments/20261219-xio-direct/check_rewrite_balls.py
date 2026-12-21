"""Finite action checks for Q218. Rightmost acts first; no randomness."""

from itertools import combinations, product
import json


def compose(p, q):
    return tuple(p[x] for x in q)


def gate(n, target, controls):
    return tuple(x ^ (target if x & controls == controls else 0)
                 for x in range(1 << n))


def marker(n, rows):
    low = (1, 0, 2, 4, 3, 5, 6, 7)
    return tuple((x & ~7) | low[x & 7] if (x >> 3) in rows else x
                 for x in range(1 << n))


def check_pairs(n):
    bits = tuple(1 << i for i in range(n))
    letters = [(tuple(range(1 << n)), 0)]
    for bit in bits:
        for size in range(3):
            for controls in combinations([b for b in bits if b != bit], size):
                letters.append((gate(n, bit, sum(controls)), bit if not controls else 0))
    seen = {}
    for (g, a), (h, b) in product(letters, repeat=2):
        assert seen.setdefault(compose(g, h), a ^ b) == a ^ b
    return dict(n=n, pairs=len(letters)**2, actions=len(seen))


def check_crossed(target):
    high = target == 8
    n = 4 if high else 3
    # -1 is the identically false control after fixing other high bits.
    gates = [gate(n, target, k) for k in range(-1, 7 if high else 8)
             if k == -1 or not k & target]
    rows = range(2 if high else 1)
    markers = [marker(n, {i for i in rows if subset & (1 << i)})
               for subset in range(1 << len(rows))]
    count = 0
    for g, h in product(gates, repeat=2):
        for a, b in product(markers, repeat=2):
            if compose(g, a) == compose(b, h):
                assert g == h
                if target == 1 and g == gate(n, 1, 0):
                    assert a == b == markers[0]
                count += 1
    return dict(target=target, equalities=count)


def check_examples(n):
    size = 1 << n
    identity = tuple(range(size))
    both = tuple(range(2 * size))
    t = marker(n, range(size // 8)) + both[size:]
    wrapped = []
    for bit in (1, 2):
        x, c, y = gate(n, 8, 0), gate(n, bit, 8), gate(n, bit, 0)
        assert compose(x, compose(c, x)) == compose(c, y)
        action, lifted = identity, both
        for g in (x, c, x, c, y):
            action = compose(action, g)
            flip = size if g == gate(n, 1, 0) else 0
            lift = tuple(g[i % size] ^ (i & size) ^ flip for i in both)
            lifted = compose(lifted, lift)
        assert action == identity
        assert lifted == tuple(i ^ (size if bit == 1 else 0) for i in both)
        wrapped.append(compose(lifted, compose(t, lifted)))
    distance = sum(a != b for a, b in zip(*wrapped))
    assert distance == size
    # The two one-row leaves lift to identity; their parent acts on sheet zero.
    parent = marker(n, (0, 1))
    assert parent == compose(marker(n, (0,)), marker(n, (1,)))
    cost = sum(a != b for a, b in zip(parent, identity))
    assert cost == 8
    return dict(n=n, lifted_distance=distance, split_cost=cost)


if __name__ == "__main__":
    print(json.dumps({
        "ordinary": [check_pairs(n) for n in range(3, 7)],
        "crossed": [check_crossed(t) for t in (1, 2, 4, 8)],
        "examples": [check_examples(n) for n in (5, 6, 7, 8, 12)]
    }, indent=2))
