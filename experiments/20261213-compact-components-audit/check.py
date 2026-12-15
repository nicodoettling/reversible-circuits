"""Deterministic small checks for the compact component-count audit."""
from collections import defaultdict, deque
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import permutations
from math import factorial, prod
from pathlib import Path
import json
import platform
import subprocess
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def load(name, relative):
    path = ROOT / relative
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module, path


def disjoint_path_check(frozen, n, paths):
    """Count the full NCT fiber, without imposing target or support restrictions."""
    word = tuple(g for path in paths for g in path)
    k = len(word)
    degree = 1 << n
    tables = [frozen.translation(bytes(frozen.gate(x, t, c) for x in range(degree)))
              for t, c in frozen.full_alphabet(n)]
    counts = [{bytes(range(degree)): 1}]
    for _ in range((k + 1) // 2):
        following = defaultdict(int)
        for p, count in counts[-1].items():
            for g in tables:
                following[p.translate(g)] += count
        counts.append(dict(following))
    endpoint = bytes(frozen.word_value(x, word) for x in range(degree))
    left = k // 2
    size = sum(count * counts[k - left].get(
        endpoint.translate(frozen.translation(frozen.inverse(p))), 0)
        for p, count in counts[left].items())
    expected = factorial(k) // prod(factorial(len(path)) for path in paths)
    assert size == expected
    return dict(n=n, k=k, paths=paths, full_NCT_fiber_size=size,
                predicted_interleavings=expected)


def main():
    started = time.monotonic()
    frozen, frozen_path = load(
        'frozen', 'experiments/20261210-toffoli-local-moves/frozen_check.py')
    local, local_path = load(
        'local', 'experiments/20261211-a3-two-components/check.py')
    orders = frozen.order_checks()
    # Exhaustive replacement fibers, allowing all ambient NCT gates.
    fibers = [frozen.full_fiber_checks(*args) for args in
              ((5, 4, True, 3), (6, 6, False, 5), (7, 6, True, 3))]
    print('NCT orders and complete short fibers passed.', flush=True)
    disjoint_paths = [
        disjoint_path_check(frozen, 6, [[(2, (0, 1))], [(5, (3, 4))]]),
        disjoint_path_check(frozen, 7, [[(2, (0, 1)), (3, (0, 2))],
                                       [(6, (4, 5))]]),
        disjoint_path_check(frozen, 8, [[(2, (0, 1)), (3, (0, 2))],
                                       [(6, (4, 5)), (7, (4, 6))]])]
    print('Complete disjoint-path NCT fibers passed.', flush=True)

    # Independent evaluation of all 6! relabelings of the seven-wire witness.
    words = set()
    for data in permutations(range(6)):
        word = tuple((data[(i + 1) % 6], (6, data[i])) for i in range(6))
        table = [frozen.word_value(x, word) for x in range(128)]
        order, _ = frozen.permutation_order(table)
        assert order == 21
        words.add(word * order)
    assert len(words) == factorial(6)
    assert {len(word) for word in words} == {126}
    compact = []
    by_d = {row['data_wires']: row['cycle_order'] for row in orders}
    for d in range(2, 13):
        n = 1 << d
        length = d * by_d[d]
        count = prod(range(n - d, n))
        assert length < 2 * n * d * d
        compact.append(dict(n=n, d=d, m=length, component_lower_bound=str(count),
                            frozen_windows_through=d - 1))

    # Complete A3 pair fibers and component for the five-wire (AB)^6 word.
    local_perms = list(permutations(range(8)))
    identity = bytes(range(32))
    a = local.swap_extremes(5, (0, 1, 2))
    b = local.swap_extremes(5, (2, 3, 4))
    x = local.not_gate(5, 2)
    endpoints = {local.compose(left, local.compose(local.compose(first, second), right))
                 for first, second in ((a, b), (b, a))
                 for left in (identity, x) for right in (identity, x)}
    cache = {}
    descriptions = 0
    for endpoint in sorted(endpoints):
        pair_fiber, checked = local.pair_fiber(endpoint, 5, local_perms)
        assert len(pair_fiber) == 2
        cache[endpoint] = pair_fiber
        descriptions += checked
    word = (a, b) * 6
    queue, seen = deque([word]), {word}
    while queue:
        state = queue.popleft()
        product = identity
        for gate in state:
            product = local.compose(product, gate)
        assert product == identity
        for i in range(len(state) - 1):
            for replacement in cache[local.compose(state[i], state[i + 1])]:
                neighbor = state[:i] + replacement + state[i + 2:]
                if neighbor not in seen:
                    seen.add(neighbor)
                    queue.append(neighbor)
    assert len(seen) == 2048
    assert (identity,) * 12 not in seen
    assert all(local.support_at_most_three(g, 5) ==
               ((0, 1, 2) if i % 2 == 0 else (2, 3, 4))
               for state in seen for i, g in enumerate(state))
    cycle_templates = [local.cycle_data(length) for length in (3, 6)]
    assert [row['order'] for row in cycle_templates] == [12, 60060]
    print('A3 complete pair component and cycle orders passed.', flush=True)

    # Fully dependent gates and path cones for the fixed-arity extension.
    arity_paths = []
    for arity in range(3, 7):
        for length in (1, 2):
            n = 1 + length * (arity - 1)
            supports = [tuple(range(i * (arity - 1), i * (arity - 1) + arity))
                        for i in range(length)]
            p = list(range(1 << n))
            for support in reversed(supports):
                mask = sum(1 << j for j in support)
                p = [x ^ mask if x & mask in (0, mask) else x for x in p]
            actual = local.dependencies(p, n)
            expected = [list(range(n))] * arity
            for i in range(1, length):
                expected += [list(range(i * (arity - 1), n))] * (arity - 1)
            assert actual == expected
            arity_paths.append(dict(arity=arity, length=length, n=n,
                                    dependency_sets=actual))

    # All endpoints of the full-group pair reduction, on S3 length four.
    group = list(permutations(range(3)))
    e = tuple(range(3))
    compose = lambda p, q: tuple(p[y] for y in q)
    checked_words = 0
    for a0 in group:
        for a1 in group:
            for a2 in group:
                prefix = compose(a0, compose(a1, a2))
                inverse = tuple(prefix.index(i) for i in range(3))
                state = [a0, a1, a2, inverse]
                for i in range(3):
                    state[i:i + 2] = [e, compose(state[i], state[i + 1])]
                assert state == [e] * 4
                checked_words += 1
    assert checked_words == 216

    output = dict(
        metadata=dict(commit=subprocess.check_output(
            ['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
            python=platform.python_version(), dependencies='standard library',
            command='python3 -B experiments/20261213-compact-components-audit/check.py',
            seed=None, randomness='none; deterministic exhaustive checks',
            composition='rightmost first',
            source_sha256={str(p.relative_to(ROOT)): sha256(p.read_bytes()).hexdigest()
                           for p in (Path(__file__), frozen_path, local_path)}),
        nct_orders=orders, complete_nct_fibers=fibers,
        complete_disjoint_path_fibers=disjoint_paths,
        seven_wire_witness=dict(length=126, distinct_frozen_words=len(words),
                               window_bound=5, order=21,
                               frozen_status='analytic path-rigidity proof; direct controlled fibers checked through three'),
        compact_length_examples=compact,
        a3_pair_component=dict(n=5, m=12, b=2, states=len(seen),
                               endpoint_fibers=len(cache),
                               candidate_descriptions=descriptions,
                               all_identity=True, supports_preserved=True,
                               contains_all_idle=False),
        a3_cycle_templates=cycle_templates,
        fixed_arity_dependency_checks=arity_paths,
        full_group_reduction=dict(group='S3', m=4, identity_words_checked=checked_words),
        elapsed_seconds=time.monotonic() - started,
        verdict='all assertions passed',
        scope='Exact finite facts check constructions; asymptotic bounds require the separate proofs.')
    (HERE / 'results.json').write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps({'verdict': output['verdict'], 'elapsed_seconds': output['elapsed_seconds']}))


if __name__ == '__main__':
    main()
