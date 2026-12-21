"""Finite check of Q139, one exchanged bit on a partial injection."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
import json
from math import comb, factorial


def evaluate(left, right, out_left, out_right):
    return tuple(
        out_left[(a & ~1) | (b & 1)] * len(right) + out_right[(b & ~1) | (a & 1)]
        for a in left for b in right
    )


def components(adj):
    seen = set()
    for x in sorted(adj):
        if x in seen:
            continue
        part = {x: 0}
        queue = [x]
        for y in queue:
            for z, bit in adj[y]:
                value = part[y] ^ bit
                if z not in part:
                    part[z] = value
                    queue.append(z)
                if part[z] != value:
                    raise ValueError
        seen.update(part)
        yield part


def partial(m, k, records, stats):
    # Indices 0,1 are left input/output, 2,3 right input/output.
    widths = (m, m, k, k)
    eq = defaultdict(list)
    cells = defaultdict(list)

    def join(graph, a, b, bit=0):
        graph[a].append((b, bit))
        graph[b].append((a, bit))

    for x, y in records:
        a, b = divmod(x, k)
        c, d = divmod(y, k)
        join(cells, (0, a), (1, c))
        join(cells, (2, b), (3, d))
        join(eq, (0, a), (3, d))
        join(eq, (2, b), (1, c))

    spare = [[(j, i) for i in range(w) if (j, i) not in cells]
             for j, w in enumerate(widths)]
    groups = [[], []]
    singles = [[], []]
    for part in components(cells):
        j = min(part)[0]
        u, v = ([x for x in part if x[0] == h] for h in (j, j + 1))
        if max(len(u), len(v)) > 2:
            raise ValueError
        if len(u) == len(v) == 1:
            singles[j // 2].append((u[0], v[0]))
            continue
        for h, row in ((j, u), (j + 1, v)):
            if len(row) == 2:
                join(eq, *row, 1)
            elif spare[h]:
                row.append(spare[h].pop())
            else:
                raise ValueError
        groups[j // 2].append((u, v))

    active = {x for side in singles for pair in side for x in pair}
    parts = list(components(eq))
    states = {(0, 0, 0, 0): ()}
    for part in parts:
        delta = [0] * 4
        for x, color in part.items():
            if x in active:
                delta[x[0]] += 1 - 2 * color
        updated = {}
        for sums, history in states.items():
            for flip in range(2):
                key = tuple(a + (1 - 2 * flip) * b for a, b in zip(sums, delta))
                updated.setdefault(key, history + (flip,))
        states = updated
    first = next(iter(states))
    stats['max_states'] = max(stats['max_states'], len(states))
    feasible = next((s for s in states if all(abs(a) <= len(row)
                                             for a, row in zip(s, spare))), None)
    if feasible is None:
        stats['color_budget_reject'] += 1
        raise ValueError
    stats['reorient'] += int(first != feasible)
    colors = {x: bit ^ flip for part, flip in zip(parts, states[feasible])
              for x, bit in part.items()}
    for j in (0, 2):
        pairs = defaultdict(list)
        for u, v in singles[j // 2]:
            pairs[colors[u], colors[v]].append((u, v))
        for bit in (0, 1):
            a, b = pairs[0, bit], pairs[1, 1 - bit]
            while a and b:
                u, v = a.pop()
                w, z = b.pop()
                groups[j // 2].append(([u, w], [v, z]))
            for u, v in a + b:
                groups[j // 2].append(([u, spare[j].pop()], [v, spare[j + 1].pop()]))
        while spare[j]:
            groups[j // 2].append(([spare[j].pop(), spare[j].pop()],
                                    [spare[j + 1].pop(), spare[j + 1].pop()]))

    maps = [[None] * w for w in widths]
    for side in groups:
        for index, pair in enumerate(side):
            for x, y in pair:
                low = colors.get(x, 0)
                assert colors.get(y, 1 - low) != low
                j = x[0]
                for vertex, bit in ((x, low), (y, 1 - low)):
                    port = 2 * index + bit
                    if j % 2:
                        maps[j][port] = vertex[1]
                    else:
                        maps[j][vertex[1]] = port
    assert all(sorted(row) == list(range(len(row))) for row in maps)
    return evaluate(maps[0], maps[2], maps[1], maps[3])


def check(m, k, sizes):
    stats = Counter()
    n = m * k
    full = sorted({evaluate(*p) for p in product(permutations(range(m)),
                                                permutations(range(k)), repeat=2)})
    counts = {}
    for size in sizes:
        seen = accepted = 0
        for domain in combinations(range(n), size):
            possibilities = {tuple(p[i] for i in domain) for p in full}
            for images in permutations(range(n), size):
                seen += 1
                try:
                    output = partial(m, k, list(zip(domain, images)), stats)
                except ValueError:
                    assert images not in possibilities
                else:
                    assert images in possibilities
                    assert tuple(output[i] for i in domain) == images
                    accepted += 1
        assert seen == comb(n, size) ** 2 * factorial(size)
        counts[size] = [accepted, seen]
    return dict(widths=[m, k], full=len(full), counts=counts, stats=stats)


def paired_counts():
    count = 0
    for a, b, c, d in product(range(13), repeat=4):
        assert abs(a - d) + abs(b - c) == max(abs(a + b - c - d), abs(a + c - b - d))
        count += 1
    return count


if __name__ == "__main__":
    print(json.dumps(dict(count_identity=paired_counts(),
                          checks=[check(2, 2, range(5)), check(2, 4, (0, 1, 2, 3, 8)),
                                  check(4, 4, (2,))]), indent=2))
