"""Physical identity and prescribed formal deletion for every one-tag J phase."""
from pathlib import Path
import sys

import currents_v1 as literal

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "coordinator"))
from ring_sweep_v1 import sweep


def generator_section(s, a):
    if s < 15 or not 0 <= a < len(literal.SYMBOLS):
        raise ValueError("expected a native tag and s at least 15")
    h, i, j, coefficient = literal.SYMBOLS[a]
    if coefficient == "B":
        raise ValueError("the requested phase must belong to the no-B generating list")
    if coefficient == "I":
        equivalent = sweep(h, i, j, 1 << s)
    else:
        k = 3 - i - j
        identity_shear = sweep(h, i, k, 1 << s)
        source_shear = (literal.ID[h, k, j, coefficient],)
        equivalent = literal.comm(identity_shear, source_shear)
    word = (a,) + equivalent
    if len(word) % 2:
        x, y, z = (literal.ID[0, i0, j0, "I"] for i0, j0 in ((0, 1), (1, 2), (0, 2)))
        word += (x, y, x, y, z)
    if len(word) > 20*s + 8:
        raise ArithmeticError("generator section exceeded the stated length bound")
    return word


def mixed_row(s, a):
    word = literal.batched(0, 0, 1) + generator_section(s, a)
    remaining = 36*s - len(word)
    if remaining < 0 or remaining % 2:
        raise ArithmeticError("invalid native frame length")
    return word + (0,)*remaining
