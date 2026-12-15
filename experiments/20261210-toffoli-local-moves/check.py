"""Exact local NCT identity-fiber and rewrite checks; rightmost-first."""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import platform
import subprocess
import time

HERE = Path(__file__).resolve().parent


def alphabet(n):
    out = []
    for t in range(n):
        others = [j for j in range(n) if j != t]
        for k in range(min(n-1, 2)+1):
            out.extend((t, c) for c in combinations(others, k))
    return out


def permutation(n, spec):
    t, controls = spec
    mask = sum(1 << c for c in controls)
    return bytes(x ^ (1 << t) if x & mask == mask else x for x in range(1 << n))


def table(p):
    return p + bytes(range(len(p), 256))


def inverse(p):
    ans = bytearray(len(p))
    for i, j in enumerate(p):
        ans[j] = i
    return bytes(ans)


def evaluate(word, gates, degree):
    p = bytes(range(degree))
    for g in reversed(word):
        p = p.translate(table(gates[g]))
    return p


def layers(gates, max_length):
    degree = len(gates[0])
    out = [{bytes(range(degree)): [()]}]
    for length in range(1, max_length+1):
        layer = defaultdict(list)
        for p, words in out[-1].items():
            for gi, g in enumerate(gates):
                gp = p.translate(table(g))
                layer[gp].extend((gi,)+w for w in words)
        out.append(dict(layer))
    return out


def identity_components(n, m):
    specs = alphabet(n)
    gates = [permutation(n, s) for s in specs]
    buckets = layers(gates, (m+1)//2)
    a = m//2
    words = [u+v for p, us in buckets[a].items()
             for u in us for v in buckets[m-a].get(inverse(p), ())]
    assert len(set(words)) == len(words)
    assert all(evaluate(w, gates, 1 << n) == bytes(range(1 << n)) for w in words)
    parent = list(range(len(words)))
    size = [1]*len(words)

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        a, b = find(a), find(b)
        if a != b:
            if size[a] < size[b]:
                a, b = b, a
            parent[b] = a
            size[a] += size[b]

    rows = []
    # In a fixed endpoint fiber, the outside gates uniquely determine the
    # window product. Thus grouping by identical outside context enumerates
    # exactly all legal heat-bath edges, without computing their weights.
    for r in range(2, min(m, 5)+1):
        for start in range(m-r+1):
            representatives = {}
            for j, w in enumerate(words):
                outside = w[:start]+w[start+r:]
                old = representatives.get(outside)
                if old is None:
                    representatives[outside] = j
                else:
                    union(old, j)
        roots = {find(j) for j in range(len(words))}
        row = dict(max_window=r, components=len(roots),
                   component_sizes=dict(sorted(Counter(size[j] for j in roots).items())))
        rows.append(row)
    return dict(n=n, m=m, alphabet_size=len(gates), identity_words=len(words), scans=rows)


def type_parity(word, specs):
    mask = 0
    for g in word:
        mask ^= 1 << len(specs[g][1])
    return mask


def short_type_invariants(n):
    specs = alphabet(n)
    gates = [permutation(n, s) for s in specs]
    rows = []
    for r in (2, 3):
        seen = {}
        bad = None
        for w in product(range(len(gates)), repeat=r):
            p = evaluate(w, gates, 1 << n)
            parity = type_parity(w, specs)
            if p in seen and seen[p][0] != parity:
                bad = dict(left=seen[p][1], right=w)
                break
            seen[p] = (parity, w)
        assert bad is None
        rows.append(dict(length=r, words=len(gates)**r, products=len(seen),
                         type_parity_constant_in_every_fiber=True))
    # A concrete four-gate replacement changes NOT/CNOT parity.
    lookup = {s: i for i, s in enumerate(specs)}
    N0, N1 = lookup[(0, ())], lookup[(1, ())]
    C10, C20, T120 = lookup[(0, (1,))], lookup[(0, (2,))], lookup[(0, (1, 2))]
    u = (N0, N1, C10, T120)
    v = (C10, C20, T120, N1)
    assert evaluate(u, gates, 1 << n) == evaluate(v, gates, 1 << n)
    relator = u+v[::-1]
    assert evaluate(relator, gates, 1 << n) == bytes(range(1 << n))
    square_word = (N0,)*8
    assert type_parity(relator, specs) != type_parity(square_word, specs)
    return dict(n=n, alphabet=specs, layers=rows,
                disconnected_identity_length8_witness=dict(
                    first=relator, second=square_word,
                    first_type_parity=type_parity(relator, specs),
                    second_type_parity=type_parity(square_word, specs)),
                four_gate_escape=dict(left=u, right=v))


def main():
    started = time.monotonic()
    result = dict(metadata=dict(
        commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
        python=platform.python_version(), dependencies='standard library',
        seed=None, randomness='none; deterministic exhaustive checks',
        command='python3 -B experiments/20261210-toffoli-local-moves/check.py',
        script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        composition='rightmost first'))
    result['type_invariants'] = [short_type_invariants(n) for n in (3, 4, 5)]
    print('Type invariant checks passed for n=3,4,5.', flush=True)
    result['identity_connectivity'] = []
    for n, m in ((3, 5), (3, 6), (4, 5), (4, 6)):
        row = identity_components(n, m)
        result['identity_connectivity'].append(row)
        print(json.dumps(row), flush=True)
    result['elapsed_seconds'] = time.monotonic()-started
    result['verdict'] = 'all exact assertions passed'
    (HERE/'results.json').write_text(json.dumps(result, indent=2)+'\n')


if __name__ == '__main__':
    main()
