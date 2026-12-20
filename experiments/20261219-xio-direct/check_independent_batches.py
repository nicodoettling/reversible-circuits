"""Q76: distinct companion groups and reversible routing after pins."""
from itertools import product, permutations
import json


def schedules():
    meetings = 0
    for r in (2, 4, 8, 16):
        for calls in (1, 2, 3, 5, 9):
            size = 1 << (r * calls - 1).bit_length()
            partners = {(x, y): set() for x in range(r) for y in range(size)}
            for step in range(calls):
                seen = set()
                for intercept in range(size):
                    group = {(x, (intercept + step * x) % size) for x in range(r)}
                    assert len(group) == r and not group.intersection(seen)
                    seen.update(group)
                    for target in group:
                        others = group - {target}
                        assert not partners[target].intersection(others)
                        partners[target].update(others)
                        meetings += len(others)
                assert len(seen) == r * size
            assert all(len(p) == calls * (r-1) for p in partners.values())
    return meetings


def path(a, b):
    points = [a]
    while a != b:
        a ^= (a ^ b) & -(a ^ b)
        points.append(a)
    edges = list(zip(points, points[1:]))
    return edges + edges[-2::-1]


def wiring(perm):
    # Left-compose output swaps until each current image matches perm.
    current = list(range(len(perm)))
    edges = []
    for i, b in enumerate(perm):
        if current[i] == b:
            continue
        for u, v in path(current[i], b):
            assert (u ^ v).bit_count() == 1
            edges.append((u, v))
            current = [v if a == u else u if a == v else a for a in current]
    assert current == list(perm)
    for u, v in reversed(edges):
        current = [v if a == u else u if a == v else a for a in current]
    assert current == list(range(len(perm)))
    return len(edges)


def routing():
    queries = 0
    # j has two bits. Representative address is three bits. Include every
    # partial injection; -1 denotes a missing name, not a physical location.
    for addresses in product(range(-1, 8), repeat=4):
        used = [m for m in addresses if m >= 0]
        if len(set(used)) != len(used):
            continue
        for pins in product((-1, 0, 1), repeat=2):
            valid = [j for j in range(4) if all(b == -1 or j >> p & 1 == b
                                               for p, b in enumerate(pins))]
            width = len(valid)
            got = [-1] * width
            for high in range(8 // width):
                table = {low: addresses[j] % width for low, j in enumerate(valid)
                         if addresses[j] // width == high}
                rest = iter(sorted(set(range(width)) - set(table.values())))
                perm = [table[i] if i in table else next(rest) for i in range(width)]
                assert sorted(perm) == list(range(width))
                for i in table:
                    assert got[i] == -1
                    got[i] = high * width + perm[i]
            assert got == [addresses[j] for j in valid]
            queries += width
    return queries


if __name__ == "__main__":
    print(json.dumps(dict(directed_meetings=schedules(), pinned_lookups=routing(),
                          adjacent_swaps=sum(wiring(p) for w in (1, 2, 4, 8)
                                             for p in permutations(range(w)))),
                     sort_keys=True, indent=2))
