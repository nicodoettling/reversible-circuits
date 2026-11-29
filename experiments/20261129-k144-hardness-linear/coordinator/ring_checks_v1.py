"""Independent matrix / point comparisons for the linear ring sweep."""
from itertools import permutations
import json
from pathlib import Path
import platform
import random
import sys

import ring_sweep_v1 as impl

ROOT = Path(__file__).resolve().parents[3]
MODEL = ROOT / "research-campaigns/k144-hardness-linear-20261129/intake/positive/campaign/intake/previous/experiment/r1-model"
sys.path.insert(0, str(MODEL))
import k144_v1 as native


def ring_product(s, axis, word):
    # Left multiplying in reverse literal order accumulates the actual word.
    rows = [[int(i == j) for j in range(3)] for i in range(3)]
    mask = (1 << s) - 1
    for tag in reversed(word):
        h, i, j, coeff = native.SYMBOLS[tag]
        assert h == axis
        source = rows[j]
        if coeff == "B":
            source = [((p << 1) & mask) ^ (p >> (s-1)) for p in source]
        else:
            assert coeff == "I"
        rows[i] = [x ^ y for x, y in zip(rows[i], source)]
    return rows


def residue(s, poly):
    out, mask = 0, (1 << s) - 1
    while poly:
        out ^= poly & mask
        poly >>= s
    return out


def ring_grid():
    assert impl.SYMBOLS == native.SYMBOLS
    stats = []
    for s in (15,16,31):
        count = 0
        polys = set(range(1 << 9))
        for k in (s-1,s,s+1):
            polys.update((1 << k, (1 << k) | 1, (1 << (k+1))-1))
        for i,j in permutations(range(3), 2):
            axis = (i*3+j) % 6
            for f in sorted(polys):
                word = impl.sweep(axis,i,j,f)
                expected = [[int(u == v) for v in range(3)] for u in range(3)]
                expected[i][j] = residue(s,f)
                assert ring_product(s,axis,word) == expected
                assert len(word) % 2 == f % 2
                if f:
                    n = f.bit_length()-1
                    assert len(word) <= 10*n + 1
                    if f.bit_count() == 1:
                        assert len(word) == 8*n + (1 << n.bit_count())
                count += 1
        stats.append({"s":s,"comparisons":count,"unique_polynomials":len(polys)})
    return stats


def point_basis():
    s, axis, i, j = 15, 2, 1, 0
    fs = (1<<14, 1<<15, (1<<16)|5, (1<<15)|1)
    for f in fs:
        word = [native.SYMBOLS[a] for a in impl.sweep(axis,i,j,f)]
        for bit in range(3*s):
            x = [1]*6
            x[axis] = 1 << bit
            y = list(x)
            if bit//s == j:
                for exponent in range(f.bit_length()):
                    if (f >> exponent) & 1:
                        y[axis] ^= 1 << (i*s + ((bit%s)-exponent)%s)
            assert native.eval_word(s,word,tuple(x)) == tuple(y)
    return {"s":s,"entire_axis_basis":3*s,"polynomials":fs,"comparisons":len(fs)*3*s}


def draws():
    out = []
    for s in (15,16,31):
        seeds = (60211,90813,99038)
        inputs = [0,(1<<s)-1] + [random.Random(t).getrandbits(s) for t in seeds]
        for mask in inputs:
            word = impl.ring_identity(s, lambda _: mask)
            assert len(word) == 36*s
            assert ring_product(s,0,word) == [[1,0,0],[0,1,0],[0,0,1]]
        out.append({"s":s,"m":36*s,"seeds":seeds,"masks":inputs})
    return out


if __name__ == "__main__":
    print(json.dumps({"matrix_checks":ring_grid(),"faithful_basis":point_basis(),
                      "linear_outputs":draws(),"python":platform.python_version(),
                      "dependencies":"stdlib; inherited native M1 literal evaluator"},sort_keys=True,indent=2))
