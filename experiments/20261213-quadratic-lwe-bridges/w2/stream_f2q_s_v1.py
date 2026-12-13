"""F2Q-S control using the C1R bit expansion on a retained seed."""
from pathlib import Path
import sys
from collections.abc import Iterator

from stream_f2q_v1 import Bits, Gate, Parameters, parameters

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "coordinator"))
from c1_replay_v1 import new_seed, bits


def _emit(p: Parameters, signs: Bits, behind: Bits, ahead: Bits) -> Iterator[Gate]:
    parity = 0
    for a in range(p.turns):
        for j in range(p.d):
            old = behind(p.w) if a > 0 else 0
            new = ahead(p.w) if a + 1 < p.turns else 0
            u = (old - new if parity else new - old) % p.q0
            b = parity if a + 1 == p.turns and j + 1 == p.d else signs(1)
            parity ^= b
            yield u, b


def sample(k: int, take: Bits, *, length: int | None = None) -> Iterator[Gate]:
    """Supply one forward take(width) source, yielding complete literal gates."""
    p = parameters(k, length)
    if p.turns < 2:
        # No internal vector for zero or one turn.
        return _emit(p, take, take, take)
    seed = new_seed(k, take)
    return _emit(p, take, bits(seed), bits(seed))
