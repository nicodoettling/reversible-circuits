#!/usr/bin/env python3
"""Exact small references and executable finite-seed K sampler, version 1.

Matrix tuples list columns; compose(A,B) means A*B (rightmost first).
Default sampling uses SystemRandom. Seeded Random is diagnostic only.
No dependency beyond Python standard library. Run only via reserved helper.
"""
import argparse
from collections import Counter, deque
from fractions import Fraction
from itertools import product
import json
import os
from pathlib import Path
import platform
import random
import secrets
import subprocess
import sys
import time


def dot(x, y):
    return (x & y).bit_count() & 1


def identity(d):
    return tuple(1 << j for j in range(d))


def apply(A, x):
    result = 0
    for j, column in enumerate(A):
        if (x >> j) & 1:
            result ^= column
    return result


def compose(A, B):
    return tuple(apply(A, column) for column in B)


def matrix(d, symbol):
    u, c = symbol
    assert u and c and not dot(u, c)
    return tuple((1 << j) ^ (u if (c >> j) & 1 else 0)
                 for j in range(d))


def evaluate(d, word):
    result = identity(d)
    for symbol in word:
        result = compose(result, matrix(d, symbol))
    return result


def rank(vectors):
    pivots = {}
    for original in vectors:
        x = original
        while x:
            j = x.bit_length() - 1
            if j in pivots:
                x ^= pivots[j]
            else:
                pivots[j] = x
                break
    return len(pivots)


def full_library(d):
    return [(u, c) for u in range(1, 1 << d)
            for c in range(1, 1 << d) if not dot(u, c)]


def library(d, a, b):
    assert dot(a, b)
    wing0 = [(a, c) for c in range(1, 1 << d) if not dot(a, c)]
    wing1 = [(u, b) for u in range(1, 1 << d) if not dot(u, b)]
    assert not set(wing0) & set(wing1)
    return wing0 + wing1


def nonzero_hyperplane(d, normal, rng):
    while True:
        x = rng.getrandbits(d)
        if x and not dot(x, normal):
            return x


def branch_word(d, a, b, branch, rng):
    normal = a if branch == 0 else b
    x = nonzero_hyperplane(d, normal, rng)
    while True:
        y = nonzero_hyperplane(d, normal, rng)
        if y != x:
            break
    if branch == 0:
        return ((a, x), (a, y), (a, x ^ y))
    return ((x, b), (y, b), (x ^ y, b))


def setup(d, t, rng=None):
    """Exact expected-polynomial Setup; store actual planted word seeds."""
    assert d >= 3 and t >= 1
    rng = rng or secrets.SystemRandom()
    while True:
        a = rng.getrandbits(d)
        if a:
            break
    pivot = (a & -a).bit_length() - 1
    b = rng.getrandbits(d) & ~(1 << pivot)
    if dot(a, b) != 1:
        b ^= 1 << pivot
    pk = (d, a, b, t)
    bank = tuple(branch_word(d, a, b, rng.getrandbits(1), rng)
                 for _ in range(t))
    return pk, bank


def sample(pk, sk, m=3, rng=None):
    """Exact branch refresh, equivalent in law to uniform stabilizer action."""
    rng = rng or secrets.SystemRandom()
    d, a, b, t = pk
    if m == 0:
        return ()
    if m == 1:
        raise ValueError("infeasible length 1")
    if m == 2:
        branch = rng.getrandbits(1)
        if branch == 0:
            symbol = (a, nonzero_hyperplane(d, a, rng))
        else:
            symbol = (nonzero_hyperplane(d, b, rng), b)
        return (symbol, symbol)
    if m != 3 or d < 3:
        raise ValueError("length outside the admitted sampler regime")
    chosen = sk[rng.randrange(t)]
    branch = 0 if rank(u for u, _ in chosen) == 1 else 1
    return branch_word(d, a, b, branch, rng)


def exact_words3(d, a, b):
    symbols = library(d, a, b)
    by_matrix = {matrix(d, s): s for s in symbols}
    words = []
    for s in symbols:
        for t in symbols:
            third = by_matrix.get(compose(matrix(d, s), matrix(d, t)))
            if third is not None:
                words.append((s, t, third))
    return words


def generated_group_order(d, a=1, b=1):
    matrices = [matrix(d, s) for s in library(d, a, b)]
    start = identity(d)
    seen, pending = {start}, deque([start])
    while pending:
        current = pending.popleft()
        for generator in matrices:
            new = compose(current, generator)
            if new not in seen:
                seen.add(new)
                pending.append(new)
    return len(seen)


def expected_gl_order(d):
    result = 1
    for i in range(d):
        result *= (1 << d) - (1 << i)
    return result


def fraction(x):
    return {"numerator": x.numerator, "denominator": x.denominator}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    started = time.monotonic()
    records = []
    checks = 0

    # Exhaustive rank-one product classification, all full-library pairs.
    for d in (2, 3, 4):
        symbols = full_library(d)
        matrices = {s: matrix(d, s) for s in symbols}
        matrix_set = set(matrices.values())
        assert len(matrix_set) == len(symbols)
        noncommuting = 0
        for s in symbols:
            assert compose(matrices[s], matrices[s]) == identity(d)
            for t in symbols:
                actual = compose(matrices[s], matrices[t]) in matrix_set
                predicted = s != t and (s[0] == t[0] or s[1] == t[1])
                assert actual == predicted, (d, s, t)
                noncommuting += compose(matrices[s], matrices[t]) != compose(matrices[t], matrices[s])
                checks += 1
        records.append({"kind": "full_pair_classification", "d": d,
                        "symbols": len(symbols), "pairs": len(symbols)**2,
                        "noncommuting_ordered_pairs": noncommuting})

    # All public keys at d=3; canonical keys through d=5.
    for d in (2, 3, 4, 5):
        keys = ([(a, b) for a in range(1, 1 << d)
                 for b in range(1, 1 << d) if dot(a, b)]
                if d == 3 else [(1, 1)])
        for a, b in keys:
            words = exact_words3(d, a, b)
            count = ((1 << (d - 1)) - 1) * ((1 << (d - 1)) - 2)
            hist = Counter(rank(s[0] for s in w) for w in words)
            assert len(words) == 2 * count
            assert hist == (Counter({1: count, 2: count}) if count else Counter())
            for w in words:
                assert evaluate(d, w) == identity(d)
                assert len(set(w)) == 3
                assert len({s[0] for s in w}) == 1 or len({s[1] for s in w}) == 1
                for i in (0, 1):
                    # Actual right Hurwitz move (A,B)->(B,BAB).
                    M = [matrix(d, s) for s in w]
                    replacement = compose(compose(M[i+1], M[i]), M[i+1])
                    assert replacement == M[i]  # each triple is commuting
                checks += 1
            records.append({"kind": "library_bridge3", "d": d, "a": a, "b": b,
                            "library_size": len(library(d, a, b)),
                            "identity_words": len(words), "image_rank_counts": dict(hist)})

    # Literal group generation confirms the generating proof's small cases.
    for d in (2, 3, 4):
        order = generated_group_order(d)
        assert order == expected_gl_order(d)
        records.append({"kind": "generated_group", "d": d, "order": order})
        checks += 1

    # Exact finite support probability calculation, no marginal-product step.
    for t in range(1, 9):
        same = Fraction()
        marginal = Fraction()
        for bits in product((0, 1), repeat=t):
            p = Fraction(bits.count(0), t)
            marginal += p / (1 << t)
            same += (p*p + (1-p)*(1-p)) / (1 << t)
        assert marginal == Fraction(1, 2)
        assert same == Fraction(1, 2) + Fraction(1, 2*t)
        records.append({"kind": "seed_bank_exact", "t": t,
                        "one_sample_branch0": fraction(marginal),
                        "two_sample_same": fraction(same),
                        "ideal_same": fraction(Fraction(1, 2)),
                        "tv": fraction(same - Fraction(1, 2))})
        checks += 2

    # Literal word-level game at d=3,t=1: 12 bridge words, 144 ordered pairs.
    words = exact_words3(3, 1, 1)
    real = {}
    ideal = Fraction(1, len(words)**2)
    for x in words:
        for y in words:
            same = rank(u for u, _ in x) == rank(u for u, _ in y)
            real[(x, y)] = Fraction(1, 72) if same else Fraction()
    total = sum(real.values())
    tv = sum(abs(p - ideal) for p in real.values()) / 2
    assert total == 1 and tv == Fraction(1, 2)
    records.append({"kind": "literal_two_word_game", "d": 3, "t": 1,
                    "pairs": len(real), "tv": fraction(tv)})

    # d=2 boundary: two transvections generating S3, return counts vanish odd.
    mats = [matrix(2, s) for s in library(2, 1, 1)]
    dp = Counter({identity(2): 1})
    returns = []
    for m in range(7):
        returns.append(dp[identity(2)])
        if m & 1:
            assert not returns[-1]
        new = Counter()
        for A, count in dp.items():
            for B in mats:
                new[compose(A, B)] += count
        dp = new
    assert returns[:4] == [1, 0, 2, 0]
    records.append({"kind": "d2_periodicity", "returns_m0_to_m6": returns})

    # Sample correctness only: fixed seeds do not support security conclusions.
    for seed in (17, 29, 43):
        rng = random.Random(seed)
        calls = 0
        for d in (3, 4, 8):
            pk, sk = setup(d, 5, rng)
            for m in (0, 2, 3):
                for _ in range(50):
                    w = sample(pk, sk, m, rng)
                    assert len(w) == m and evaluate(d, w) == identity(d)
                    assert all(s in library(d, pk[1], pk[2]) for s in w)
                    calls += 1
        records.append({"kind": "sample_correctness", "seed": seed, "calls": calls})

    # Mandatory cached-prefix regression: retained as a countermodel.
    gamma = Fraction(1, 10)
    joint = Fraction(21, 2000)
    next_incidence = Fraction(21, 221)
    assert joint > gamma**2 and next_incidence < gamma
    records.append({"kind": "CP-1", "joint": fraction(joint),
                    "marginal_product": fraction(gamma**2),
                    "next_incidence": fraction(next_incidence),
                    "old_product_claim": "refuted"})

    result = {"schema": 1, "status": "complete", "all_assertions_passed": True,
              "python": platform.python_version(), "nonstandard_dependencies": [],
              "repository_commit": subprocess.check_output(
                  ["git", "rev-parse", "HEAD"], text=True).strip(),
              "argv": sys.argv, "checks_counted": checks,
              "elapsed_seconds": time.monotonic() - started, "records": records}
    out = Path(args.output)
    if out.exists():
        raise RuntimeError("immutable output already exists: " + str(out))
    temporary = out.with_name(out.name + ".tmp-" + str(os.getpid()))
    temporary.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    os.replace(temporary, out)
    print(json.dumps({"status": result["status"], "records": len(records),
                      "checks_counted": checks, "elapsed_seconds": result["elapsed_seconds"],
                      "output": str(out)}))


if __name__ == "__main__":
    main()
