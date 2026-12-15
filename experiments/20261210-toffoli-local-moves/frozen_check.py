"""Independent exact audit of frozen CNOT/Toffoli cycles; stdlib only."""
from collections import defaultdict
from itertools import combinations
from math import lcm
from pathlib import Path
import hashlib
import json
import platform
import subprocess
import time

HERE = Path(__file__).resolve().parent


def gate(x, target, controls):
    return x ^ (1 << target) if all((x >> c) & 1 for c in controls) else x


def word_value(x, word):
    for target, controls in reversed(word):
        x = gate(x, target, controls)
    return x


def cycle_word(d, controlled):
    return [((i+1) % d, (d, i) if controlled else (i,)) for i in range(d)]


def permutation_order(p):
    seen = set()
    order = 1
    cycles = []
    for start in range(len(p)):
        if start in seen:
            continue
        x, length = start, 0
        while x not in seen:
            seen.add(x)
            length += 1
            x = p[x]
        assert x == start
        cycles.append(length)
        order = lcm(order, length)
    return order, cycles


def order_checks():
    rows = []
    for d in range(2, 13):
        cnot = cycle_word(d, False)
        p = [word_value(x, cnot) for x in range(1 << d)]
        order, cycles = permutation_order(p)
        assert order < 2*d*(1 << d)
        # A second calculation composes the linear map on basis vectors.
        basis = [1 << i for i in range(d)]
        columns = basis[:]
        for r in range(1, order+1):
            columns = [word_value(x, cnot) for x in columns]
            assert (columns == basis) == (r == order)
        controlled = cycle_word(d, True)
        pt = [word_value(x, controlled) for x in range(1 << (d+1))]
        toffoli_order, _ = permutation_order(pt)
        assert toffoli_order == order
        # Direct word evaluation of the whole claimed identity in small cases.
        if d <= 7:
            for n, word in ((d, cnot), (d+1, controlled)):
                assert all(word_value(x, word*order) == x for x in range(1 << n))
        rows.append(dict(data_wires=d, cnot_wires=d, toffoli_wires=d+1,
                         cycle_order=order, identity_word_length=d*order,
                         frozen_max_window=d-1,
                         cycle_lengths=sorted(cycles)))
    return rows


def translation(p):
    return p + bytes(range(len(p), 256))


def inverse(p):
    result = bytearray(len(p))
    for x, y in enumerate(p):
        result[y] = x
    return bytes(result)


def full_alphabet(n):
    return [(t, c) for t in range(n) for k in range(min(2, n-1)+1)
            for c in combinations([i for i in range(n) if i != t], k)]


def full_fiber_checks(n, d, controlled, max_window):
    assert n <= 8
    specs = full_alphabet(n)
    degree = 1 << n
    gate_tables = [translation(bytes(gate(x, t, c) for x in range(degree)))
                   for t, c in specs]
    counts = [{bytes(range(degree)): 1}]
    for length in range(1, (max_window+1)//2+1):
        nxt = defaultdict(int)
        for p, count in counts[-1].items():
            for g in gate_tables:
                nxt[p.translate(g)] += count
        assert sum(nxt.values()) == len(specs)**length
        counts.append(dict(nxt))
    inverse_tables = {a: [(translation(inverse(p)), count)
                         for p, count in counts[a].items()]
                      for a in range(1, max_window//2+1)}
    cycle = cycle_word(d, controlled)
    rows = []
    for k in range(2, max_window+1):
        for start in range(d):
            word = [cycle[(start+j) % d] for j in range(k)]
            h = bytes(word_value(x, word) for x in range(degree))
            a = k//2
            # h = p o q iff q = p^{-1} o h. Count every literal NCT word.
            fiber_size = sum(count*counts[k-a].get(h.translate(inv), 0)
                             for inv, count in inverse_tables[a])
            assert fiber_size == 1, (n, d, controlled, k, start, fiber_size)
            rows.append(dict(window=k, cyclic_start=start, full_NCT_fiber_size=fiber_size))
    return dict(n=n, data_wires=d, controlled=controlled,
                replacement_alphabet_size=len(specs),
                layer_distinct_products=[len(c) for c in counts],
                checked_windows=rows)


def main():
    started = time.monotonic()
    results = dict(metadata=dict(
        commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
        python=platform.python_version(), dependencies='standard library', seed=None,
        randomness='none; deterministic exhaustive checks',
        command='python3 -B experiments/20261210-toffoli-local-moves/frozen_check.py',
        script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        composition='rightmost first'))
    results['order_checks'] = order_checks()
    print('Cycle orders and identity evaluations passed.', flush=True)
    results['full_fiber_checks'] = []
    for args in ((4, 4, False, 3), (5, 4, True, 3), (6, 6, False, 5), (7, 6, True, 3)):
        row = full_fiber_checks(*args)
        results['full_fiber_checks'].append(row)
        print(json.dumps({k: v for k, v in row.items() if k != 'checked_windows'}), flush=True)
    results['elapsed_seconds'] = time.monotonic()-started
    results['verdict'] = 'all exact assertions passed'
    (HERE/'frozen-results.json').write_text(json.dumps(results, indent=2)+'\n')


if __name__ == '__main__':
    main()
