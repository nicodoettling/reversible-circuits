"""Independent finite transposition audit of public cyclic-fiber encoders."""
import itertools
import json
import platform
import random
import subprocess
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def run_case(N, m, seed):
    identity = tuple(range(N))
    gates = []
    for a, b in itertools.combinations(range(N), 2):
        g = list(identity)
        g[a], g[b] = g[b], g[a]
        gates.append(tuple(g))
    d = len(gates)

    def product(word):
        p = identity
        for g in reversed(word):
            p = tuple(gates[g][x] for x in p)
        return p

    lookup = {}
    checked_blocks = 0
    for r in range(2, min(m, 5) + 1):
        buckets = defaultdict(list)
        for w in itertools.product(range(d), repeat=r):
            buckets[product(w)].append(w)
        for fiber in buckets.values():
            for j, w in enumerate(fiber):
                lookup[w] = (fiber, j)
                checked_blocks += 1
            for shift in (0, 1, 7, 1009):
                images = [fiber[(j + shift) % len(fiber)] for j in range(len(fiber))]
                assert len(set(images)) == len(fiber)
                for j, image in enumerate(images):
                    assert lookup[image][0][(lookup[image][1] - shift) % len(fiber)] == fiber[j]
        # A uniformly random shift modulo M maps each rank to every rank once.
        for fiber in buckets.values():
            M = len(fiber)
            assert {j % M for j in range(M)} == set(range(M))

    rng = random.Random(seed)
    program = []
    for _ in range(12):
        if rng.randrange(2):
            r = rng.choice(list(range(2, min(5, m) + 1)))
            program.append((rng.randrange(m-r+1), r, rng.getrandbits(64)))

    def apply(w, inverse=False):
        w = list(w)
        for i, r, a in reversed(program) if inverse else program:
            fiber, rank = lookup[tuple(w[i:i+r])]
            w[i:i+r] = fiber[(rank + (-a if inverse else a)) % len(fiber)]
        return tuple(w)

    images, identities = set(), 0
    for w in itertools.product(range(d), repeat=m):
        image = apply(w)
        images.add(image)
        assert apply(image, inverse=True) == w
        assert product(image) == product(w)
        identities += product(w) == identity
    assert len(images) == d**m
    code = {apply(c + c[::-1]) for c in itertools.product(range(d), repeat=m//2)}
    assert len(code) == d**(m//2)
    assert all(product(w) == identity for w in code)
    return dict(N=N, m=m, seed=seed, checked_blocks=checked_blocks,
                words=d**m, identities=identities, codewords=len(code),
                public_nonhold_steps=len(program))


if __name__ == '__main__':
    rows = [run_case(N, m, 20261204 + 10*N + m)
            for N, m in ((3, 4), (4, 4), (4, 6))]
    assert [r['identities'] for r in rows] == [27, 120, 3936]
    result = dict(status='pass', python=platform.python_version(),
                  dependencies='standard library',
                  commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
                  command='python3 -B experiments/20261204-computational-local-mixing/audit.py',
                  scope='bijection, endpoint preservation, inverse, exact code size; not security',
                  records=rows)
    (HERE / 'audit-results.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result))
