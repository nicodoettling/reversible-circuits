"""Expected-time exact C1 reference (E1). Fair bits required.

Separate from c1_law_v1.sample. Unbounded rejection on arbitrary tapes.
At r=0 and r=1, use the direct empty and one-turn laws.
"""

from math import comb

from c1_law_v1 import Model, classes, complete, endpoint, fill, tag


def uniform(stop, bits):
    if stop < 1:
        raise ValueError("empty choice")
    if stop == 1:
        return 0
    width = (stop - 1).bit_length()
    while True:
        value = bits(width)
        if value < stop:
            return value


def masks(m, r):
    """Integer masses indexed by number of excluded ordinary classes and Y bit."""
    if type(r) is not int or r < 1:
        raise ValueError("positive number of turns required")
    size = (r - 1)*m.p
    for u in range(m.M):
        for v in range(2):
            mass = comb(m.M - 1, u) * (m.q - 1)**(u + v) * (m.p - 2*u - v)**size
            yield u, v, mass


def subset(items, count, rank):
    """Unrank a subset in lexicographic order, selected branch first."""
    if not 0 <= rank < comb(len(items), count):
        raise ValueError("invalid subset rank")
    selected = set()
    for pos, item in enumerate(items):
        if not count:
            break
        size = comb(len(items) - pos - 1, count - 1)
        if rank < size:
            selected.add(item)
            count -= 1
        else:
            rank -= size
    return selected


def exclude(m, r, value):
    """One integer from [0,sum(masses)) gives a uniform within-class mask."""
    ordinary = sorted(classes(m, range(m.p - 1)))
    for u, v, mass in masks(m, r):
        if value < mass:
            result = subset(ordinary, u, value % comb(m.M - 1, u))
            if v:
                result.add(("Y", 0))
            return result
        value -= mass
    raise ValueError("invalid mask rank")


def trial(m, r, bits):
    """One complete trial. None means reject and discard the whole proposal."""
    norm = sum(weight for _, _, weight in masks(m, r))
    blocked = exclude(m, r, uniform(norm, bits))
    allowed = [i for i in range(m.p) if tag(m, i)[:2] not in blocked]
    free = tuple(allowed[uniform(len(allowed), bits)] for _ in range((r-1)*m.p))
    indices = complete(m, r, uniform(m.p, bits), free)
    present = classes(m, indices)
    delta = len(present) - len(classes(m, free))
    if delta and bits(m.w*delta):
        return None
    values = (bits(m.w) for _ in range(len(indices) - len(present)))
    word = fill(m, indices, values)
    if ("Y", 0) not in present and endpoint(m, word)[-1] != 0:
        return None
    return word


def exact_turns(m, r, bits):
    if type(r) is not int or r < 0:
        raise ValueError("nonnegative number of turns required")
    if r == 0:
        return ()
    if r == 1:
        indices = complete(m, r, uniform(m.p, bits), ())
        return fill(m, indices, (bits(m.w) for _ in range(m.p - m.M)))
    while True:
        result = trial(m, r, bits)
        if result is not None:
            return result


def exact(k, bits, L=None):
    m = Model.at(k)
    if L is None:
        L = m.L
    if type(L) is not int or L < 0 or L % m.p:
        raise ValueError("length must be a nonnegative multiple of p")
    return exact_turns(m, L//m.p, bits)
