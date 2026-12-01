"""Counting-uniform literal identity bridges in the proved regimes.

triangular(n, length, epsilon="0.001") requests TV <= 1/8 with a worst-case
polynomial bit/time bound. Omit epsilon to request the exact expected-time
sampler. star(d, length, epsilon=...) uses the same accuracy convention.
Both use zero-based literal labels and accept an optional fair-bit source.
"""
from pathlib import Path
from secrets import randbits as system_bits
import sys

ROOT = Path(__file__).resolve().parent
for directory in ("coordinator", "r1-star", "r2-triangular"):
    sys.path.insert(0, str(ROOT / directory))

from accuracy_independent_v1 import _sample_layout
from front_v1 import front_layout, sample_front
from sparse_v2 import sparse_sample
from star_v2 import StarBridge
from triangular_dense_v1 import binary_precision, ceil_log2, certified_layout, sample_dense
from triangular_exact_v1 import exact_trial, uniform_below


class OutsideProvedRegime(ValueError):
    """The length is feasible, but outside this API's polynomial guarantees."""


def _precision(epsilon):
    if epsilon is None:
        return None
    digits = iter(epsilon)
    if next(digits, None) != "0" or next(digits, None) != ".":
        raise ValueError("use a positive binary fraction in the form 0.digits")
    return binary_precision(digits)


def _small_layout(n, p):
    original = certified_layout(n, p)
    front = front_layout(n, p)
    return min((original, front), key=lambda layout: layout.length)


def triangular(n, length, *, epsilon=None, randbits=system_bits):
    """Sample a literal bridge, or report infeasibility or an uncovered length.

    On valid inputs epsilon is None or a promised valid positive binary
    fraction below one (canonical terminating expansion for dyadic rationals).
    On strict calls only the digits through the first 1 need to be read.
    An integer g in the result means I+E[g,g+1] in zero-based wire indices.
    """
    if type(n) is not int or type(length) is not int or n < 1 or length < 0:
        raise ValueError("require integer n >= 1 and nonnegative integer length")
    precision = _precision(epsilon)
    if length == 0:
        return ()
    if n == 1 or length % 2:
        raise ValueError("no triangular identity word at that length")
    if n == 2:
        return (0,) * length
    if length == 2 or 16 * length <= n - 1:
        return sparse_sample(n, length, precision=precision, draw_bits=randbits)

    dimension = n * (n - 1) // 2
    unit_layout = _small_layout(n, 1)
    if precision is None:
        depth = ceil_log2(length)
        first = _small_layout(n, (dimension + 1) * depth)
        if length < first.length + unit_layout.length:
            raise OutsideProvedRegime("feasible length outside the exact polynomial regimes")
        while True:
            proposal = [uniform_below(n - 1, randbits) for _ in range(length)]
            result = exact_trial(n, proposal, first, randbits)
            if result is not None:
                return result

    original = certified_layout(n, precision)
    front = front_layout(n, precision)
    if original.length <= front.length and original.length <= length:
        return sample_dense(n, length, precision, randbits)
    if front.length <= length:
        return sample_front(n, length, precision, randbits)
    if (dimension - 1) * unit_layout.length <= length:
        return _sample_layout(n, length, precision, unit_layout, randbits)
    raise OutsideProvedRegime("feasible length outside the strict polynomial regimes")


def star(d, length, *, epsilon=None, randbits=system_bits):
    """Return labels 0..d-1 for X, then d..2d-1 for Y, in literal order."""
    precision = _precision(epsilon)
    return StarBridge(d, length).sample(precision=precision, draw_bits=randbits)
