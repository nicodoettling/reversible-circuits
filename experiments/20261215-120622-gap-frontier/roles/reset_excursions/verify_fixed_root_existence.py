"""Exhaustive even fixed-root counts for two literal DM.3 instructions.

Products act rightmost first. This deterministic, standard-library-only check
enumerates all (i, j, eta) instructions and all even input permutations in S3
and S4; it does not condition instruction strings on a reference trajectory.
Run from any directory with Python 3; output is written beside this script.
"""

import itertools
import json
from pathlib import Path


def multiply(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def transposition(n, i, j):
    p = list(range(n))
    p[i], p[j] = p[j], p[i]
    return tuple(p)


def parity(p):
    return sum(
        p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p))
    ) % 2


def enumerate_counts(n):
    permutations = list(itertools.permutations(range(n)))
    index = {p: k for k, p in enumerate(permutations)}
    even = [index[p] for p in permutations if parity(p) == 0]
    transpositions = [
        transposition(n, *edge) for edge in itertools.combinations(range(n), 2)
    ]
    maps = []
    for i in range(n):
        for j in range(n):
            for eta in transpositions:
                outputs = []
                for p in permutations:
                    x = p.index(i)
                    gate = eta if x == j else transposition(n, x, j)
                    outputs.append(index[multiply(p, gate)])
                maps.append((outputs, dict(i=i, j=j, eta=eta)))

    counts = {}
    first_rootless = None
    for first, first_instruction in maps:
        for second, second_instruction in maps:
            count = sum(second[first[x]] == x for x in even)
            counts[count] = counts.get(count, 0) + 1
            if count == 0 and first_rootless is None:
                first_rootless = [first_instruction, second_instruction]

    assert len(maps) == n * n * (n * (n - 1) // 2)
    assert sum(counts.values()) == len(maps) ** 2
    assert first_rootless is not None
    return dict(
        N=n,
        length=2,
        fixed_root_count_distribution=counts,
        no_even_fixed_root_example=first_rootless,
    )


if __name__ == "__main__":
    results = [enumerate_counts(n) for n in (3, 4)]
    serialized = json.dumps(results, indent=2) + "\n"
    Path(__file__).with_name("fixed_root_existence_checks.json").write_text(
        serialized, encoding="utf-8"
    )
    print(serialized, end="")
