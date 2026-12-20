"""Finite rational checks of Q120 fitting, thresholding and row calibration."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt
import json


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def rounded(x, denom2):
    # Round x/sqrt(denom2) towards zero, without floating point.
    square = x*x*precision**2/denom2
    return F((1 if x >= 0 else -1)*isqrt(square.numerator//square.denominator),
             precision)


def fit(signs, weights, witness, rank, rows):
    size = len(signs)
    m = sum(weights)
    target = [x*y for x, y in zip(signs, weights, strict=True)]
    theta = dot(target, witness)/m
    if theta <= 0:
        return

    def norm(a):
        return sum(w*x*x for w, x in zip(weights, a, strict=True))

    def loss(a):
        return norm([s-x for s, x in zip(signs, a, strict=True)])

    x = [F(0)]*size
    steps = 0
    bound = theta**4*m**3/(16*rank*size**2)
    while norm(x) < theta**2*m/4:
        y = [w*(s-v) for s, v, w in zip(signs, x, weights, strict=True)]
        assert dot(y, witness) >= theta*m/2
        assert dot(y, y) <= m
        columns = [y[i:i+rows] for i in range(0, size, rows)]
        gain, chosen = max((sum(dot(z, v)**2 for z in columns)/dot(v, v), v)
                           for v in columns if any(v))
        assert gain >= bound
        length2 = dot(chosen, chosen)
        a = [rounded(v, length2) for v in chosen]
        b = [rounded(dot(col, chosen), length2) for col in columns]
        update = [i*j for j in b for i in a]
        new = [u+v for u, v in zip(x, update, strict=True)]
        assert loss(x) - loss(new) >= bound/2
        assert all(precision**2 % v.denominator == 0 for v in new)
        x = new
        steps += 1
        assert steps < 2*m/bound+1
    assert dot(target, x) >= norm(x)/2
    clipped = [max(-1, min(1, v)) for v in x]
    assert dot(target, clipped) >= norm(x)/4
    cuts = sorted({F(-1), F(1), *clipped})
    best = max(dot(target, [1 if 2*v > lo+hi else -1 for v in x])
               for lo, hi in zip(cuts, cuts[1:]))
    assert best >= dot(target, clipped) >= theta**2*m/16
    stats["fits"] += 1
    stats["steps"] += steps
    stats["multistep"] += int(steps > 1)
    stats["with_zero_weights"] += int(0 in weights)


precision = 1 << 60
stats = Counter()
for signs in product((-1, 1), repeat=6):
    for w in ([1, 0, 3, 0, 1, 2], [4, 1, 1, 3, 2, 4], [1]*6):
        weights = [F(v, 4) for v in w]
        fit(signs, weights, [1, -1]*3, 1, 2)
        fit(signs, weights, signs, 2, 2)

# A table pair with entirely cancelling uncalibrated mean.
for size in (2, 4, 8, 16):
    rows = [[(-1)**((u & z).bit_count()) for u in range(size)]
            for z in range(size)]
    preds = [[v*(-1)**u for u, v in enumerate(row)] for row in rows]
    scores = [F(dot(y, z), size) for y, z in zip(zip(*rows), zip(*preds), strict=True)]
    assert sum(scores) == 0 and min(map(abs, scores)) == 1
    for z, row in enumerate(rows):
        assert [x*y for x, y in zip(scores, preds[z], strict=True)] == row
        for other in range(size):
            assert [v*w for v, w in zip(row, rows[other], strict=True)] == [
                v*w for v, w in zip(preds[z], preds[other], strict=True)]
            stats["reference_products"] += 1
    stats["calibrated_rows"] += size
assert stats["multistep"] and stats["with_zero_weights"]
print(json.dumps(stats, indent=2, sort_keys=True))
