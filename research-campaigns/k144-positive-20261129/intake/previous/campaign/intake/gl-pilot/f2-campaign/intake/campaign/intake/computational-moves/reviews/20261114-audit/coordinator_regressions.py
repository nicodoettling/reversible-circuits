"""Exact, independent scope/regression checks for the foreground audit."""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
import json
from pathlib import Path


def tv(left, right):
    return sum(abs(left.get(x, 0) - right.get(x, 0))
               for x in left.keys() | right.keys()) / 2


def mul(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def bridge_regression(n, r):
    identity = tuple(range(n))
    symbols = []
    for i in range(n):
        for j in range(i + 1, n):
            t = list(identity)
            t[i], t[j] = t[j], t[i]
            symbols.append(tuple(t))

    def evaluate(word):
        p = identity
        for i in word:
            p = mul(p, symbols[i])
        return p

    fibers = {}
    for word in product(range(len(symbols)), repeat=r):
        fibers.setdefault(evaluate(word), []).append(word)
    uniform_pairs = {}
    conditional_pairs = {}
    mirror = {}
    for fiber in fibers.values():
        for b in fiber:
            for c in fiber:
                conditional_pairs[b, c] = Fraction(1, len(symbols) ** r * len(fiber))
                word = b + c[::-1]
                assert evaluate(word) == identity
                mirror[word] = conditional_pairs[b, c]
                uniform_pairs[b, c] = Fraction(1)
    pair_count = len(uniform_pairs)
    uniform_pairs = {pair: Fraction(1, pair_count) for pair in uniform_pairs}
    uniform_word = {word: Fraction(1, len(mirror)) for word in mirror}
    exchangeable = all(conditional_pairs[b, c] == conditional_pairs[c, b]
                       for b, c in conditional_pairs)
    assert exchangeable
    distance = tv(mirror, uniform_word)
    if (n, r) == (4, 2):
        assert distance == Fraction(2, 15)
        assert tv(conditional_pairs, uniform_pairs) > 0
    return {"N": n, "r": r, "word_count": len(mirror),
            "mirror_tv_to_uniform_bridge": str(distance),
            "exchangeable": exchangeable,
            "equal_product_pairs_uniform": len(set(conditional_pairs.values())) == 1}


def failure_regression():
    n, m, r = 4, 4, 1
    identity = tuple(range(n))
    symbols = [p for p in permutations(range(n))
               if sum(x != y for x, y in zip(p, identity)) == 2]

    def evaluate(word):
        p = identity
        for i in word:
            p = mul(p, symbols[i])
        return p

    all_words = list(product(range(len(symbols)), repeat=m))
    good = [w for w in all_words if evaluate(w) == identity]
    uniform = {w: Fraction(1, len(good)) for w in good}
    prefixes = list(product(range(len(symbols)), repeat=m - r))
    prefix_good = Counter(w[:-r] for w in good)
    q = Counter()
    failure = ("FAIL",)
    for prefix in prefixes:
        completions = [w for w in good if w[:-r] == prefix]
        if not completions:
            q[failure] += Fraction(1, len(prefixes))
        for w in completions:
            q[w] += Fraction(1, len(prefixes) * len(completions))
    prefix_law = {w: Fraction(c, len(good)) for w, c in prefix_good.items()}
    prefix_iid = {w: Fraction(1, len(prefixes)) for w in prefixes}
    distance = tv(uniform, q)
    assert distance == tv(prefix_law, prefix_iid) == Fraction(4, 9)
    assert q[failure] == Fraction(4, 9)
    return {"N": n, "m": m, "r": r, "shared_failure_mass": str(q[failure]),
            "bridge_tv": str(distance), "prefix_tv": str(distance)}


def restricted_tests_regression():
    # Z2, symbols 0 and 1, length three, identity fiber: even parity words.
    fiber = [w for w in product((0, 1), repeat=3) if sum(w) % 2 == 0]
    uniform = {w: Fraction(1, len(fiber)) for w in fiber}
    output = {(0, 0, 0): Fraction(1, 2), (1, 0, 1): Fraction(1, 2)}
    tests = [lambda w: 0, lambda w: 1, lambda w: w[0]]
    for test in tests:
        assert sum(p * test(w) for w, p in uniform.items()) == sum(
            p * test(w) for w, p in output.items())
    assert tv(output, uniform) == Fraction(1, 2)
    # The refresh ignores its input, so Forget is perfect even for all tests.
    return {"model": "Z2, S={0,1}, r=3, endpoint=0",
            "fixed_test_class": "constants and first symbol",
            "Stat_error_for_class": "0", "Forget_error_for_class": "0",
            "tv_to_exact_heatbath": "1/2",
            "verdict": "perfect restricted-test games do not imply unique exact law"}


def small_group_regression():
    rows = []
    for nbits in (3, 4, 5):
        N = 2 ** nbits
        for j in (1, nbits):
            counts = Counter({0: 1})
            for _ in range(2 * j):
                following = Counter()
                for x, count in counts.items():
                    following[(x + 1) % N] += count
                    following[(x - 1) % N] += count
                counts = following
            theta = Fraction((N // 2) * counts[0], 2 ** (2 * j)) - 1
            assert theta >= Fraction(1, 4)
            if nbits >= 4:
                assert theta > Fraction(1, 4)
            rows.append({"N": N, "log2_N": nbits, "m": 2 * j,
                         "density_defect": str(theta)})
    # For j<N/2 the j-step reachable even/odd coset has j+1 points.
    # Cauchy-Schwarz gives theta_(2j)>=N/[2(j+1)]-1. Density <=1/4
    # therefore requires m=2j >=4N/5-2, or already m>=N.
    return {"model": "cyclic Z_(2^n), S={+1,-1}", "rows": rows,
            "dense_length_lower_bound": "m>=4N/5-2",
            "verdict": "small log group size alone does not ensure fast density onset"}


def integrated_scope_examples():
    columns = (1, 2, 4, 8, 15)

    def parity(word):
        c = 0
        for i in word:
            c ^= 1 << i
        return c

    def syndrome(c):
        value = 0
        for i, column in enumerate(columns):
            if c >> i & 1:
                value ^= column
        return value

    code = [c for c in range(32) if syndrome(c) == 0]
    assert code == [0, 31]
    words = [w for w in product(range(5), repeat=5) if syndrome(parity(w)) == 0]
    assert len(words) == 120 and {parity(w) for w in words} == {31}
    assert all(sorted(w) == list(range(5)) for w in words)
    # Adjacent swaps connect every ordering, so one realized parity is not
    # a reducibility witness even with 2r<dmin and a matching nonzero codeword.
    labels = (1, 2, 3)
    identity_words = [w for w in permutations(range(3))
                      if labels[w[0]] ^ labels[w[1]] ^ labels[w[2]] == 0]
    solutions = [(x, y) for x, y in product((0, 1), repeat=2)
                 if x * labels[0] ^ y * labels[1] == labels[2]]
    assert len(identity_words) == 6 and solutions == [(1, 1)]
    return {"odd_confinement": {"n": 4, "M": 5, "m": 5, "r": 2,
                                "dmin": 5, "word_count": 120,
                                "realized_parity_count": 1, "connected_by_swaps": True},
            "unique_decoding_not_word": {"unique_decodings": 1,
                                         "different_identity_words": len(identity_words)}}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    results = {"kind": "exact finite regressions, not asymptotic certification",
               "bridge": [bridge_regression(n, r) for n, r in ((3, 2), (4, 2), (4, 3))],
               "failure": failure_regression(),
               "restricted_tests": restricted_tests_regression(),
               "small_group": small_group_regression(),
               "integrated_scope_examples": integrated_scope_examples()}
    Path(args.out).write_text(json.dumps(results, indent=2) + "\n")
    print("PASS: mirror, failure, restricted-test and slow small-group regressions")


if __name__ == "__main__":
    main()
