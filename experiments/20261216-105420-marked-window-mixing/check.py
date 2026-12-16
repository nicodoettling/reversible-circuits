"""Deterministic checks on marked records and physical splices. Python stdlib."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations, product
from math import factorial
import json


def mul(x, y):
    return tuple(x[i] for i in y)


def inv(x):
    return tuple(x.index(i) for i in range(len(x)))


def swap(x, i, j):
    y = list(x)
    y[i], y[j] = y[j], y[i]
    return tuple(y)


def group(n):
    global E, T, B, D
    E = tuple(range(n))
    T = [swap(E, i, j) for i, j in combinations(E, 2)]
    B = T[:1] * 6
    D = list(permutations(E))
    connector.cache_clear()


def val(word):
    p = E
    for a in word:
        if a is not None:
            p = mul(p, a)
    return p


def record(tape):
    active = set()
    p = E
    public = []
    actual = []
    for i, j in tape:
        if i not in active and (j in active or i == j):
            active.add(i)
            public.append((i, None, p[i]))
        else:
            active = {j if a == i else i if a == j else a for a in active}
            public.append((i, j, None))
        actual.append(None if i == j else swap(E, i, j))
        p = swap(p, i, j)
    if len(active) == len(E):
        return tuple(public), p, tuple(actual)


@lru_cache(None)
def decode(r, p):
    pairs, acts = [], []
    for i, j, x in reversed(r):
        if j is None:
            j = p.index(x)
        pairs.append((i, j))
        acts.append(None if i == j else swap(E, i, j))
        p = swap(p, i, j)
    assert p == E
    return tuple(reversed(pairs)), tuple(reversed(acts))


def physical(a):
    return [t for t in a if t is not None]


def check_records(n, t):
    group(n)
    records = defaultdict(dict)
    for tape in product(list(product(E, repeat=2)), repeat=t):
        result = record(tape)
        if result is not None:
            r, p, a = result
            assert p not in records[r] and decode(r, p) == (tape, a)
            records[r][p] = a
    tests, mixed = 0, 0
    for r, endpoints in records.items():
        assert len(endpoints) == factorial(n)
        for p, a in endpoints.items():
            for q in D:
                b = endpoints[q]
                dist = len(connector(mul(inv(p), q)))
                mismatch = sum((x is None) != (y is None) for x, y in zip(a, b))
                assert mismatch <= dist
                tests += 1
                if dist <= 2:
                    first, second = decode(r, p)[0], decode(r, q)[0]
                    for s in range(t + 1):
                        assert record(first[:s] + second[s:])[0] == r
                        mixed += 1
    print(json.dumps(dict(n=n, t=t, records=len(records), endpoint_pairs=tests,
                          mixed_records=mixed, tapes=sum(map(len, records.values())))))
    return list(records)


@lru_cache(None)
def connector(p):
    # Right-multiply until the deck becomes identity, then reverse.
    word = []
    for i in E:
        if p[i] != i:
            j = p.index(i)
            word.append(swap(E, i, j))
            p = swap(p, i, j)
    return tuple(word[::-1])


stats = Counter()


def level(r, p, s, w, g, L):
    words = {}
    last = -1
    for j in range(len(w)+1):
        target = mul(mul(inv(val(p)), g), inv(val(s+w[:j])))
        a = list(decode(r, target)[1])
        size = len(p) + len(physical(a)) + len(s) + j
        assert last == -1 or size - last in (0, 2)
        last = size
        if size == L:
            words[j] = p, a, s, w[:j]
        if size > L:
            break
    assert words
    stats['longest_level'] = max(stats['longest_level'], len(words))
    return words


def splice(old, new, g, L):
    a, b = [], []
    for u, v in zip(old, new):
        assert abs(len(u)-len(v)) <= 1
        a += u + [None]*max(0, len(v)-len(u))
        b += v + [None]*max(0, len(u)-len(v))
    assert len(physical(a)) == len(physical(b)) == L
    assert val(a) == val(b) == g
    x = y = E
    r = 6
    h = B
    for i, (u, v) in enumerate(zip(a, b)):
        left = h + physical([u])
        x = mul(x, u or E)
        y = mul(y, v or E)
        r += int(u is not None)-int(v is not None)
        short = list(connector(mul(inv(y), x)))
        assert len(short) <= r and (r-len(short)) % 2 == 0
        h = short + [T[0]]*(r-len(short))
        right = physical([v]) + h
        assert len(left) == len(right) <= 9 and val(left) == val(right)
        assert mul(mul(y, val(h)), val(a[i+1:])) == g
        stats['windows'] += 1
        stats['max_width'] = max(stats['max_width'], len(left))
        stats['max_distance'] = max(stats['max_distance'], len(short))
    assert h == B
    stats['comparisons'] += 1


def adjust(A, start, g, L):
    for j in range(start, min(A), -1):
        splice(A[j], A[j-1], g, L)
        stats['adjustments'] += 1
    return A[min(A)]


def route(R, r0, z, w, g, L, tail):
    A = level(R, [], tail, w, g, L)
    assert 0 in A
    def move(A, F):
        i, j = min(A), min(F)
        assert j >= i and max(A) >= j-1
        for k in range(i, j-1):
            splice(A[k], A[k+1], g, L)
            stats['plateau_steps'] += 1
        splice(A[max(i, j-1)], F[j], g, L)

    for b in range(len(tail)-1, -1, -1):
        F = level(R, [], tail[:b], w, g, L)
        move(A, F)
        A = F
    for b in range(1, len(z)+1):
        F = level(R, [], z[:b], w, g, L)
        move(F, A)
        A = F
    j = min(A)
    p = physical(A[j][1])
    F = level(r0, p, [], w, g, L)
    old = sum(A[j], [])
    assert j in F and physical(old) == physical(sum(F[j], []))
    adjust(F, j, g, L)
    for i in range(len(p)-1, -1, -1):
        A = level(r0, p[:i], [], w, g, L)
        move(F, A)
        F = A
    stats['routes'] += 1
    return physical(sum(F[min(F)], []))


def check_routes(rs):
    # Deterministic coverage of different complete records and endpoints.
    for i, R in enumerate(rs):
        r0 = rs[(7*i + 3) % len(rs)]
        for t, g in enumerate(D):
            L = 2*len(R) + len(connector(g)) % 2
            w = [T[(i + 2*t + k*k) % len(T)] for k in range(L)]
            z = physical(decode(r0, D[(t+i) % len(D)])[1])
            terminal = None
            for b in range(2):
                out = [T[(i+b+k*t) % len(T)] for k in range(L)]
                tail = level(R, [], [], out, g, L)
                start = tail[min(tail) if b == 0 else max(tail)][3]
                end = route(R, r0, z, w, g, L, start)
                assert terminal is None or end == terminal
                terminal = end
    print(json.dumps(dict(n=len(E), **stats)))
    stats.clear()


if __name__ == '__main__':
    for n, t in [(2, 4), (3, 4), (4, 4)]:
        check_routes(check_records(n, t))
