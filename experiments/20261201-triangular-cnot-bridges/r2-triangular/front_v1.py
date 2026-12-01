"""F1 strict triangular bridge sampler with disjoint consecutive pair windows.

Literal gate indices in this interface are zero-based, matching the common
decoder. An accuracy input p requests total variation at most 2**(-p).
"""
from pathlib import Path
from secrets import randbits as system_bits
import sys

# The experiment keeps a single copy of the literal pivot decoder.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "coordinator"))
from triangular_dense_v1 import Layout, binary_precision, ceil_log2, repair


def front_layout(n, precision):
    if n < 3 or precision < 1:
        raise ValueError("the front layout requires n >= 3 and positive precision")
    k = n - 1
    chunks = k + precision + 6
    singleton_size = k * chunks
    pair_windows = 20 * k * k * chunks
    return Layout((singleton_size,) * (k - 1),
                  ((pair_windows, 0),) * (k - 1))


def sample_front(n, length, precision, randbits=system_bits):
    if n < 1 or length < 0 or precision < 1:
        raise ValueError("expected n >= 1, nonnegative length and positive precision")
    if length == 0:
        return ()
    if n == 1 or length % 2:
        raise ValueError("no triangular identity word at this length")
    if n == 2:
        return (0,) * length
    k = n - 1
    width = ceil_log2(k) + ceil_log2(length) + precision + 2
    if length == 2:
        gate = (k * randbits(width)) >> width
        return (gate, gate)
    layout = front_layout(n, precision)
    if length < layout.length:
        raise ValueError("length below the F1 uniform-accuracy guarantee")
    word = [(k * randbits(width)) >> width for _ in range(length)]
    decoded = repair(n, word, layout)
    return (0,) * length if decoded is None else decoded


def sample_front_epsilon(n, length, binary_fraction_digits, randbits=system_bits):
    return sample_front(n, length, binary_precision(binary_fraction_digits), randbits)
