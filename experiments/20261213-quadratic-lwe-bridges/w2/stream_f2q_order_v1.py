"""F2Q-O. Exact U by fixed column order with 2r saved sign bits.

Each yield is (zero-based position, (u,b)). Write it once without readback.
As elsewhere take(width) consumes width new fair bits and returns their value.
"""
from collections.abc import Iterator
from stream_f2q_v1 import Bits, Gate, parameters


def _columns(d: int, w: int, turns: int, take: Bits) -> Iterator[tuple[int, Gate]]:
    if turns == 0:
        return
    q = 1 << w
    # Prefix parity at the start of each row. Zero at both endpoints.
    starts = bytearray(turns+1)
    for a in range(1,turns):
        starts[a] = take(1)
    now = starts[:turns]
    for j in range(d):
        partial = 0
        for a in range(turns):
            following = starts[a+1] if j == d-1 else take(1)
            y = (-partial)%q if a == turns-1 else take(w)
            partial = (partial+y)%q
            gate = ((-y if now[a] else y)%q, now[a]^following)
            now[a] = following
            yield a*d+j, gate


def sample(k: int, take: Bits, *, length: int | None = None) -> Iterator[tuple[int, Gate]]:
    p = parameters(k,length)
    return _columns(p.d,p.w,p.turns,take)
