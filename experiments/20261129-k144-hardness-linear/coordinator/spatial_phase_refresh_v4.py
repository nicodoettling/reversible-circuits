"""Static final variant using genuine finite no-B frames as well as high frames."""
from math import comb, isqrt
from secrets import randbits

import spatial_color_refresh_v3 as high

nt = high.nt
am = high.am


def frame_budget(space):
    return 2 * max(map(len, space.reps)) + 5


def proposal(dec, bits):
    if bits(1):
        return ()
    h = bits(3)
    p = bits(dec.space.size.bit_length())
    if h >= 6 or p >= dec.space.size:
        return ()
    frame = dec.space.reps[p]
    b = am.lit.ID[h, 0, 1, "B"]
    i = am.lit.ID[h, 1, 2, "I"]
    d = am.lit.ID[h, 0, 2, "B"]
    word = frame + (b, i, b, i, d) + frame[::-1]
    return () if dec.marks.read(word) else word


def witness(dec, n, rows, y, bits):
    original = high.witness(dec, n, rows, y, bits)
    end = len(original)
    while end >= 2 and original[end-2:end] == (0, 0):
        end -= 2
    word = list(original[:end])
    for _ in range(dec.m // (16 * frame_budget(dec.space))):
        word.extend(proposal(dec, bits))
    if len(word) % 2:
        word.extend(am.owner.short_menu()[0])
    if len(word) > dec.m:
        raise ArithmeticError("finite-frame reserve exceeded")
    return tuple(word) + (0,) * (dec.m - len(word))


def sample(s, planted=True, bits=randbits):
    if s < 15:
        raise ValueError("s must be at least 15")
    geo = am.Geometry(s)
    dec = nt.NeutralTransport(nt.cyclic.whole.relative.Lift(geo, 36*s))
    limit = dec.m // (8 * 29700 * high.audit.MENU_MAX)
    n = min(dec.degree(), 1 << (limit.bit_length()-1)) if limit >= 2 else 0
    k = isqrt(2*n // 3)

    def source():
        rows = tuple(bits(2*k) for _ in range(k))
        if planted and k:
            t = 2*k // 16
            rank = am.lit.choice(comb(2*k,t),36*s+3,bits)
            y = nt.field.src.dsd.syndrome(rows, nt.field.src.dsd.weight_mask(2*k,t,rank))
        else:
            y = bits(k)
        return dec.send(geo.value(witness(dec,n,rows,y,bits))[0],bits)

    out = dec.decode(source,bits)
    return witness(dec,0,(),0,bits) if out == (0,)*dec.m else out
