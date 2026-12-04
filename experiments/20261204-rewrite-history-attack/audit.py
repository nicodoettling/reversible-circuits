"""Independent scalar checks of exact fibers and returned route certificates.

Does not import the attack functions. Complete truth tables are finite-case
diagnostics, not polynomial-wire algorithms. No random hidden history is used
to decide whether an attack certificate is accepted.
"""

from collections import Counter
from functools import lru_cache
import importlib.util
import itertools
import json
from pathlib import Path
import platform
import time

HERE = Path(__file__).resolve().parent


def alphabet(n):
    return [(target, controls) for target in range(n)
            for k in range(min(2, n-1)+1)
            for controls in itertools.combinations([j for j in range(n) if j != target], k)]


@lru_cache(maxsize=16384)
def evaluate(n, word):
    gates = alphabet(n)
    out = []
    for x in range(1 << n):
        value = x
        for gi in reversed(word):
            target, controls = gates[gi]
            if all((value >> c) & 1 for c in controls):
                value ^= 1 << target
        out.append(value)
    return tuple(out)


def check_path(n, start, path, finish, budget, require_palindrome=True):
    assert len(path) <= budget
    word = list(start)
    d = len(alphabet(n))
    assert all(type(g) is int and 0 <= g < d for g in word)
    assert len(start) == len(finish) and len(start) % 2 == 0
    for i, old, new in path:
        old, new = tuple(old), tuple(new)
        assert len(old) in (2, 3, 4, 5) and len(old) == len(new)
        assert 0 <= i <= len(word)-len(old)
        assert tuple(word[i:i+len(old)]) == old
        assert all(type(g) is int and 0 <= g < d for g in new)
        assert evaluate(n, old) == evaluate(n, new)
        word[i:i+len(old)] = new
    assert tuple(word) == tuple(finish)
    if require_palindrome:
        assert tuple(finish) == tuple(reversed(finish))
    return len(path)


def exact_fibers():
    spec = importlib.util.spec_from_file_location('checked_core', HERE/'roles/routing/core.py')
    core = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(core)
    records = []
    for n, r in [(2, 2), (2, 3), (2, 4), (2, 5), (3, 4), (3, 5)]:
        c = core.Core(n)
        assert c.alphabet == alphabet(n)
        counts = Counter()
        representatives = {}
        for word in itertools.product(range(c.d), repeat=r):
            p = evaluate(n, word)
            counts[p] += 1
            representatives.setdefault(p, word)
        # All endpoint counts on small n2; deterministic spread at n3.
        endpoints = sorted(counts)
        selected = endpoints if n == 2 else endpoints[::max(1, len(endpoints)//127)]
        for p in selected:
            options, size = c.fiber_options(representatives[p])
            assert size == counts[p]
            assert sum(weight for _, _, weight in options) == size
            for left, right, weight in options:
                assert weight == len(left)*len(right)
                assert evaluate(n, left[0]+right[0]) == p
        records.append(dict(n=n, r=r, enumerated_words=c.d**r,
                            endpoint_count=len(endpoints), checked_fibers=len(selected), passed=True))
    return records


def certificates():
    records = []
    for file in sorted(list((HERE/'roles/routing').glob('*.jsonl')) + list(HERE.glob('root-n*.jsonl'))):
        for line in file.read_text().splitlines():
            row = json.loads(line)
            if 'attack_certificate' not in row:
                continue
            record = {'file': str(file.relative_to(HERE)), 'n': row['n'],
                      'seed': row['seed'], 'success': row['success']}
            if row['success']:
                steps = check_path(row['n'], row['word'], row['attack_certificate'],
                                   row['recovered_palindrome'], row['T'])
                assert steps == row['path_length']
                record['verified_steps'] = steps
            if file.parent == HERE:
                assert tuple(row['true_seed']) == tuple(reversed(row['true_seed']))
                record['verified_source_steps'] = check_path(
                    row['n'], row['true_seed'], row['true_history'], row['word'],
                    row['T'], require_palindrome=False)
            records.append(record)
    for file in sorted((HERE/'roles/noise').glob('combined_n*.jsonl')):
        n = int(file.name.split('_')[1][1:].split('.')[0])
        cohort = '_heldout' if '_heldout' in file.name else ''
        observations = {row['seed']: row for row in
                        map(json.loads, (file.parent/f'results_n{n}{cohort}.jsonl').read_text().splitlines())}
        for line in file.read_text().splitlines():
            row = json.loads(line)
            record = {'file': str(file.relative_to(HERE)), 'n': row['n'],
                      'seed': row['seed'], 'success': row['success']}
            assert bool(row['certificates']) == row['success']
            for cert in row['certificates']:
                observed = observations[row['seed']]['observed']
                assert len(cert['word']) == len(observed)
                assert sum(a != b for a, b in zip(cert['word'], observed)) <= row['t']
                steps = check_path(row['n'], cert['word'], cert['path'], cert['palindrome'], row['T'])
                assert steps == cert['path_length']
                record['verified_steps'] = steps
            records.append(record)
    return records


def main():
    start = time.perf_counter()
    out = {'python': platform.python_version(),
           'command': 'python3 -B experiments/20261204-rewrite-history-attack/audit.py',
           'dependencies': 'Python standard library only',
           'exact_fibers': exact_fibers(), 'certificates': certificates()}
    out['seconds'] = time.perf_counter()-start
    out['passed'] = True
    (HERE/'audit-results.json').write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps({k: v for k, v in out.items() if k != 'certificates'}))
    print(json.dumps({'certificate_rows': len(out['certificates']),
                      'verified_successes': sum(r['success'] for r in out['certificates'])}))


if __name__ == '__main__':
    main()
