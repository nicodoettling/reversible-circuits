"""C1R v1. One forward fair tape, irrevocable literal output.

The small retained seed is charged. No call to bits(seed) accesses the
external tape. The implementation uses bounded batches of A corrections.
Run the public entry point sample(k, take, length=L) as an iterator.
"""
from dataclasses import dataclass
from itertools import islice
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "w1"))
from c1_law_v1 import Model, tag


@dataclass(frozen=True)
class Seed:
    k: int
    matrix: tuple
    state: int


def widths(k):
    if type(k) is not int or k < 1:
        raise ValueError("use k >= 1")
    f = k.bit_length()
    w, h, m = 4*f, f*f, 4*k
    D = m*(2*h).bit_length() + k
    ell = k*w + D
    return w, h, m, D, ell


def new_seed(k, take):
    """Only these bits are consumed from the one-way fair input."""
    w, _, m, _, ell = widths(k)
    matrix = tuple(tuple(take(w) for _ in range(k)) for _ in range(m))
    return Seed(k, matrix, take(ell))


def ranked_error(m, h, z, D, counts):
    """Left-endpoint inverse CDF. counts[j] = binom(2h,j)."""
    rank = (z << (2*h*m)) >> D
    for remaining in reversed(range(m)):
        shift = 2*h*remaining
        for j, mass in enumerate(counts):
            size = mass << shift
            if rank < size:
                yield j-h
                rank //= mass
                break
            rank -= size
        else:
            raise AssertionError("rank outside full discrete mass")


def bits(seed):
    """Return a fresh forward cursor at the start of this expansion."""
    k = seed.k
    w, h, m, D, ell = widths(k)
    step = m*w - ell
    if step <= 0:
        raise ValueError("no stretch")
    mask = (1 << w)-1
    counts = tuple(comb(2*h, j) for j in range(2*h+1))
    state = seed.state
    buf = size = 0

    def take(width):
        nonlocal state, buf, size
        while size < width:
            s = tuple((state >> (ell-(j+1)*w)) & mask for j in range(k))
            e = ranked_error(m, h, state & ((1 << D)-1), D, counts)
            value = 0
            for row, error in zip(seed.matrix, e, strict=True):
                x = error
                for a, b in zip(row, s, strict=True):
                    x += a*b
                value = (value << w) | (x & mask)
            state = value >> step
            buf = (buf << step) | (value & ((1 << step)-1))
            size += step
        size -= width
        out = buf >> size
        buf &= (1 << size)-1
        return out
    return take


def _raw(m, r, cursor):
    """Yield the schedule and provisional coefficients, using a delayed copy."""
    p = m.p
    length = r*p
    b = (p-1).bit_length() + m.k + length.bit_length() + 8
    take, lag = cursor(), cursor()
    J = take(b) % p
    lag(b)
    for t in range(length):
        v, c = take(b) % p, take(m.w)
        if t >= length-p:
            v = J + r*(t % p)
        if t >= p:
            v -= lag(b) % p
            lag(m.w)
        yield v % p, c


def _adjustments(m, raw, selected):
    """Position -> raw coefficient increment, for selected A, B and X labels."""
    first, sums = {}, {}
    for t, (i, c) in enumerate(raw()):
        kind, j, sign = tag(m, i)
        key = (kind, j)
        if key in selected:
            first.setdefault(key, (t, sign))
            sums[key] = (sums.get(key, 0) + sign*c) % m.q
    return {t: (-sign*sums[key]) % m.q for key, (t, sign) in first.items()}


def _center(m, raw, delta):
    shear = [0]*m.a
    y = None
    residual = 0
    for t, (i, c) in enumerate(raw()):
        kind, j, sign = tag(m, i)
        c = (c + delta.get(t, 0)) % m.q
        if kind == "B":
            shear[j] = (shear[j] + sign*c) % m.q
        elif kind == "X":
            residual = (residual + shear[j]*sign*c) % m.q
        elif kind == "Y":
            if y is None:
                y = t
            residual = (residual-c) % m.q
    return y, residual


def _decode(m, r, cursor, batch=None):
    """cursor() starts a new copy of the same deterministic stream."""
    if r == 0:
        return
    if batch is None:
        batch = 8*m.a
    if batch < 1:
        raise ValueError("empty batch")

    def raw():
        return _raw(m, r, cursor)

    selected = {(kind, j) for kind in ("B", "X") for j in range(m.a)}
    small = m.a*m.k <= batch
    if small:
        selected.update(("A", j) for j in range(m.a*m.k))
    delta = _adjustments(m, raw, selected)
    pivot, residual = _center(m, raw, delta)
    if pivot is None:
        for i, _ in raw():
            yield i, 0
        return
    delta[pivot] = residual
    if small:
        for t, (i, c) in enumerate(raw()):
            yield i, (c + delta.get(t, 0)) % m.q
        return
    feed = enumerate(raw())
    while chunk := list(islice(feed, batch)):
        keys = {tag(m, i)[:2] for _, (i, _) in chunk if i < 2*m.a*m.k}
        local = _adjustments(m, raw, keys) if keys else {}
        for t, (i, c) in chunk:
            yield i, (c + local.get(t, 0) + delta.get(t, 0)) % m.q


def sample(k, take, *, length=None):
    """Default k-only length p² ceil(log2 p)². Pass public L for other bands."""
    m = Model.at(k)
    if length is None:
        length = (m.p * (m.p-1).bit_length())**2
    if type(length) is not int or length < 0 or length % m.p:
        raise ValueError("use a nonnegative multiple of p")
    seed = new_seed(k, take)
    return _decode(m, length//m.p, lambda: bits(seed))
