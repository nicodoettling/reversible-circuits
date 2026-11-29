"""Mixed-header field section and strict cyclic-to-native compiler."""
from math import comb, isqrt
from secrets import randbits

import cyclic_field_v1 as base


def literal(s, space, pair):
    header = base.am.lit.batched(0, 0, 1)
    n = base.degree(s, space)
    word = header
    if n:
        state = space.value(header)
        if state[1] != 0:
            raise ArithmeticError("mixed true header has a nonneutral deletion")
        field = base.native_field.Field(n)
        previous = base.src.observable(space)(state)
        target = field.word_left(previous[::-1], base.native_field.companion(*pair))
        marks = field.navigate(target)
        word += tuple(a for h in marks for a in base.src.rel(h))
        if len(word) % 2:
            word += base.am.owner.short_menu()[0]
    remaining = 36*s - len(word)
    if remaining < 0 or remaining % 2:
        raise ArithmeticError("mixed field section exceeds its native budget")
    return word + (0,)*remaining


def challenge(s, space, lift, H, y, bits=randbits):
    n = base.degree(s, space)
    pair = base.encode(n, H, y, bits) if n else ()
    raw = literal(s, space, pair)
    return base.cyclic.pack(lift, space.value(raw)[0])


def sample(s, planted=True, bits=randbits):
    if s < 15:
        raise ValueError("s must be at least 15")
    space = base.am.Geometry(s)
    lift = base.rel.Lift(space, 36*s)
    n = base.degree(s, space)
    k = isqrt((2*n)//3)

    def source():
        H = tuple(bits(2*k) for _ in range(k))
        if planted and k:
            weight = (2*k)//16
            rank = base.src.kernel.bounded(comb(2*k, weight), s, bits)
            error = base.src.dsd.weight_mask(2*k, weight, rank)
            y = base.src.dsd.syndrome(H, error)
        else:
            y = bits(k)
        return challenge(s, space, lift, H, y, bits)

    return base.cyclic.compile_from_cyclic(lift, source, bits)
