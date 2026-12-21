"""Check Q199's weighted state mergers against full history enumeration."""

from collections import defaultdict
from fractions import Fraction as Q
import json

ETA = Q(1, 16)
N = 4
H = 8
ZERO = (0,) * N


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def replies(t, a, direction):
    # The price menus depend on the inserted direction. The selected
    # q dominates every u there but not necessarily on a single entry.
    j = min(range(N), key=lambda k: (direction[k], (k+t+a) % N))
    k = max(range(N), key=lambda k: (direction[k], (k+t+a) % N))
    for bit, prob in enumerate((Q(1, 3), Q(2, 3))):
        target = (a+bit+t) % 2
        u = tuple(Q((x == j) - (x == k), 2) if bit else 0 for x in range(N))
        yield target, prob, u


def check():
    weights = {0: (Q(1),)*N}
    paths = [(0, Q(1), (Q(1),)*N, ZERO)]
    columns_differ = False
    merges = 0
    for t in range(H):
        table = {}
        next_weights = defaultdict(lambda: ZERO)
        for a, row in weights.items():
            v = tuple(x/sum(row) for x in row)
            options = list(replies(t, a, v))
            q = max([ZERO] + [u for _, _, u in options], key=lambda u: dot(v, u))
            table[a] = []
            for target, prob, u in options:
                delta = tuple(x-y for x, y in zip(u, q))
                assert dot(v, delta) <= 0
                table[a].append((target, prob, delta))
                inc = tuple(prob*x*(1+ETA*d) for x, d in zip(row, delta))
                next_weights[target] = add(next_weights[target], inc)
        weights = next_weights
        paths = [(new, mass*prob,
                  tuple(x*(1+ETA*d) for x, d in zip(prod, delta)), add(total, delta))
                 for a, mass, prod, total in paths for new, prob, delta in table[a]]
        assert sum(p[1] for p in paths) == 1
        for a, row in weights.items():
            explicit = [p for p in paths if p[0] == a]
            if len(explicit) > 1:
                merges += 1
            assert row == tuple(sum(prob*prod[l] for _, prob, prod, _ in explicit)
                                for l in range(N))
            columns_differ |= len(set(row)) > 1
        assert sum(map(sum, weights.values())) <= N
    assert merges and columns_differ
    best = max(paths, key=lambda p: p[3][0])
    assert best[3][0] > 0
    # Check every tail event on every coordinate, without logarithms.
    count = 0
    for j in range(N):
        for threshold in {p[3][j] for p in paths}:
            event = [p for p in paths if p[3][j] >= threshold]
            assert sum(p[1]*p[2][j] for p in event) <= N
            count += 1
    return {"trials": H, "states": len(weights), "histories": len(paths),
            "merged_rows_checked": merges, "different_column_weights": columns_differ,
            "rare_path_probability": str(best[1]),
            "positive_cumulative_entry": str(best[3][0]), "tail_checks": count}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2, sort_keys=True))
