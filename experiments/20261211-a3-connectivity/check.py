#!/usr/bin/env python3
"""Exact checks for the A3 Spin obstruction; no graph enumeration claimed."""

from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations
import json
from pathlib import Path
import platform
import subprocess


def controlled_not(controls: tuple[int, ...], target: int, spare: int):
    """Return a rightmost-first Toffoli word using an uninitialized spare."""
    assert len(set(controls + (target, spare))) == len(controls) + 2
    k = len(controls)
    assert k >= 2
    if k == 2:
        return [(controls[0], controls[1], target)]
    a = 1 + (k - 1) // 2
    left, right = controls[:a], controls[a:]
    word_a = controlled_not(left, spare, target)
    word_b = controlled_not((spare,) + right, target, left[0])
    return word_a + word_b + word_a + word_b


@lru_cache(None)
def length_f(q: int) -> int:
    if q == 1:
        return 1
    return 2 * length_f(q // 2) + 2 * length_f((q + 1) // 2)


def evaluate_word(word, n):
    masks = [(1 << a | 1 << b, 1 << t) for a, b, t in reversed(word)]
    result = []
    for initial in range(1 << n):
        state = initial
        for control_mask, target_mask in masks:
            if state & control_mask == control_mask:
                state ^= target_mask
        result.append(state)
    return result


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def transpositions(p):
    """Factor a permutation with rightmost-first composition."""
    seen = set()
    result = []
    for start in range(len(p)):
        if start in seen:
            continue
        cycle, x = [], start
        while x not in seen:
            seen.add(x)
            cycle.append(x)
            x = p[x]
        result.extend((start, y) for y in reversed(cycle[1:]))
    return result


def cmul(a, b):
    """Euclidean Clifford product, basis e_i^2=1; exact rationals."""
    result = {}
    for x, cx in a.items():
        for y, cy in b.items():
            # Move the second ordered blade into the first's sorted order.
            bits, swaps = x, 0
            while bits:
                low = bits & -bits
                swaps += (y & (low - 1)).bit_count()
                bits -= low
            key = x ^ y
            value = cx * cy * (-1 if swaps % 2 else 1)
            result[key] = result.get(key, 0) + value
    return {key: value for key, value in result.items() if value}


ONE = {0: Fraction(1)}


def reverse_clifford(a):
    return {
        mask: value * (-1 if mask.bit_count() * (mask.bit_count() - 1) // 2 % 2 else 1)
        for mask, value in a.items()
    }


def lift_even(p, basis=None):
    factors = transpositions(p)
    assert len(factors) % 2 == 0
    if basis is None:
        basis = list(range(len(p)))
    lift = ONE
    for a, b in factors:
        lift = cmul(lift, {1 << basis[a]: Fraction(1), 1 << basis[b]: Fraction(-1)})
    denominator = 2 ** (len(factors) // 2)
    return {key: value / denominator for key, value in lift.items()}


def repeated_perm(p, copies):
    d = len(p)
    return tuple(block * d + p[i] for block in range(copies) for i in range(d))


def repeated_section(p, copies):
    assert copies % 2 == 0
    d = len(p)
    result = ONE
    for block in range(copies):
        result = cmul(result, lift_even(p, list(range(block * d, (block + 1) * d))))
    return result


def clifford_checks():
    # All products in A4, repeated twice on eight orthogonal coordinates.
    group = [p for p in permutations(range(4)) if len(transpositions(p)) % 2 == 0]
    sections = {p: repeated_section(p, 2) for p in group}
    for p in group:
        section = sections[p]
        assert cmul(section, reverse_clifford(section)) == ONE
        diagonal = repeated_perm(p, 2)
        for i in range(8):
            image = cmul(cmul(section, {1 << i: Fraction(1)}), reverse_clifford(section))
            assert image == {1 << diagonal[i]: Fraction(1)}
        for q in group:
            assert cmul(section, sections[q]) == sections[compose(p, q)]
    # Nested even-copy splittings agree on A3 (three letters, not wires).
    three_cycles = [(0, 1, 2), (1, 2, 0), (2, 0, 1)]
    for p in three_cycles:
        assert repeated_section(p, 4) == repeated_section(repeated_perm(p, 2), 2)
    # A double transposition has square -1; four disjoint swaps have square +1.
    double = lift_even((1, 0, 3, 2))
    four = lift_even((1, 0, 3, 2, 5, 4, 7, 6))
    assert cmul(double, double) == {0: Fraction(-1)}
    assert cmul(four, four) == ONE
    return {
        'A4_two_copy_section_multiplications': len(group) ** 2,
        'A4_two_copy_projection_checks': 8 * len(group),
        'nested_section_checks': len(three_cycles),
        'double_transposition_lift_square': -1,
        'four_transposition_lift_square': 1,
    }


def toffoli_section(n, four_wires):
    """Lift T(0,1 -> 2) via one chosen four-wire alternating subgroup."""
    assert {0, 1, 2}.issubset(four_wires)
    chosen = tuple(sorted(four_wires))
    spectators = tuple(i for i in range(n) if i not in chosen)
    local = []
    for x in range(16):
        a, b, t = (chosen.index(i) for i in (0, 1, 2))
        local.append(x ^ (1 << t) if (x >> a & 1) and (x >> b & 1) else x)
    result = ONE
    for spectator_value in range(1 << len(spectators)):
        fixed = sum((spectator_value >> j & 1) << wire for j, wire in enumerate(spectators))
        basis = [fixed + sum((x >> j & 1) << wire for j, wire in enumerate(chosen)) for x in range(16)]
        result = cmul(result, lift_even(local, basis))
    return result


def main():
    rows = []
    for n in list(range(4, 14)) + [16]:
        controls, target, spare = tuple(range(n - 2)), n - 2, n - 1
        word = controlled_not(controls, target, spare)
        q = n - 3
        assert len(word) == length_f(q)
        s = q.bit_length() - 1
        assert len(word) == (1 << s) * (3 * q - (1 << (s + 1)))
        assert 8 * len(word) <= 9 * q * q
        actual = evaluate_word(word, n)
        mask = (1 << (n - 2)) - 1
        expected = [x ^ (1 << target) if x & mask == mask else x for x in range(1 << n)]
        assert actual == expected
        assert all(actual[actual[x]] == x for x in range(1 << n))
        swaps = [(x, y) for x, y in enumerate(actual) if x < y]
        assert len(swaps) == 2
        assert all(((actual[x] ^ x) & (1 << spare)) == 0 for x in range(1 << n))
        rows.append({
            'n': n, 'N': 1 << n, 'controls': n - 2,
            'U_length': len(word), 'negative_identity_length': 2 * len(word),
            'truth_table_inputs': 1 << n,
            'double_transposition': swaps,
            'all_inputs_correct': True, 'square_is_identity': True,
            'spare_restored': True, 'max_b_certified_by_support_bound': (n - 1) // 6,
        })
    # Check the formula over a larger integer range independently of circuits.
    for q in range(1, 10001):
        s = q.bit_length() - 1
        assert length_f(q) == (1 << s) * (3 * q - (1 << (s + 1)))
        assert 8 * length_f(q) <= 9 * q * q
    clifford = clifford_checks()
    choices = [(0, 1, 2, extra) for extra in (3, 4, 5)]
    lifts = [toffoli_section(6, choice) for choice in choices]
    assert all(lift == lifts[0] for lift in lifts)
    assert cmul(lifts[0], lifts[0]) == ONE
    clifford['n6_Toffoli_four_wire_choices_agree'] = len(choices)
    clifford['n6_Toffoli_lift_square'] = 1
    script = Path(__file__).resolve()
    output = {
        'metadata': {
            'commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
            'python': platform.python_version(), 'dependencies': 'standard library',
            'seed': None, 'randomness': 'none; exact deterministic checks',
            'command': 'python3 -B experiments/20261211-a3-connectivity/check.py',
            'composition': 'rightmost first',
            'script_sha256': sha256(script.read_bytes()).hexdigest(),
        },
        'circuit_checks': rows,
        'length_formula_checks': 10000,
        'clifford_checks': clifford,
        'scope': 'Finite checks support the separate algebraic proof; no full heat-bath graph or large-word Spin lift was enumerated.',
        'verdict': 'all exact assertions passed',
    }
    path = script.with_name('results.json')
    path.write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps({'verdict': output['verdict'], 'circuit_cases': len(rows), 'output': str(path)}))


if __name__ == '__main__':
    main()
