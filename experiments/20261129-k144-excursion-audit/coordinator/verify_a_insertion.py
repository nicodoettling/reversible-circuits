"""Independent small-field checks of the protected native matrix polygon."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import os
from pathlib import Path
import platform
import random
import sys
import tempfile


def times(x, y):
    value = 0
    while y:
        if y & 1:
            value ^= x
        y >>= 1
        x <<= 1
        if x & 8:
            x ^= 0b1011
    return value


def inverse(x):
    return next(y for y in range(1, 8) if times(x, y) == 1)


IDENTITY = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def add_row(matrix, i, j, a):
    rows = list(matrix)
    rows[i] = tuple(x ^ times(a, y) for x, y in zip(rows[i], rows[j]))
    return tuple(rows)


def factor(matrix):
    """If matrix has determinant one, factor it into elementary left shears."""
    operations = []

    def apply(i, j, a):
        nonlocal matrix
        operations.append((i, j, a))
        matrix = add_row(matrix, i, j, a)

    for i in range(3):
        if not matrix[i][i]:
            pivot = next((k for k in range(i + 1, 3) if matrix[k][i]), None)
            if pivot is None:
                return None
            apply(i, pivot, 1)
        for j in range(3):
            if i != j and matrix[j][i]:
                apply(j, i, times(matrix[j][i], inverse(matrix[i][i])))
    for i in range(2):
        a = inverse(matrix[i][i])
        if a != 1:
            # Apply W(a) W(1) on the left, reading the factors rightmost first.
            j = i + 1
            for b in (1, a):
                apply(i, j, b)
                apply(j, i, inverse(b))
                apply(i, j, b)
    if matrix != IDENTITY:
        return None
    assert len(operations) <= 27
    return operations


def product(shears):
    matrix = IDENTITY
    for i, j, a in reversed(shears):
        matrix = add_row(matrix, i, j, a)
    return matrix


def formal(word, axis, symbols):
    shears = []
    for tag in word:
        h, i, j, c = symbols[tag]
        if h == axis and c in ("I", "B"):
            shears.append((i, j, 1 if c == "I" else 2))
    return product(shears)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    exp = args.snapshot / "experiments/20261129-k144-hardness-linear"
    for role in ("coordinator", "r1-established-reduction", "r2-distributional-construction"):
        sys.path.insert(0, str(exp / role))
    import axis_stream_v1 as sorter
    import winding_six_001 as sweeps
    from cosets_v2 import native

    invertible_binary = 0
    for bits in itertools.product((0, 1), repeat=9):
        matrix = tuple(tuple(bits[i:i+3]) for i in (0, 3, 6))
        ops = factor(matrix)
        if ops is not None:
            assert product(ops) == matrix
            invertible_binary += 1
    assert invertible_binary == 168
    for i, j in itertools.permutations(range(3), 2):
        for a in range(8):
            tags = sweeps.fast_sweep(0, i, j, a)
            assert formal(tags, 0, native.SYMBOLS) == add_row(IDENTITY, i, j, a)
            assert len(tags) <= 6 * 3 + 2
            # For each actual coordinate basis, check f(B) by applying native shift powers.
            for s in (17, 31):
                for bit in range(3*s):
                    pivot = 1 << bit
                    x = (pivot >> (s*j)) & ((1 << s)-1)
                    term = x
                    value = 0
                    for degree in range(3):
                        if (a >> degree) & 1:
                            value ^= term
                        term = (term >> 1) | ((term & 1) << (s-1))
                    point = (pivot, 1, 1, 1, 1, 1)
                    assert native.eval_word(s, tuple(native.SYMBOLS[t] for t in tags), point) == (
                        pivot ^ (value << (s*i)), 1, 1, 1, 1, 1)
    g = native.SYMBOLS.index((0, 1, 2, "G"))
    rows = []
    for seed in (11, 47, 211, 601, 1009):
        rng = random.Random(seed)
        matrix = IDENTITY
        for _ in range(35):
            i, j = rng.sample(range(3), 2)
            matrix = add_row(matrix, i, j, rng.randrange(1, 8))
        ops = factor(matrix)
        assert ops is not None and product(ops) == matrix and matrix != IDENTITY
        sides = []
        for h in range(6):
            tags = tuple(tag for i, j, a in ops for tag in sweeps.fast_sweep(h, i, j, a))
            sides.append((g, g) + tags + (g, g))
        x = sum(sides, ())
        y = sides[2]
        word = x + y + x[::-1] + y[::-1]
        assert len(word) % 2 == 0
        assert all(formal(sorter.residual(x), h, native.SYMBOLS) == matrix for h in range(6))
        assert all(formal(sorter.residual(word), h, native.SYMBOLS) == IDENTITY for h in range(6))
        for s in (17, 31):
            native_word = tuple(native.SYMBOLS[t] for t in word)
            for _ in range(4):
                point = tuple(rng.randrange(1, 1 << (3*s)) for _ in range(6))
                assert native.eval_word(s, native_word, point) == point
        rows.append({"seed": seed, "matrix": matrix, "ops": len(ops),
                     "native_length": len(word), "swept_forward_length": len(x)})
    result = {"job": "j002", "field": "F2[X]/(X^3+X+1)", "s": [17, 31],
              "python": platform.python_version(), "all_binary_matrices": 512,
              "binary_invertible": invertible_binary, "full_root_coefficient_pairs": 48,
              "faithful_single_axis_basis_evaluations": 48 * 3 * (17 + 31),
              "alphabet": 144, "six_axis_examples": rows,
              "column_check_scope": "One-axis I,B only; the random native points in the polygons are diagnostics.",
              "excluded": "Full-J setup, actual final simulation, enumeration of the asymptotic forbidden set.",
              "source_sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (
                  Path(native.__file__), Path(sweeps.__file__), Path(sorter.__file__))}}
    with tempfile.NamedTemporaryFile("w", prefix=".j002-", dir=args.output.parent, delete=False) as out:
        json.dump(result, out, indent=2)
        out.write("\n")
        tmp = out.name
    os.replace(tmp, args.output)
    print("j002 verified 48 native shears, 168 binary matrices, and five six-axis polygons")


if __name__ == "__main__":
    main()
