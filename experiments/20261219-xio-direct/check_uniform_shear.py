"""Elementary identities for the Q184 specialization, unscaled finite sizes."""

import json
from collections import Counter
from itertools import product


def bases(n, vectors=(), span=frozenset({0})):
    if len(vectors) == n:
        yield vectors
    else:
        for x in range(1, 1 << n):
            if x not in span:
                yield from bases(n, vectors+(x,), span | {x ^ y for y in span})


def extensions():
    # Dimension four for the affine law alone, with one u and one j bit.
    # Check all four choices of (i,v) together by using vector counts.
    count = Counter()
    for a, b, c, _ in bases(4):
        for i, v in product(range(2), repeat=2):
            shift = i*b ^ v*c
            for offset in range(16):
                count[a, b, offset ^ shift, i, v] += 1
    assert len(count) == 15*14*16*4
    assert set(count.values()) == {(16-4)*(16-8)}
    return {"restrictions": len(count), "extensions_each": min(count.values())}


def dot(x, y):
    return (x & y).bit_count() & 1


def characters():
    vectors = combinations = 0
    for a in range(1, 9):
        for e in range(1 << a):
            total = sum(1-2*dot(b, e) for b in range(1, 1 << a))
            assert total == (1 << a)*(e == 0)-1
            vectors += 1
    for a in range(1, 5):
        for b in range(1, 1 << a):
            counts = Counter()
            for masks in product(range(8), repeat=a):
                combined = 0
                for j, mask in enumerate(masks):
                    if b >> j & 1:
                        combined ^= mask
                for row in range(8):
                    result = sum(dot(mask, row) << j for j, mask in enumerate(masks))
                    assert dot(combined, row) == dot(b, result)
                counts[combined] += 1
                combinations += 1
            assert len(counts) == 8 and set(counts.values()) == {8**(a-1)}
    return {"character_vectors": vectors, "mask_combinations": combinations}


def controlled():
    evaluations = 0
    for c in range(3, 8):
        for i in range(c):
            pairs = [(t, t ^ (1 << i)) for t in range(1 << c)
                     if not (t >> i & 1)]
            cycles = []
            for (p, q), (r, s) in zip(pairs[::2], pairs[1::2]):
                # Time order: (p,q,r) then (p,s,r) maps p<->q, r<->s.
                cycles.extend(((p, q, r), (p, s, r)))
            for enabled, t in product(range(2), range(1 << c)):
                value = t
                if enabled:
                    for triple in cycles:
                        if value in triple:
                            value = triple[(triple.index(value)+1) % 3]
                assert value == t ^ (enabled << i)
                evaluations += 1
    return evaluations


if __name__ == "__main__":
    print(json.dumps({"affine": extensions(), "parity": characters(),
                      "control_evaluations": controlled()}, indent=2, sort_keys=True))
