"""Unreviewed native source with random high-frame menus after an all-copy path."""
from math import comb, isqrt
from secrets import randbits

import spatial_color_test_v1 as audit

spatial = audit.spatial
nt = spatial.nt
am = spatial.am


def refresh(primary, bits):
    # Every specified framed generator can occur with probability at least 2^-52.
    if bits(1):
        return ()
    h = bits(3)
    if h >= 6:
        return ()
    group = tuple(audit.orbit.high_words())
    idx = tuple(bits(8) for _ in range(6))
    if any(i >= len(group) for i in idx):
        return ()
    words = audit.orbit.high_words()
    frame = tuple(am.lit.ID[v, i, j, "I"]
                  for v, ix in enumerate(idx) for i, j in words[group[ix]])
    b = am.lit.ID[h, 0, 1, "B"]
    i = am.lit.ID[h, 1, 2, "I"]
    d = am.lit.ID[h, 0, 2, "B"]
    word = frame + (b, i, b, i, d) + frame[::-1]
    return () if primary.read(word) else word


def witness(dec, n, rows, syndrome, bits=randbits):
    m = dec.m
    baseline = spatial.witness(dec, 0, (), 0, bits)
    end = len(baseline)
    while end >= 2 and baseline[end-2:end] == (0, 0):
        end -= 2
    word = list(baseline[:end])
    for _ in range(m // (16 * audit.MENU_MAX)):
        word.extend(refresh(dec.marks, bits))
    if n:
        field = nt.field.native_field.Field(n)
        pair = nt.field.encode(n, rows, syndrome, bits)
        correction = field.word_left(dec.marks.read(word)[::-1],
                                     nt.field.native_field.companion(*pair))
        for h in field.navigate(correction):
            word.extend(dec.marks.menu(h))
    if len(word) % 2:
        word.extend(am.owner.short_menu()[0])
    if len(word) > m:
        raise ArithmeticError("native word exceeds the reserved budget")
    return tuple(word) + (0,) * (m - len(word))


def sample(s, planted=True, bits=randbits):
    if s < 15:
        raise ValueError("s must be at least 15")
    geo = am.Geometry(s)
    dec = nt.NeutralTransport(nt.cyclic.whole.relative.Lift(geo, 36 * s))
    limit = dec.m // (8 * 29700 * audit.MENU_MAX)
    n = min(dec.degree(), 1 << (limit.bit_length()-1)) if limit >= 2 else 0
    k = isqrt(2*n // 3)

    def source():
        rows = tuple(bits(2*k) for _ in range(k))
        if planted and k:
            t = 2*k // 16
            rank = am.lit.choice(comb(2*k, t), 36*s+3, bits)
            mask = nt.field.src.dsd.weight_mask(2*k, t, rank)
            y = nt.field.src.dsd.syndrome(rows, mask)
        else:
            y = bits(k)
        raw = witness(dec, n, rows, y, bits)
        return dec.send(geo.value(raw)[0], bits)

    out = dec.decode(source, bits)
    return witness(dec, 0, (), 0, bits) if out == (0,) * dec.m else out
