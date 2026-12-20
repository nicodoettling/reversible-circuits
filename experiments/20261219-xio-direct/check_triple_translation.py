"""Q53 finite graph, mode and binary interpolation identities only."""

import json
from itertools import combinations, product


def rank(rows):
    pivots = {}
    for value in rows:
        while value:
            pivot = value.bit_length()
            if pivot not in pivots:
                pivots[pivot] = value
                break
            value ^= pivots[pivot]
    return len(pivots)


def cube():
    rows = []
    for value in range(1, 8):
        bits = [(value >> j) & 1 for j in range(3)]
        data = bits + [a * b for a, b in combinations(bits, 2)]
        rows.append(sum(a << j for j, a in enumerate(data)))
    checks = 0
    for size in range(1, 5):
        for selected in combinations(rows, size):
            assert rank(selected) == size
            checks += 1
    for coeff in range(128):
        assert sum(((x | 64) & coeff).bit_count() % 2 for x in rows) % 2 == coeff >> 6
    return checks


def graph():
    size = 29
    centers = (1, 5)
    options = [[(i, 0), (i, 1)] if i in centers else [(i, 0)] for i in range(size)]
    vertices = [v for part in options for v in part]
    edges = [e for i in range(size) for e in product(options[i-1], options[i])]
    edges.extend([((i, 0), (i+1, 0)) for i in (7, 9, 11)])
    degree = [sum(v in e for e in edges) for v in vertices]
    assert degree.count(2) == 21 and degree.count(3) == 10
    sets = [()] + [(i,) for i in range(size)] + [((i-1) % size, i) for i in range(size)]
    checked = 0
    modes = 0
    for first, second in product(range(2), repeat=2):
        bits = {1: first, 5: second}
        selected = [part[bits.get(i, 0)] for i, part in enumerate(options)]
        inactive = set(vertices).difference(selected)
        assert len(inactive) == 2
        # Public columns as linear forms on the parent W and 29 free bits.
        columns = {(i, j): (1 << (i + 1)) ^ j for i, j in vertices}
        initial = {z: bits.get(z[0], 0) for z in vertices}
        final = {z: initial[z] ^ (z in selected) for z in vertices}
        assert all(final[i, j] == (1-j) for i, j in vertices)
        initial_sum = final_sum = free_sum = 0
        for z in vertices:
            initial_sum ^= initial[z] * columns[z]
            final_sum ^= final[z] * columns[z]
            free_sum ^= (z in selected) * columns[z]
        assert initial_sum == first ^ second
        assert final_sum == initial_sum ^ free_sum
        modes += 1
        for gone in sets:
            touched = [k for k in centers if any(abs(k-i) <= 1 for i in gone)]
            assert len(touched) <= 1
            keep = set(selected[i] for i in range(size) if i not in gone)
            exposed = set(vertices) - keep
            assert len(exposed) <= 4
            for z in inactive:
                if z[0] not in touched:
                    assert not any(z in edge and set(edge) <= exposed for edge in edges)
            rows = [(1 << a[0]) ^ (1 << b[0]) for a, b in edges if {a, b} <= keep]
            assert rank(rows) == len(keep)-1
            # One independent column per surviving position; (P1) removes one bit.
            assert rank([columns[z] & ~1 for z in keep]) == len(keep)
            assert all(row.bit_count() == 2 for row in rows)
            checked += 1
    return dict(vertices=len(vertices), edges=len(edges), active=size, modes=modes,
                completed_terms=checked)


if __name__ == "__main__":
    print(json.dumps(dict(**graph(), cube_selections=cube(), cube_polynomials=128),
                     indent=2, sort_keys=True))
