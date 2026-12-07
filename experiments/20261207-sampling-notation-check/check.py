"""Exact checks of the count-based manuscript presentation, standard library only."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial
from pathlib import Path
import json
import platform
import subprocess

HERE = Path(__file__).resolve().parent
MAX_LENGTH = 8


def compose(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def inverse(a):
    return tuple(a.index(i) for i in range(len(a)))


def transposition(n, i, j):
    p = list(range(n))
    p[i], p[j] = p[j], p[i]
    return tuple(p)


def evaluate(word, n):
    p = tuple(range(n))
    for t in word:
        p = compose(p, t)
    return p


def count_layers(n, gates):
    layers = [Counter({tuple(range(n)): 1})]
    for _ in range(MAX_LENGTH):
        layer = Counter()
        for g, count in layers[-1].items():
            for t in gates:
                layer[compose(g, t)] += count
        layers.append(layer)
    return layers


def cycles(q):
    remaining = set(range(len(q)))
    answer = []
    while remaining:
        start = min(remaining)
        row, x = [], start
        while x in remaining:
            row.append(x)
            remaining.remove(x)
            x = q[x]
        answer.append(row)
    return answer


def convolution(a, b, k):
    return [sum((a[i] * b[j-i] for i in range(j+1)), Fraction())
            for j in range(k+1)]


def formula_star_count(q, k):
    n = len(q)
    rows = cycles(q)
    hub = next(row for row in rows if n-1 in row)
    mu = [len(hub)] + [len(row) for row in rows if row != hub and len(row) > 1]
    fixed = sum(len(row) == 1 for row in rows if row != hub)
    base = sum(mu) + len(mu) - 2
    result = Fraction()
    for z in range(fixed+1):
        parts = mu + [1]*z
        support = sum(parts)
        degree = k-base-2*z
        if support == 1:
            term = Fraction(k == 0)
        elif degree < 0:
            term = Fraction()
        else:
            coefficients = [Fraction(1)] + [Fraction()]*k
            for u in [1]*(support-2) + parts:
                factor = [Fraction(u**j, 2**j*factorial(j+1)) if j % 2 == 0
                          else Fraction() for j in range(k+1)]
                coefficients = convolution(coefficients, factor, k)
            numerator = factorial(k)
            for u in parts:
                numerator *= u
            term = Fraction(numerator, factorial(support))*coefficients[degree]
        result += comb(fixed, z)*term
    assert result.denominator == 1
    return int(result)


def sorted_word(word, n):
    word = list(word)
    pattern = [t[n-1] != n-1 for t in word]
    swaps = []
    while True:
        changed = False
        for i in range(len(word)-1):
            star, old = word[i], word[i+1]
            if star[n-1] != n-1 and old[n-1] == n-1:
                # star*old = old*(old^{-1}*star*old).
                word[i:i+2] = [old, compose(compose(inverse(old), star), old)]
                swaps.append(i)
                changed = True
        if not changed:
            break
    return tuple(word), pattern, swaps


def main():
    gates, stars, all_counts, star_counts = {}, {}, {}, {}
    for n in range(1, 6):
        gates[n] = [transposition(n, i, j) for i, j in combinations(range(n), 2)]
        stars[n] = [transposition(n, i, n-1) for i in range(n-1)]
        all_counts[n] = count_layers(n, gates[n])
        star_counts[n] = count_layers(n, stars[n])

    identity_counts = {f'S{n},m={length}': all_counts[n][length][tuple(range(n))]
                       for n, length in [(3, 4), (4, 4), (4, 6)]}
    assert identity_counts == {'S3,m=4': 27, 'S4,m=4': 120, 'S4,m=6': 3936}

    cases = Counter()
    for n in range(2, 6):
        old_endpoints = list(permutations(range(n-1)))
        endpoints = list(permutations(range(n)))
        u, v = [1], [0]
        for _ in range(MAX_LENGTH):
            u.append((n-1)*v[-1])
            v.append(u[-2]+(n-2)*v[-1])
        for length in range(MAX_LENGTH+1):
            for q in endpoints:
                assert formula_star_count(q, length) == star_counts[n][length][q]
                cases['scalar_star_count'] += 1
                if length:
                    assert star_counts[n][length][q] == sum(
                        star_counts[n][length-1][compose(q, t)] for t in stars[n])
                    cases['last_star_recurrence'] += 1
            for x in range(n):
                actual = sum(c for q, c in star_counts[n][length].items() if q[x] == n-1)
                assert actual == (u[length] if x == n-1 else v[length])
                cases['tracked_label_count'] += 1
            for g in endpoints:
                total = 0
                for k in range(length+1):
                    s = length-k
                    subtotal = 0
                    for lower in old_endpoints:
                        h = lower + (n-1,)
                        q = compose(inverse(h), g)
                        subtotal += all_counts[n-1][s][lower]*star_counts[n][k][q]
                    total += comb(length, k)*subtotal
                assert total == all_counts[n][length][g]
                cases['rank_decomposition'] += 1

            # Compare the explicitly summed approximate weights with RR.15.
            if n >= 3:
                d_old, d_star = comb(n-1, 2), n-1
                for g in endpoints:
                    parity = sum(g[i] > g[j] for i in range(n) for j in range(i+1, n)) % 2
                    if parity != length % 2:
                        continue
                    for k in range(length+1):
                        s = length-k
                        if s >= k:
                            count = sum(star_counts[n][k][compose(inverse(h+(n-1,)), g)]
                                        for h in old_endpoints)
                            weight = comb(length, k)*Fraction(2*d_old**s, factorial(n-1))*count
                            x = inverse(g)[n-1]
                            expected = n*comb(length, k)*d_old**s*(u[k] if x == n-1 else v[k])
                        else:
                            weight = comb(length, k)*Fraction(2*d_star**k, factorial(n))*sum(
                                all_counts[n-1][s].values())
                            expected = comb(length, k)*d_old**s*d_star**k
                        assert weight*Fraction(factorial(n), 2) == expected
                        cases['branch_weight_normalization'] += 1

        for length in range(5):
            for choices in product(stars[n], repeat=length):
                for x in range(n):
                    initial_count = u[length] if x == n-1 else v[length]
                    y, probability = x, Fraction(bool(initial_count))
                    for step, t in enumerate(choices):
                        j = length-step
                        denominator = u[j] if y == n-1 else v[j]
                        next_y = t[y]
                        numerator = u[j-1] if next_y == n-1 else v[j-1]
                        probability *= Fraction(numerator, denominator) if denominator else 0
                        y = next_y
                    word = choices[::-1]
                    assert evaluate(word, n)[x] == y
                    count = u[length] if x == n-1 else v[length]
                    expected = Fraction(1, count) if count and y == n-1 else 0
                    assert probability == expected
                    cases['tracked_label_word_probability'] += 1

    sorting = []
    for n, length in [(2, 0), (2, 2), (3, 4), (4, 4), (4, 6)]:
        tested = 0
        for word in product(gates[n], repeat=length):
            ordered, pattern, swaps = sorted_word(word, n)
            assert evaluate(ordered, n) == evaluate(word, n)
            k = sum(pattern)
            assert len(swaps) <= k*(length-k)
            restored = list(ordered)
            for i in reversed(swaps):
                old, star = restored[i:i+2]
                restored[i:i+2] = [compose(compose(old, star), inverse(old)), old]
            assert tuple(restored) == word
            tested += 1
        sorting.append({'N': n, 'm': length, 'words': tested})

    result = {'target': 'Uniform ordered words with a prescribed endpoint; count-identity checks',
              'composition': '(a b)(x)=a(b(x)); rightmost factor acts first',
              'max_count_length': MAX_LENGTH, 'ranks': [1, 2, 3, 4, 5],
              'cases': dict(cases), 'identity_counts': identity_counts,
              'stable_sort': sorting, 'seed': None,
              'randomness': 'None; deterministic exhaustive checks and exact fractions',
              'python': platform.python_version(), 'dependencies': 'standard library only',
              'commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
              'command': 'python3 -B experiments/20261207-sampling-notation-check/check.py',
              'all_passed': True,
              'limit': 'Finite checks support the notation translation; they do not prove asymptotic bounds.'}
    (HERE/'results.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'all_passed': True, 'cases': dict(cases),
                      'sorted_words': sum(row['words'] for row in sorting)}))


if __name__ == '__main__':
    main()
