"""Exact transcript test for two interventions and one correlated oracle."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb

from check_endpoint import report


def run(table, self_point, bit, sample):
    # Query self, move to a different address selected by that bit, then
    # to an address chosen from both other answers. Stop on any cross probe.
    path = []
    def lookup(p):
        if p in sample and p != self_point:
            return None
        value = bit if p == self_point else table[p]
        path.append((p, value))
        return value

    loc = self_point
    x = lookup(loc)
    y = lookup((loc + 1 + x) % len(table))
    if y is None:
        return None
    z = lookup((loc + 3 + x + 2*y) % len(table))
    if z is None:
        return None
    return tuple(path), y ^ z


def check():
    # The even-parity distribution on 12 points is 11-wise independent.
    # Two sample points take at most 2*(1+2*2) distinct addresses.
    n = 12
    size = 2
    probes = 3
    rows = list(product(range(2), repeat=n))
    addresses = list(combinations(range(n), size))
    totals = [0, 0]
    keys = [0, 0]
    for sample in addresses:
        tables = [defaultdict(Counter) for _ in range(2)]
        for row in rows:
            paths = tuple(run(row, r, bit, sample)
                          for r in sample for bit in (0,1))
            if None in paths:
                continue
            actual = tuple(row[i] for i in sample)
            assert len({p for path, _ in paths for p, _ in path}) <= 10
            for idx in range(2):
                if idx and sum(row) % 2:
                    continue
                tables[idx][paths][actual] += 1
                totals[idx] += 1
        assert tables[0].keys() == tables[1].keys()
        for idx, tab in enumerate(tables):
            keys[idx] += len(tab)
            for path, counts in tab.items():
                assert len(counts) == 1 << size
                assert len(set(counts.values())) == 1
                # Template always returns zero. Each point with a bad
                # intervention costs a factor of at least two.
                forcing = sum(path[2*i][1] or path[2*i+1][1] for i in range(size))
                valid = sum(num for answer, num in counts.items()
                            if all(path[2*i+bit][1] == 0
                                   for i, bit in enumerate(answer)))
                assert (1 << forcing)*valid <= sum(counts.values())
                if idx == 0:
                    assert sum(counts.values()) == 2*sum(tables[1][path].values())
    assert totals[0] == 2*totals[1] > 0
    report("self and cross probes", full_oracles=len(rows),
           limited_oracles=len(rows)//2, distinct_address_pairs=len(addresses),
           queries_per_run=probes, surviving=totals, transcript_groups=keys)


def check_moments():
    count = 0
    for j in range(1, 21):
        # Number of fair orientations on j forced coordinates.
        for r in range(j+1):
            all_assignments = 1 << j
            allowed = sum(comb(j-r, i) for i in range(j-r+1))
            assert allowed * (1 << r) == all_assignments
            count += 1
    report("cost of forced coordinates", comparisons=count)
    for n_log in (16, 20, 32, 64):
        n = 1 << n_log
        a = 24
        cap = n**a
        q = 1 << (n_log//2)
        m = 2*n*cap
        J = m//(2*q+1)
        assert J*(2*q+1) <= m
        rate = J//200 - 2*cap - 4
        report("exact exceptional exponent example", n_log=n_log, a=a, q=q,
               exponent_per_private_length=rate//cap,
               enough_for_two_private_lengths=(rate >= 2*cap))


if __name__ == "__main__":
    check()
    check_moments()
