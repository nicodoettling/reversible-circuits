"""Verify the finite cancellation and dictionary examples in parity-atlas.md."""

from itertools import combinations, product
import json


def all_flats(n):
    vectors = range(1 << n)
    directions = {frozenset({0})}
    for v in vectors:
        directions |= {plane.union(x ^ v for x in plane) for plane in directions}
    return {frozenset(a ^ x for x in p) for p in directions for a in vectors}


def check_cancel(n):
    skipped = equal = odd = 0
    flats = all_flats(n)
    for flat in flats:
        rank = len(flat).bit_length() - 1
        for monomial in range(1 << n):
            degree = monomial.bit_count()
            parity = sum(x & monomial == monomial for x in flat) % 2
            if rank > degree:
                assert parity == 0
                skipped += 1
            if rank == degree:
                equal += 1
                odd += parity
    assert odd > 0
    return dict(n=n, flats=len(flats), skipped=skipped, equal=equal, equal_odd=odd)


def solve(columns, goal):
    basis = {}
    for i, col in enumerate(columns):
        which = 1 << i
        while col:
            top = col.bit_length()
            if top not in basis:
                basis[top] = col, which
                break
            v, used = basis[top]
            col ^= v
            which ^= used
    solution = 0
    while goal:
        v, used = basis[goal.bit_length()]
        solution ^= used
        goal ^= v
    return [i for i in range(len(columns)) if solution & (1 << i)]


def pack(pairs):
    return sum(1 << (x * 32 + y) for x, y in pairs)


def check_dictionary():
    # Five bits, possible controls on the first four, fifth target.
    # Each nonidentity column accepts both target values. Many nonrecords cancel.
    universe = range(32)
    pairs = list(product(universe, repeat=2))
    cores = [{(x, x) for x in universe}]
    patterns = [m for m in range(16) if m.bit_count() <= 3]
    for m in patterns:
        cores.append({(x, y) for x, y in pairs if x & 15 == y & 15 and x & m == m})
    columns = list(map(pack, cores))
    # Add a witness variable: if x_0=1 allow both values in a dummy system.
    dummy = sum(1 for x, y in pairs for _ in range(2) if x & 1)
    assert dummy == 1024
    systems = queries = 0
    for ctrl in combinations(range(4), 3):
        m = sum(1 << i for i in ctrl)
        graph = {(x, x ^ (16 if x & m == m else 0)) for x in universe}
        choice = solve(columns, pack(graph))
        assert choice == [0, 1 + patterns.index(m)]
        systems += 1
        for inmask in range(32):
            outmask = 31 ^ inmask
            for addr in range(32):
                def selected(pair):
                    x, y = pair
                    return ((x & inmask) | (y & outmask)) == addr and x & 3 != 3

                expected = sum(map(selected, graph)) % 2
                actual = sum(selected(pair) for j in choice for pair in cores[j])
                actual += sum(selected(pair) for pair in pairs if pair[0] & 1) * 2
                assert actual % 2 == expected
                queries += 1
    return dict(columns=len(columns), systems=systems, queries=queries, dummy_witnesses=dummy)


if __name__ == "__main__":
    print(json.dumps(dict(flats=[check_cancel(n) for n in range(6)],
                          dictionary=check_dictionary()), indent=2, sort_keys=True))
