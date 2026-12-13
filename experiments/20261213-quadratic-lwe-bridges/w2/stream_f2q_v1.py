"""Signed-rotation bridges, F2Q v1. Products act rightmost first.

Use sample(k, take, length=L) or omit length for n**2. The caller supplies
take(b) returning b fresh fair bits as an unsigned integer, with one-way
access only. Each yield is one complete append-only symbol. Only test
drivers may collect the output or retain the spent tape.
"""
from collections.abc import Callable, Iterator
from dataclasses import dataclass

Bits = Callable[[int], int]
Gate = tuple[int, int]


def act(gate: Gate, x: tuple[int, ...], q0: int, *, inverse=False) -> tuple[int, ...]:
    """Evaluate the gate or its inverse on a valid point, outside the sampler."""
    u, b = gate
    s = 1 - 2 * b
    if inverse:
        return tuple((s * t) % q0 for t in x[1:]) + ((s * (x[0] - u)) % q0,)
    return ((u + s * x[-1]) % q0,) + tuple((s * t) % q0 for t in x[:-1])


@dataclass(frozen=True)
class Parameters:
    k: int
    m: int
    w: int
    bin_width: int
    pairs: int
    cap: int
    turns: int

    @property
    def q0(self) -> int:
        return 1 << self.w

    @property
    def modulus(self) -> int:
        return self.bin_width << self.w

    @property
    def d(self) -> int:
        return self.m**2

    @property
    def n(self) -> int:
        return self.d * self.w

    @property
    def length(self) -> int:
        return self.d * self.turns


def parameters(k: int, length: int | None = None) -> Parameters:
    if type(k) is not int or k < 2:
        raise ValueError("use integer k >= 2")
    m, w = k**2, (4 * k - 1).bit_length()
    if length is None:
        length = (m * m * w)**2
    if type(length) is not int or length < 0 or length % (m * m):
        raise ValueError("length must be a nonnegative multiple of k**4")
    return Parameters(k, m, w, 1 << (5 * w), m, k, length // (m * m))


def _entry(row: list[int], col: list[int], modulus: int) -> int:
    z = 0
    for x, y in zip(row, col, strict=True):
        z = (z + x * y) % modulus
    return z


@dataclass
class _Boundary:
    rows: list[list[int]]
    cols: list[list[int]]
    changes: list[list[tuple[int, int]]]

    def at(self, p: Parameters, i: int, j: int) -> int:
        raw = _entry(self.rows[i], self.cols[j], p.modulus)
        base = raw // p.bin_width
        for row, diff in self.changes[j]:
            if row == i:
                return (base + diff) % p.q0
        return base


def _draw(p: Parameters, take: Bits) -> _Boundary:
    """Independent A rows, T columns, then row-major errors including overflow."""
    width = (p.modulus - 1).bit_length()
    rows = [[take(width) for _ in range(p.k)] for _ in range(p.m)]
    cols = [[take(width) for _ in range(p.k)] for _ in range(p.m)]
    changes: list[list[tuple[int, int]]] = [[] for _ in range(p.m)]
    for i in range(p.m):
        for j in range(p.m):
            raw = _entry(rows[i], cols[j], p.modulus)
            err = sum(take(1) - take(1) for _ in range(p.pairs))
            noisy = ((raw + err) % p.modulus) // p.bin_width
            diff = (noisy - raw // p.bin_width) % p.q0
            if diff and len(changes[j]) < p.cap:
                changes[j].append((i, diff))
    return _Boundary(rows, cols, changes)


def _compressed(p: Parameters, take: Bits) -> Iterator[Gate]:
    """Internal hook also used for explicitly parameterized tiny fixtures."""
    prev = None
    parity = 0
    for a in range(p.turns):
        final = a == p.turns - 1
        nxt = None if final else _draw(p, take)
        for i in range(p.m):
            for j in range(p.m):
                left = 0 if prev is None else prev.at(p, i, j)
                right = 0 if nxt is None else nxt.at(p, i, j)
                y = right - left
                u = (-y if parity else y) % p.q0
                b = parity if final and i == j == p.m - 1 else take(1)
                parity ^= b
                yield u, b
        prev = nxt


def _uniform(d: int, w: int, turns: int, take: Bits) -> Iterator[Gate]:
    """Exact ideal, including d=1 variants and zero turns."""
    q = 1 << w
    state = [0] * d
    parity = 0
    for a in range(turns):
        final = a == turns - 1
        for l in range(d):
            new = 0 if final else take(w)
            y = new - state[l]
            state[l] = new
            u = (-y if parity else y) % q
            b = parity if final and l == d - 1 else take(1)
            parity ^= b
            yield u, b


def sample(k: int, take: Bits, *, length: int | None = None,
           statistical: bool = False) -> Iterator[Gate]:
    """Use the F2Q law by default. statistical=True gives the exact ideal."""
    p = parameters(k, length)
    if statistical:
        return _uniform(p.d, p.w, p.turns, take)
    return _compressed(p, take)
