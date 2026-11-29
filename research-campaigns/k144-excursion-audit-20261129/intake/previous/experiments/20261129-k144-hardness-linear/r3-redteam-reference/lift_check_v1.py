"""Exact small M1 I-shear controls for the aligned square length lift."""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json
from math import comb
import os
from pathlib import Path
import platform
import tempfile


def evaluate(word, roots):
    images = []
    for initial in (1, 2, 4):
        state = initial
        for letter in reversed(word):
            row, column = roots[letter]
            state ^= ((state >> column) & 1) << row
        images.append(state)
    return tuple(images)


def bridges(length, roots):
    return [word for word in product(range(len(roots)), repeat=length)
            if evaluate(word, roots) == (1, 2, 4)]


def marks(word):
    return sum(word[i] == word[i + 1] for i in range(0, len(word), 2))


def proposals(shorter, n, k, d):
    counts = Counter()
    for source in shorter:
        for positions in combinations(range(n), k):
            slots = set(positions)
            for colors in product(range(d), repeat=k):
                inserted = iter(colors)
                remaining = iter(source)
                result = []
                for slot in range(n):
                    if slot in slots:
                        a = next(inserted)
                        result.extend((a, a))
                    else:
                        result.extend((next(remaining), next(remaining)))
                counts[tuple(result)] += 1
    return counts


def case(roots, m, k, b):
    d = len(roots)
    full = bridges(m, roots)
    source = bridges(m - 2 * k, roots)
    observed = proposals(source, m // 2, k, d)
    true = set(full)
    assert all(word in true for word in observed)
    expected = {word: comb(marks(word), k) for word in full}
    assert all(observed[word] == multiplicity for word, multiplicity in expected.items())
    total = len(source) * comb(m // 2, k) * d**k
    assert sum(observed.values()) == total
    threshold = comb(b, k)
    assert threshold > 0
    mass = {word: min(threshold, count) for word, count in expected.items()}
    accepted = sum(mass.values())
    assert accepted > 0
    probability = Fraction(accepted, total)
    lower = Fraction(threshold, comb(m // 2, k))
    assert probability >= lower
    retained = Fraction(accepted, threshold * len(full))
    bad = Fraction(sum(marks(w) < b for w in full), len(full))
    tv = sum(abs(Fraction(y, accepted) - Fraction(1, len(full))) for y in mass.values()) / 2
    assert tv <= 1 - retained <= bad
    return dict(roots=roots, m=m, k=k, b=b, full=len(full), source=len(source),
                reachable=len(observed), proposal_count=total,
                mark_histogram=dict(sorted(Counter(map(marks, full)).items())),
                rejection_acceptance=str(probability), rejection_lower_bound=str(lower),
                matched_target_thinning_loss=str(1 - retained),
                total_variation=str(tv), shortage_probability=str(bad))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = args.output
    if output.exists():
        raise FileExistsError(output)
    # e01,e12,e02 generate the true constant I-shear UT3 slice. The first
    # two of the alternate commuting roots generate a Klein four slice.
    ut = ((0, 1), (1, 2), (0, 2))
    klein = ((0, 1), (0, 2))
    rows = [case(roots, m, k, b) for roots in (ut, klein)
            for m in (4, 6, 8) for k, b in ((1, 1), (1, 2), (2, 2))]
    data = dict(python=platform.python_version(), s=15, seed=None, rows=rows,
                duplicate_and_weight_checks=True, exact_rational=True)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf8", dir=output.parent,
                                     prefix=".lift-", delete=False) as tmp:
        json.dump(data, tmp, indent=2, sort_keys=True)
        tmp.write("\n")
        temporary = Path(tmp.name)
    os.replace(temporary, output)


if __name__ == "__main__":
    main()
