"""Q97: finite checks of signed walks and the suffix-table construction."""

from collections import defaultdict
from itertools import combinations, product
import json


def walk(edges, indices, start):
    h = 0
    steps = []
    vertex = start
    for i in indices:
        x, y, u, v = edges[i]
        if vertex == x:
            steps.append((i, 1, h ^ u))
            vertex = y
        elif vertex == y:
            steps.append((i, -1, h ^ v))
            vertex = x
        else:
            return None
        h ^= u ^ v
    return (start, vertex, h), steps


def equation(first, second, rows, corrections):
    p, q = list(first), list(second)
    while p[-1][0] == q[-1][0]:
        assert p[-1] == q[-1]
        p.pop()
        q.pop()
    trimmed = len(p) < len(first)
    terms = p + [(i, -s, t) for i, s, t in q]
    i, sign, offset = max(terms)
    assert sum(k == i for k, _, _ in terms) == 1
    rest = [(k, s * sign, t ^ offset) for k, s, t in terms if k != i]
    assert all(k < i for k, _, _ in rest)
    repeated_shift = any(a == b and x != y for (a, _, x), (b, _, y) in combinations(rest, 2))
    for j in range(len(rows[0])):
        total = corrections[i][j]
        for k, s, t in rest:
            total += s * (corrections[k][j ^ t] - rows[k][j ^ t])
        assert total == rows[i][j]
    return trimmed, repeated_shift


def collisions():
    labels = ((9, 8, 1, 6), (0, -7, 5, 2), (-1, 4, 2, 7), (6, 8, 0, -5))
    choices = list(product(range(2), range(2, 4), range(2)))
    graphs = walks = hits = suffixes = repeats = 0
    for data in product(choices, repeat=4):
        graphs += 1
        edges = [(x, y, i, i ^ gain) for i, (x, y, gain) in enumerate(data)]
        corr = [[i - i*j + j for j in range(4)] for i in range(len(edges))]
        rows = [[labels[y][j ^ v] - labels[x][j ^ u] + corr[i][j] for j in range(4)]
                for i, (x, y, u, v) in enumerate(edges)]
        for length in (1, 2, 3):
            seen = defaultdict(list)
            for path in combinations(range(len(edges)), length):
                for start in range(4):
                    trace = walk(edges, path, start)
                    if trace is None:
                        continue
                    walks += 1
                    key, steps = trace
                    for other in seen[key]:
                        a, b = equation(steps, other, rows, corr)
                        hits += 1
                        suffixes += a
                        repeats += b
                    seen[key].append(steps)
            assert len(seen) <= 4 * 4 * 2
    assert min(suffixes, repeats) > 0
    return dict(graphs=graphs, oriented_walks=walks, collisions=hits,
                shared_tails=suffixes, repeated_different_addresses=repeats)


def backward():
    total = 0
    for length in (1, 2, 3, 4):
        for size in (96, 143):
            edges = [(i % 3, 3 + (i // 3) % 3) for i in range(size)]
            q = size // (2 * length * 6)
            live = set(range(size))
            rounds = []
            for _ in range(length - 1):
                marks = [[i for i in sorted(live) if v in edges[i]][:q] for v in range(6)]
                rounds.append(marks)
                live.difference_update(*marks)
            assert len(live) * 2 >= size
            paths = [((i,), v) for i in sorted(live) for v in edges[i]]
            for marks in reversed(rounds):
                following = []
                for steps, v in paths:
                    assert len(marks[v]) == q
                    for i in marks[v]:
                        assert i < steps[0]
                        following.append(((i,) + steps, sum(edges[i]) - v))
                paths = following
            assert len(paths) == len(set(paths)) >= size * q**(length-1)
            total += len(paths)
    return total


def suffix_tables():
    cases = 0
    for requesters in (1, 3, 4, 7, 16, 64):
        t = (requesters.bit_length() - 1) // 2
        width = 1 << t
        shifts = {(3 * i + 1) % 128: (i * i + i // 2) % 64 for i in range(requesters)}
        for exponent in range(6):
            table = [((x * x + 7 * x + 3) >> exponent) & 1 for x in range(64)]
            computed = [[0] * 64 for _ in range(128)]
            scans = 0
            for p in range(64 // width):
                for y in range(width):
                    low = [table[(p << t) | (x ^ y)] for x in range(width)]
                    for row, w in shifts.items():
                        if w % width != y:
                            continue
                        scans += 1
                        for x in range(width):
                            j = ((p ^ (w >> t)) << t) | x
                            computed[row][j] ^= low[x]
            assert scans == requesters * (64 // width)
            for i, row in enumerate(computed):
                for j, bit in enumerate(row):
                    assert bit == (table[j ^ shifts[i]] if i in shifts else 0)
                    cases += 1
    return cases


if __name__ == "__main__":
    print(json.dumps({"walks": collisions(), "backward_constructions": backward(),
                      "lookups": suffix_tables()}, sort_keys=True, indent=2))
