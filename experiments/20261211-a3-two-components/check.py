#!/usr/bin/env python3
"""Exact finite audits of path rigidity and a full small pair component."""

from collections import Counter, deque
from hashlib import sha256
from itertools import combinations, permutations
from math import comb, lcm
from pathlib import Path
import json
import platform
import subprocess


def compose(p, q):
    return bytes(p[y] for y in q)


def swap_extremes(n, wires):
    mask = sum(1 << i for i in wires)
    return bytes(x ^ mask if x & mask in (0, mask) else x for x in range(1 << n))


def not_gate(n, wire):
    return bytes(x ^ (1 << wire) for x in range(1 << n))


def dependencies(p, n):
    return [
        [j for j in range(n) if any(((p[x] ^ p[x ^ (1 << j)]) >> i) & 1 for x in range(1 << n))]
        for i in range(n)
    ]


def support_at_most_three(p, n, changed_mask=None):
    if changed_mask is None:
        changed_mask = 0
        for x, y in enumerate(p):
            changed_mask |= x ^ y
    support = changed_mask
    if support.bit_count() > 3:
        return None
    delta = [x ^ y for x, y in enumerate(p)]
    for j in range(n):
        bit = 1 << j
        if not support & bit and any(delta[x] != delta[x ^ bit] for x in range(1 << n)):
            support |= bit
            if support.bit_count() > 3:
                return None
    return tuple(i for i in range(n) if support >> i & 1)


def pair_fiber(product, n, local_permutations):
    """Exhaust all <=3-wire first factors, deduplicate accepted global pairs.

    Enumerating all permutations on every triple includes smaller gates and
    redundant descriptions. We enumerate the inverse of the first factor,
    then solve for the second factor and check its actual minimal support.
    """
    dimension = 1 << n
    found = set()
    descriptions = 0
    for triple in combinations(range(n), 3):
        mask = sum(1 << j for j in triple)
        scatter = [sum((value >> k & 1) << j for k, j in enumerate(triple)) for value in range(8)]
        indices = [sum((x >> j & 1) << k for k, j in enumerate(triple)) for x in range(dimension)]
        bases = [x & ~mask for x in range(dimension)]
        product_bases = [bases[y] for y in product]
        product_indices = [indices[y] for y in product]
        for inverse_local in local_permutations:
            descriptions += 1
            second = []
            changed = 0
            for x in range(dimension):
                y = product_bases[x] | scatter[inverse_local[product_indices[x]]]
                second.append(y)
                changed |= x ^ y
                if changed.bit_count() > 3:
                    break
            else:
                second = bytes(second)
                if support_at_most_three(second, n, changed) is not None:
                    local = [0] * 8
                    for x, y in enumerate(inverse_local):
                        local[y] = x
                    first = bytes(bases[x] | scatter[local[indices[x]]] for x in range(dimension))
                    assert compose(first, second) == product
                    found.add((first, second))
    return sorted(found), descriptions


def cycle_data(length):
    n = 2 * length
    edges = [(i, length + i, (i + 1) % length) for i in range(length)]
    masks = [sum(1 << j for j in edge) for edge in reversed(edges)]
    perm = []
    for initial in range(1 << n):
        state = initial
        for mask in masks:
            if state & mask in (0, mask):
                state ^= mask
        perm.append(state)
    assert sorted(perm) == list(range(1 << n))
    seen = set()
    histogram = Counter()
    order = 1
    for initial in range(1 << n):
        if initial in seen:
            continue
        current, size = initial, 0
        while current not in seen:
            seen.add(current)
            current = perm[current]
            size += 1
        assert current == initial
        histogram[size] += 1
        order = lcm(order, size)
    assert all(order % size == 0 for size in histogram)
    return {'L': length, 'active_wires': n, 'permutation_degree': 1 << n,
            'order': order, 'positive_identity_length': 2 * length * order,
            'cycle_histogram': dict(sorted(histogram.items()))}


def main():
    script = Path(__file__).resolve()
    local_permutations = list(permutations(range(8)))
    gate = swap_extremes(3, (0, 1, 2))
    assert sorted(gate) == list(range(8))
    assert compose(gate, gate) == bytes(range(8))
    assert dependencies(gate, 3) == [[0, 1, 2]] * 3
    path_results = []
    for k in range(1, 6):
        n = 2 * k + 1
        # Lists rather than bytes permit truth-table sizes >256.
        perm = list(range(1 << n))
        for i in reversed(range(k)):
            mask = 7 << (2 * i)
            perm = [x ^ mask if x & mask in (0, mask) else x for x in perm]
        actual = dependencies(perm, n)
        expected = [list(range(n))] * 3
        for i in range(1, k):
            expected += [list(range(2 * i, n))] * 2
        assert actual == expected
        path_results.append({'k': k, 'n': n, 'dependency_sets': actual, 'all_expected_sets_match': True})

    # Complete fibers of every endpoint encountered in the alternating
    # five-wire gauge component: two orientations and four outer gauges.
    n = 5
    ident = bytes(range(1 << n))
    a = swap_extremes(n, (0, 1, 2))
    b = swap_extremes(n, (2, 3, 4))
    x = not_gate(n, 2)
    endpoints = set()
    for first, second in ((a, b), (b, a)):
        for left in (ident, x):
            for right in (ident, x):
                endpoints.add(compose(compose(left, compose(first, second)), right))
    cache = {}
    descriptions = 0
    for endpoint in sorted(endpoints):
        fiber, checked = pair_fiber(endpoint, n, local_permutations)
        descriptions += checked
        assert len(fiber) == 2
        cache[endpoint] = fiber

    # A sixth ambient wire tests first-factor proposals introducing a wire
    # absent from the endpoint. The theoretical proof covers arbitrary n.
    a6 = swap_extremes(6, (0, 1, 2))
    b6 = swap_extremes(6, (2, 3, 4))
    fiber6, descriptions6 = pair_fiber(compose(a6, b6), 6, local_permutations)
    assert len(fiber6) == 2
    assert all(support_at_most_three(first, 6) == (0, 1, 2) and
               support_at_most_three(second, 6) == (2, 3, 4) for first, second in fiber6)

    product = ident
    ab = compose(a, b)
    pair_order = 0
    while True:
        product = compose(product, ab)
        pair_order += 1
        if product == ident:
            break
        assert pair_order < 100
    assert pair_order == 6
    word = (a, b) * pair_order
    queue, seen = deque([word]), {word}
    while queue:
        state = queue.popleft()
        endpoint = ident
        for g in state:
            endpoint = compose(endpoint, g)
        assert endpoint == ident
        for i in range(len(state) - 1):
            pair_endpoint = compose(state[i], state[i + 1])
            assert pair_endpoint in cache
            for replacement in cache[pair_endpoint]:
                neighbor = state[:i] + replacement + state[i + 2:]
                if neighbor not in seen:
                    seen.add(neighbor)
                    queue.append(neighbor)
    assert len(seen) == 2 ** (len(word) - 1)
    assert (ident,) * len(word) not in seen
    assert all(all(support_at_most_three(g, 5) == ((0, 1, 2) if i % 2 == 0 else (2, 3, 4))
                   for i, g in enumerate(state)) for state in seen)

    output = {
        'metadata': {
            'commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
            'python': platform.python_version(), 'dependencies': 'standard library',
            'command': 'python3 -B experiments/20261211-a3-two-components/check.py',
            'seed': None, 'randomness': 'none; deterministic exhaustive checks',
            'composition': 'rightmost first',
            'script_sha256': sha256(script.read_bytes()).hexdigest(),
        },
        'local_gate': {'truth_table': list(gate), 'involution': True, 'every_output_depends_on_every_input': True},
        'path_checks': path_results,
        'complete_pair_fibers': {
            'five_wire_distinct_endpoints': len(endpoints),
            'five_wire_candidate_descriptions_including_duplicates': descriptions,
            'fiber_size_for_every_five_wire_endpoint': 2,
            'six_wire_candidate_descriptions_including_duplicates': descriptions6,
            'six_wire_fiber_size': len(fiber6),
            'six_wire_ordered_supports_preserved': True,
        },
        'complete_five_wire_pair_component': {
            'word': '(AB)^6', 'A_support': [0, 1, 2], 'B_support': [2, 3, 4],
            'order_AB': pair_order, 'length': len(word), 'states': len(seen),
            'predicted_states': 2 ** (len(word) - 1), 'all_states_compute_identity': True,
            'all_states_preserve_ordered_supports': True, 'contains_all_idle': False,
            'spin_scope': 'Canonical positive Spin follows on embedding into n>=6 because the word omits a wire; the finite five-wire computation itself does not assign canonical Spin.',
        },
        'cycle_templates': [cycle_data(length) for length in range(3, 8)],
        'example_n13_b2_m288': {'rigid_positive_components_at_least': comb(13, 6),
                                'including_idle_and_negative_components_at_least': comb(13, 6) + 2},
        'scope': 'Finite complete pair fibers and one complete component are checked; asymptotic component bounds rely on the separate path-rigidity proof.',
        'verdict': 'all exact assertions passed',
    }
    destination = script.with_name('results.json')
    destination.write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps({'verdict': output['verdict'], 'pair_component_states': len(seen), 'output': str(destination)}))


if __name__ == '__main__':
    main()
