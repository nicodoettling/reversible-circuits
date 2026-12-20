"""Finite record, determinant, and query checks for Q106. No random inputs."""

import json
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def bits(x, n):
    return tuple(map(int, format(x, f"0{n}b")))


def parts(x, a):
    return x[:a], x[a:]


def schedule(n, a):
    return [j for _, j in sorted((Fraction(i + 1, length), j)
                                  for j, length in enumerate((a, n-a))
                                  for i in range(length))]


def local_chart(x):
    return tuple((v ^ (x[i-1] if i else 1)) for i, v in enumerate(x))


def chart(x, a):
    banks = [iter(local_chart(s)) for s in parts(x, a)]
    return tuple(next(banks[j]) for j in schedule(len(x), a))


def factor(h, p):
    # Store normalized residual rows. A new basis element vanishes at all earlier pivots.
    pivots, rows, u = [], [], []
    for row in h:
        rem, co = row[:], []
        for j, w in zip(pivots, rows):
            value = rem[j]
            co.append(value)
            rem = [(x - value*y) % p for x, y in zip(rem, w)]
        if any(rem):
            j = next(i for i, x in enumerate(rem) if x)
            pivots.append(j)
            co.append(rem[j])
            rows.append([x * pow(rem[j], -1, p) % p for x in rem])
        u.append(co)
    u = [co + [0]*(len(rows)-len(co)) for co in u]
    assert all(sum(x*y[j] for x, y in zip(co, rows)) % p == h[i][j]
               for i, co in enumerate(u) for j in range(len(h[i])))
    return u, list(zip(*rows))


def keys(x, y, i, b):
    m = len(x) - b
    if i == -1:
        return x
    if i == m:
        return y
    l = b + (b+1)//2
    return y[:i] + x[i+1:m] + x[m:m+l//2] + y[m:m+l-l//2]


def unary(z, b):
    return z[-b:-1] != (1,)*(b-1)


def match(z, b):
    return [t for t in range(b-1) if z[-b:][:t+1] == (1,)*t+(0,)]


def local_list(j, n, a, c):
    size = ((a, c), (n-a, n-c))[j]
    return list(product(product((0, 1), repeat=size[0]), product((0, 1), repeat=size[1])))


def expand(z, j, bank_schedule):
    v = iter(local_chart(z))
    return tuple(next(v) if h == j else None for h in bank_schedule)


def compatible(lhs, rhs):
    return all(a is None or a == b for a, b in zip(lhs, rhs))


def check_readers(stats):
    n, b = 6, 3
    for a, c in ((3, 3), (2, 4), (4, 3)):
        domains = [local_list(j, n, a, c) for j in range(2)]
        for perm in (list(range(64)), [(9*x+7) % 64 for x in range(64)],
                     [x ^ (1 if x & 48 == 48 else 0) for x in range(64)]):
            graph = [(bits(x, n), bits(y, n)) for x, y in enumerate(perm)]
            banked = [(parts(x, a), parts(y, c)) for x, y in graph]
            matrix = [[0]*len(domains[1]) for _ in domains[0]]
            for x, y in banked:
                l, r = (domains[j].index((x[j], y[j])) for j in range(2))
                matrix[l][r] = 1
            g = [(chart(x, a), chart(y, c)) for x, y in graph]
            for p in (2, 3, 5):
                factors = factor(matrix, p)
                rank = len(factors[0][0])
                stats["factorizations"] += 1
                for i in range(-1, n-b+1):
                    end = i in (-1, n-b)
                    direct = Counter(keys(x, y, i, b) for x, y in g
                                     if end or (unary(x, b) and unary(y, b)))
                    # Local lookup entries are indexed by exactly the non-None query positions.
                    tables = []
                    for j in (0, 1):
                        table = {}
                        for (x, y), row in zip(domains[j], factors[j]):
                            u = expand(x, j, schedule(n, a))
                            v = expand(y, j, schedule(n, c))
                            key = keys(u, v, i, b)
                            mask = tuple(l for l, z in enumerate(key) if z is not None)
                            varying = len(mask) if end else sum(l < n-b-1 for l in mask)
                            dims = (a, c) if j == 0 else (n-a, n-c)
                            assert varying <= max(dims)+2
                            for piece in ([None] if end else product(range(b-1), repeat=2)):
                                if not end and any(not compatible(z[-b:][:t+1], (1,)*t+(0,))
                                                   for z, t in zip((u, v), piece)):
                                    continue
                                values = table.setdefault((piece, tuple(key[l] for l in mask)),
                                                          [0]*rank)
                                for t, w in enumerate(row):
                                    values[t] += w
                        tables.append((mask, table))
                    for query in product((0, 1), repeat=len(keys(*g[0], i, b))):
                        value = 0
                        for piece in ([None] if end else product(range(b-1), repeat=2)):
                            v, w = (t.get((piece, tuple(query[l] for l in s)), ())
                                    for s, t in tables)
                            value += sum(x*y for x, y in zip(v, w))
                        assert value % p == direct[query] % p
                        stats["residue_queries"] += 1
                        stats["empty_queries"] += int(direct[query] == 0)
                        stats["collisions"] += int(direct[query] > 1)
    for b in range(2, 10):
        for v in product((0, 1), repeat=b):
            assert len(match(v, b)) == int(unary(v, b))
            stats["deletion_cases"] += 1


def check_extensions(stats):
    # Check the stepwise dimension formula for collisions on every triple.
    n, a, c, b = 4, 2, 1, 2
    labels = [(parts(bits(x, n), a) + parts(bits((5*x+1) % 16, n), c)) for x in range(16)]
    sx, sy = schedule(n, a), [j+2 for j in schedule(n, c)]
    for i in range(n-b):
        fields = keys(sx, sy, i, b)
        for t in combinations(labels, 3):
            total = 0
            count = 0
            for j in range(4):
                first, second, third = (z[j] for z in t)
                changed = first != second
                new = third not in (first, second)
                total += fields.count(j)*(changed+new)
                images = [sum(len({sum(x*y for x, y in zip(r, v)) % 2 for v in part}) == 1
                              for r in product((0, 1), repeat=len(first)))
                          for part in ((first, second), (first, second, third))]
                assert images[0] == 2**(len(first)-changed)
                assert images[1] == 2**(len(first)-changed-new)
                count += fields.count(j)*(len(first) - (images[1].bit_length()-1))
            assert total == count
            stats["collision_triples"] += 1
    for p in (3, 5, 7, 11):
        for value, query in product(range(p), repeat=2):
            def cycle(a, b, c):
                return tuple({a: b, b: c, c: a}.get(i, i) for i in range(p+4))
            f, g = cycle(value, p, p+1), cycle(query, p+2, p+3)
            moved = [i for i in range(p+4) if f[g[f.index(g.index(i))]] != i]
            assert len(moved) == (3 if value == query else 0)
            stats["counter_tests"] += 1


if __name__ == "__main__":
    stats = Counter()
    check_readers(stats)
    check_extensions(stats)
    assert stats["collisions"] > 0
    print(json.dumps(dict(stats), indent=2, sort_keys=True))
