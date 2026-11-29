"""Pointwise genuine six-axis polygons with separated high polynomial degrees."""
from math import comb
from secrets import randbits

import multiscale_001 as prior
from relative_001 import Relative

old = prior.old


def witness(s, rows, y, bits=randbits):
    body = old.full.witness(s, rows, y, bits)
    scales = prior.shuffle(prior.schedule(s), s, bits)
    if not scales:
        return body
    pieces = [old.shield(body)]
    for scale in scales:
        axes = prior.shuffle(range(6), s, bits)
        exponents = prior.shuffle(range(6), s, bits)
        sides = []
        for h, exponent in zip(axes, exponents):
            upper = max(1, scale // (512**exponent))
            degree = upper - old.kernel.bounded(1 + upper//4, s, bits)
            blocks = prior.shuffle(range(3), s, bits)
            roots = zip(blocks, blocks[1:] + blocks[:1])
            side = sum((old.fast.fast_sweep(h, i, j, 1 << degree)
                        for i, j in roots), ())
            sides.append(side)
        internal = sides[1 + old.kernel.bounded(4, s, bits)]
        polygon = sides + [internal] + [w[::-1] for w in sides[::-1]] + [internal[::-1]]
        pieces.extend(old.weather(s, side, True, bits) for side in polygon)
    result = old.guarded(Relative(s), pieces)
    if len(result) % 2:
        raise AssertionError("six-axis polygon must have even native length")
    return result if len(result) <= 36*s else body


def sample(s, bits=randbits, planted=True):
    _, k = old.full.clock.active(s)
    rows = tuple(bits(2*k) for _ in range(k))
    if planted:
        weight = 2*k//16
        size = comb(2*k, weight)
        mask = old.dsd.weight_mask(2*k, weight, old.kernel.bounded(size, s, bits))
        y = old.dsd.syndrome(rows, mask)
    else:
        y = bits(k)
    w = witness(s, rows, y, bits)
    return w + (0,) * (36*s - len(w))
