"""Audit the random Hurwitz passes both as braids and as pair averaging."""
import itertools as it
import json
from pathlib import Path
import platform
import random

from check_supply import edges, conj, product


def pass_gates(x, r, mask):
    out = []
    for a, bit in zip(r, mask):
        if bit:
            out.append(a)
            x = conj(a, x)
        else:
            out.append(conj(x, a))
    return tuple(out), x


def reverse_gates(s, y, mask):
    r = []
    for b, bit in reversed(list(zip(s, mask))):
        if bit:
            r.append(b)
            y = conj(b, y)
        else:
            r.append(conj(y, b))
    return y, tuple(reversed(r))


def matrix(n, s):
    es = edges(n)
    idx = {a: i for i, a in enumerate(es)}
    mat = [[int(a == b) for b in es] for a in es]
    for e in s:
        mapping = [idx[conj(e, a)] for a in es]
        mat = [[v+row[j] for v, j in zip(row, mapping)] for row in mat]
    return mat


def fixed_outputs(n, k):
    es = edges(n)
    d = len(es)
    masks = list(it.product([0, 1], repeat=k))
    good = 0
    cases = 0
    for s in it.product(es, repeat=k):
        mat = matrix(n, s)
        if max(map(max, mat))*d <= 2*len(masks):
            good += 1
        for j, y in enumerate(es):
            counts = dict.fromkeys(es, 0)
            for mask in masks:
                x, r = reverse_gates(s, y, mask)
                assert pass_gates(x, r, mask) == (s, y)
                assert product(n, (x,)+r) == product(n, s+(y,))
                counts[x] += 1
                cases += 1
            assert [row[j] for row in mat] == list(counts.values())
    return dict(n=n, k=k, cases=cases, good_blocks=good, total_blocks=d**k)


def eigen(n):
    # Check the summed projection identity by integral quadratic forms.
    es = edges(n)
    d = len(es)
    def energy(f):
        assert sum(f) == 0
        row = [sum(x for x, e in zip(f, es) if i in e) for i in range(n)]
        s = sum(x*x for x in f)
        term = sum(x*x for x in row)
        assert term <= (n-2)*s
        assert sum((x-f[es.index(conj(a, e))])**2 for a in es for x, e in zip(f, es)) == 4*(n-1)*s-2*term
    # Basis and all pairwise sums determine a quadratic form.
    cases = 0
    for i, j in it.combinations_with_replacement(range(d-1), 2):
        f = [0]*d
        f[i] += 1
        f[j] += 1
        f[-1] -= 2
        energy(f)
        cases += 1
    return cases


def planted(seed, n):
    rng = random.Random(seed)
    es = edges(n)
    d = len(es)
    x = rng.choice(es)
    k = 20*n
    r = []
    bits = []
    for j in range(k):
        # Half uniform, half prescribed adversarial-looking gates.
        r.append(rng.choice(es) if rng.getrandbits(1) else x)
        bits.append(rng.getrandbits(1))
    s, y = pass_gates(x, r, bits)
    assert reverse_gates(s, y, bits) == (x, tuple(r))
    m = matrix(n, s)
    assert all(sum(row) == 2**k for row in m)
    assert all(sum(col) == 2**k for col in zip(*m))
    return dict(seed=seed, n=n, k=k, good=max(map(max, m))*d <= 2**(k+1),
                scaled_max_entry=max(map(max, m))*d/(2**k))


if __name__ == '__main__':
    data = dict(python=platform.python_version(),
                fixed=[fixed_outputs(3, 5), fixed_outputs(4, 4), fixed_outputs(5, 3)],
                forms={n: eigen(n) for n in range(3, 10)},
                passes=[planted(seed, n) for seed in (71, 991, 1543) for n in (4, 8, 12)])
    Path(__file__).with_name('carry.json').write_text(json.dumps(data, indent=2)+'\n')
    print(data)
