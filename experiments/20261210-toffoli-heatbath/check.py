"""Deterministic, standard-library checks; products act rightmost first."""
from itertools import combinations, permutations, product
from pathlib import Path
import hashlib
import json
import platform
import subprocess

HERE = Path(__file__).resolve().parent


def compose(p, q):
    return tuple(p[y] for y in q)


def evaluate(word, degree):
    p = tuple(range(degree))
    for g in word:
        p = compose(p, g)
    return p


def gate(n, controls, target):
    mask = sum(1 << c for c in controls)
    return tuple(x ^ (1 << target) if x & mask == mask else x
                 for x in range(1 << n))


def swap(degree, a, b):
    p = list(range(degree))
    p[a], p[b] = p[b], p[a]
    return tuple(p)


def run():
    checks = {}
    smoke = []
    for degree, length, expected in ((3, 4, 27), (4, 4, 120), (4, 6, 3936)):
        alphabet = [swap(degree, a, b) for a, b in combinations(range(degree), 2)]
        identity = tuple(range(degree))
        count = sum(evaluate(w, degree) == identity
                    for w in product(alphabet, repeat=length))
        assert count == expected
        smoke.append(dict(N=degree, m=length, count=count))
    checks['transposition_evaluator_smoke'] = smoke

    odd = []
    for n in range(2, 8):
        a, b, c = gate(n, (), 0), gate(n, (0,), 1), gate(n, (), 1)
        assert evaluate((a, b, a, b, c), 1 << n) == tuple(range(1 << n))
        odd.append(dict(library='NCT', n=n, length=5))
    for n in range(4, 8):
        a, b, c = gate(n, (0, 1), 2), gate(n, (0, 1), 3), gate(n, (0, 2), 1)
        assert evaluate((a, b, c) * 3, 1 << n) == tuple(range(1 << n))
        assert evaluate((a, b, c), 1 << n) != tuple(range(1 << n))
        abc = evaluate((a, b, c), 1 << n)
        for x, y in enumerate(abc):
            expected = x
            if x & 1:
                u, v, w = [(x >> j) & 1 for j in (1, 2, 3)]
                expected = (x & ~14) | ((u ^ v) << 1) | (u << 2) | ((w ^ u ^ v) << 3)
            assert y == expected
        odd.append(dict(library='pure Toffoli', n=n, length=9))
    checks['odd_identity_relations'] = odd

    n = 5
    a, b = gate(n, (0, 1), 2), gate(n, (2, 3), 4)
    conjugate = evaluate((a, b, a), 1 << n)
    nct = [gate(n, controls, target) for target in range(n)
           for k in range(3)
           for controls in combinations([j for j in range(n) if j != target], k)]
    assert conjugate not in nct
    for x, y in enumerate(conjugate):
        bits = [(x >> j) & 1 for j in range(n)]
        expected = x ^ (((bits[2] & bits[3]) ^
                         (bits[0] & bits[1] & bits[3])) << 4)
        assert y == expected
    checks['conjugation'] = dict(n=n, nct_alphabet_size=len(nct),
                                 conjugate_is_nct=False)

    support = []
    for n in range(3, 8):
        g = gate(n, (0, 1), 2)
        pairs = sum(x < y for x, y in enumerate(g))
        assert pairs == 2 ** (n - 3)
        support.append(dict(n=n, disjoint_transpositions=pairs))
    checks['ordinary_toffoli_cycle_type'] = support

    # All width-two Boolean functions have a four-term algebraic normal form.
    for coeff in product((0, 1), repeat=4):
        factors = [g for bit, g in zip(coeff, (gate(3, (), 2), gate(3, (0,), 2),
                    gate(3, (1,), 2), gate(3, (0, 1), 2))) if bit]
        expected = tuple(x ^ ((coeff[0] ^ (coeff[1] & (x & 1)) ^
                         (coeff[2] & ((x >> 1) & 1)) ^
                         (coeff[3] & (x & 1) & ((x >> 1) & 1))) << 2)
                         for x in range(8))
        assert evaluate(factors, 8) == expected
    checks['width_two_anf_compilations'] = 16

    alternating = 0
    for n in (4, 5, 6):
        for i, j, p, q in permutations(range(4)):
            a, b = gate(n, (j, p), i), gate(n, (i, q), j)
            c, d = gate(n, (j, q), i), gate(n, (i, p), j)
            assert evaluate((a, b, a, b), 1 << n) == evaluate((c, d, c, d), 1 << n)
            alternating += 1
    checks['alternating_pair_nonfrozen_relation'] = alternating

    # Minimal factorization lemma in proof.md reduces full hypercube fibers
    # to orderings of the induced star edges. This check is not full alphabet
    # enumeration; that reduction is a separate mathematical argument.
    star_checks = []
    for n in (5, 6, 7):
        degree = 1 << n
        alphabet = [swap(degree, 0, 1 << j) for j in range(n)]
        assert evaluate(alphabet * (n + 1), degree) == tuple(range(degree))
        for r in (3, 4, 5):
            for start in range(n):
                window = [alphabet[(start + k) % n] for k in range(r)]
                target = evaluate(window, degree)
                count = sum(evaluate(w, degree) == target for w in permutations(window))
                assert count == 1
                star_checks.append(dict(n=n, r=r, start=start,
                                        minimal_star_factorizations=count))
    checks['hypercube_frozen_windows_after_proved_reduction'] = star_checks

    return dict(metadata={
        'commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
        'python': platform.python_version(), 'dependencies': 'standard library only',
        'seed': None, 'randomness': 'none; all checks deterministic',
        'command': 'python3 -B experiments/20261210-toffoli-heatbath/check.py',
        'composition': 'rightmost first',
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }, checks=checks, verdict='all assertions passed')


if __name__ == '__main__':
    result = run()
    (HERE / 'results.json').write_text(json.dumps(result, indent=2) + '\n')
    print(result['verdict'])
    print('Exact checks:', ', '.join(result['checks']))
