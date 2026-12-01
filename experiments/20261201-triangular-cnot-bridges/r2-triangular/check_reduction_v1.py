"""Finite exact difference checks for the arbitrary closed-base weight oracle."""
import argparse
from collections import Counter
import hashlib
from itertools import combinations
import json
from math import comb, factorial
from pathlib import Path
import platform

from extension_v1 import FixedBaseLifts, base_profile


def distant(a, j):
    if j == a + 1:
        return [a]
    upper = list(range(a, j - 1))
    lower = upper[1:]
    return upper + [j-1] + upper[::-1] + lower + [j-1] + lower[::-1]


def block(elements, b, dwell):
    outward = [s for a in elements for s in distant(a, b)]
    return outward + [1, 1] * dwell + outward[::-1]


def stars(slots, count):
    if count == 0:
        return 1
    return comb(slots + count - 1, count) if slots else 0


def character_count(b, histogram, budget):
    """Average products (1−sign(v)z)^−1 over all binary dual vectors."""
    signed_total = 0
    size = histogram.total()
    for dual in range(1 << b):
        minus = sum(amount for v, amount in histogram.items()
                    if (v & dual).bit_count() % 2)
        plus = size - minus
        signed_total += sum((-1) ** r * stars(minus, r) * stars(plus, budget-r)
                            for r in range(budget+1))
    q, remainder = divmod(signed_total, 1 << b)
    assert not remainder and q >= 0
    return q


def covers(m, sets):
    k = m // 3
    return sum(len({x for a in chosen for x in a}) == m
               for chosen in combinations(sets, k))


def fixture(name, m, sets):
    k = m // 3
    expect = covers(m, sets)
    if k % 2 == 0:
        sets = sets + [(m+1, m+2, m+3)]
        m += 3
        k += 1
    b = m + 1
    budget = k + 1
    baseline = [s for a in sets for s in block(a, b, 0)] + block(range(1, m+1), b, 0)
    fixed, columns = base_profile(b+1, baseline)
    assert fixed
    baseline_histogram = Counter(columns)
    answers = []
    matrix = []
    for t in range(k+1):
        row = []
        for u in (0, 1):
            word = [s for a in sets for s in block(a, b, t)] + block(range(1, m+1), b, u)
            fixed, columns = base_profile(b+1, word)
            assert fixed
            prediction = baseline_histogram.copy()
            for a in sets:
                v = (1 << m) + sum(1 << (x-1) for x in a)
                prediction[v] += 2*t
            prediction[(1 << b) - 1] += 2*u
            assert Counter(columns) == prediction
            count = character_count(b, Counter(columns), budget)
            if k == 1:
                assert FixedBaseLifts(b+1, word, budget).count == count
            row.append(count)
            answers.append(dict(t=t, u=u, base_length=len(word), K=budget, extensions=count))
        matrix.append(row)
    difference = sum((-1)**(k-t) * comb(k,t) * (d[1]-d[0]) for t,d in enumerate(matrix))
    denominator = factorial(k) * 2**(k+1)
    result, remainder = divmod(difference, denominator)
    assert not remainder and result == expect
    return dict(name=name, k_after_padding=k, augmented_triples=len(sets),
                enumerated_cover_count=expect, recovered_cover_count=result,
                difference=difference, denominator=denominator, queries=answers)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--source-commit", required=True)
    args = parser.parse_args()
    if args.out.exists():
        raise FileExistsError(args.out)
    cases = [
        fixture("missing triple", 3, []),
        fixture("one triple", 3, [(1, 2, 3)]),
        fixture("labeled duplicate", 3, [(1, 2, 3), (1, 2, 3)]),
        fixture("forced padding, complete on six", 6, list(combinations(range(1, 7), 3))),
        fixture("intersecting triples", 9, [(1,2,3), (1,4,5), (1,6,7), (1,8,9)]),
        fixture("complete on nine", 9, list(combinations(range(1, 10), 3))),
    ]
    script = Path(__file__).resolve()
    out = dict(status="pass", python=platform.python_version(), dependencies="standard library",
               source_commit=args.source_commit, deterministic=True,
               source_sha256={p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                              for p in (script, script.with_name("extension_v1.py"))}, cases=cases)
    temp = args.out.with_suffix(".tmp")
    with temp.open("x") as stream:
        json.dump(out, stream, indent=2, sort_keys=True)
        stream.write("\n")
    temp.replace(args.out)


if __name__ == "__main__":
    main()
