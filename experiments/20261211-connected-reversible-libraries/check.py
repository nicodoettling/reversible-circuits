"""Deterministic finite checks for compact-library candidate lemmas."""
from collections import Counter, deque
from itertools import combinations
from pathlib import Path
import hashlib
import json
import platform
import subprocess
import time

HERE = Path(__file__).resolve().parent


def compose(p, q):
    return bytes(p[x] for x in q)


def nct(n):
    out = []
    for t in range(n):
        others = [i for i in range(n) if i != t]
        for k in range(min(2, n-1)+1):
            for controls in combinations(others, k):
                mask = sum(1 << c for c in controls)
                p = bytes(x ^ (1 << t) if x & mask == mask else x
                          for x in range(1 << n))
                out.append((p, frozenset((t,)+controls), (t, controls)))
    return out


def eval_word(word, degree):
    p = bytes(range(degree))
    for g in reversed(word):
        p = compose(g, p)
    return p


def support(p, n):
    """Minimal support: changed outputs plus input dependencies of those outputs."""
    changed = {j for j in range(n) if any(((p[x]^x) >> j) & 1
                                        for x in range(1 << n))}
    needed = set(changed)
    for j in changed:
        for i in range(n):
            if any(((p[x]^p[x ^ (1 << i)]) >> j) & 1
                   for x in range(1 << n)):
                needed.add(i)
    return frozenset(needed)


def synthesis_three_bits():
    gates = [p for p, _, _ in nct(3)]
    identity = bytes(range(8))
    distances = {identity: 0}
    queue = deque([identity])
    while queue:
        p = queue.popleft()
        for g in gates:
            q = compose(g, p)
            if q not in distances:
                distances[q] = distances[p]+1
                queue.append(q)
    assert len(distances) == 40320
    histogram = dict(sorted(Counter(distances.values()).items()))
    return dict(n=3, NCT_generators=len(gates), generated_group_size=len(distances),
                shortest_length_histogram=histogram, max_NCT_gates=max(distances.values()))


def no_isolate_rule(n):
    identity = bytes(range(1 << n))
    alphabet = nct(n)+[(identity, frozenset(), 'I')]
    nots = {next(iter(s)): p for p, s, spec in alphabet if len(s) == 1}
    counts = Counter()
    for g, sg, _ in alphabet:
        for h, sh, _ in alphabet:
            common = sg & sh
            if common:
                k = nots[min(common)]
                u, v = compose(g, k), compose(k, h)
                counts['overlap_gauge'] += 1
            elif g == identity and h == identity:
                u = v = nots[0]
                counts['idle_pair'] += 1
            else:
                u, v = h, g
                counts['commutation'] += 1
            assert (u, v) != (g, h)
            assert compose(u, v) == compose(g, h)
            assert len(support(u, n)) <= 3
            assert len(support(v, n)) <= 3
    return dict(n=n, tested_pairs=len(alphabet)**2, cases=dict(counts))


def explicit_checks():
    n = 4
    lookup = {spec: p for p, _, spec in nct(n)}
    # z=0, path data a=1,b=2,c=3. Full truth tables on all sixteen inputs.
    g = lookup[(2, (0, 1))]
    h = lookup[(3, (0, 2))]
    k = lookup[(2, ())]
    u, v = compose(g, k), compose(k, h)
    assert compose(u, v) == compose(g, h)
    assert (u, v) != (g, h)
    assert support(u, n) <= {0, 1, 2}
    assert support(v, n) <= {0, 2, 3}
    # Fredkin with z=0, swap a=1,b=2; CNOT(a->b), T(z,b->a), CNOT(a->b).
    cn = lookup[(2, (1,))]
    tf = lookup[(1, (0, 2))]
    fredkin = bytes(x ^ ((1 << 1) | (1 << 2))
                    if (x & 1) and (((x >> 1) ^ (x >> 2)) & 1)
                    else x for x in range(16))
    assert eval_word([cn, tf, cn], 16) == fredkin
    return dict(old_frozen_pair=list(map(list, (g, h))),
                replacement_pair=list(map(list, (u, v))),
                replacement_supports=[sorted(support(p, n)) for p in (u, v)],
                fredkin_three_NCT_decomposition_verified=True)


def main():
    started = time.monotonic()
    result = dict(metadata=dict(
        commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
        python=platform.python_version(), dependencies='standard library', seed=None,
        randomness='none; deterministic exhaustive checks',
        command='python3 -B experiments/20261211-connected-reversible-libraries/check.py',
        script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        composition='rightmost first'))
    result['three_bit_synthesis'] = synthesis_three_bits()
    print(json.dumps(result['three_bit_synthesis']), flush=True)
    result['no_isolate_rule_checks'] = [no_isolate_rule(n) for n in (3, 4, 5)]
    result['explicit_checks'] = explicit_checks()
    result['elapsed_seconds'] = time.monotonic()-started
    result['verdict'] = 'all exact assertions passed; no global connectivity inferred'
    (HERE/'results.json').write_text(json.dumps(result, indent=2)+'\n')
    print('Pair moves and Fredkin decomposition passed.', flush=True)


if __name__ == '__main__':
    main()
