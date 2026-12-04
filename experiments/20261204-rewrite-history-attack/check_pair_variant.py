"""Finite exhaustive check of pair-only trace-class routing with pair moves."""

from collections import deque
import json
from pathlib import Path
import time

from audit import alphabet, evaluate, check_path


def pair_route(n, initial):
    word = list(initial)
    path = []
    offset = 0
    while offset < len(word):
        candidate = None
        for i in range(offset, len(word)-1):
            a = word[i]
            for j in range(i+1, len(word)):
                if word[j] == a:
                    candidate = (i, j)
                    break
                if evaluate(n, (a, word[j])) != evaluate(n, (word[j], a)):
                    break
            if candidate:
                break
        assert candidate is not None
        i, j = candidate
        for p in range(j-1, i, -1):
            old = tuple(word[p:p+2])
            new = old[::-1]
            path.append((p, old, new))
            word[p:p+2] = new
        p = i
        while p > offset:
            b = word[p-1]
            old = tuple(word[p:p+2])
            assert old[0] == old[1]
            new = (b, b)
            if old != new:
                path.append((p, old, new))
                word[p:p+2] = new
            # The first two copies of b are now the extracted identity pair.
            p -= 1
        old = tuple(word[offset:offset+2])
        assert old[0] == old[1]
        if old != (0, 0):
            path.append((offset, old, (0, 0)))
            word[offset:offset+2] = (0, 0)
        offset += 2
    assert all(len(old) == 2 for _, old, _ in path)
    check_path(n, initial, path, word, (len(initial)//2)**2)
    return len(path)


def check(n, m):
    d = len(alphabet(n))
    buckets = {}
    for a in range(d):
        for b in range(d):
            buckets.setdefault(evaluate(n, (a, b)), []).append((a, b))
    # Independently check the claimed complete classification.
    for p, words in buckets.items():
        a, b = words[0]
        expected = [(i, i) for i in range(d)] if a == b else (
            [(a, b), (b, a)] if evaluate(n, (a, b)) == evaluate(n, (b, a)) else [(a, b)])
        assert set(words) == set(expected)
    start = (0,)*m
    seen = {start}
    queue = deque([start])
    max_steps = 0
    while queue:
        word = queue.popleft()
        max_steps = max(max_steps, pair_route(n, word))
        for i in range(m-1):
            for new in buckets[evaluate(n, word[i:i+2])]:
                neighbor = word[:i]+new+word[i+2:]
                if neighbor not in seen:
                    seen.add(neighbor)
                    queue.append(neighbor)
    return {'n': n, 'm': m, 'complete_reachable_component': len(seen),
            'pair_fibers': len(buckets), 'max_certificate_steps': max_steps,
            'claimed_bound': (m//2)**2, 'passed': True}


if __name__ == '__main__':
    started = time.perf_counter()
    records = [check(n, m) for n, m in [(1, 0), (1, 2), (2, 4), (2, 6), (3, 4), (4, 4)]]
    out = {'command': 'python3 -B experiments/20261204-rewrite-history-attack/check_pair_variant.py',
           'randomness': 'none; complete finite component enumeration',
           'results': records, 'seconds': time.perf_counter()-started}
    Path(__file__).with_name('pair-variant-results.json').write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps(out))
