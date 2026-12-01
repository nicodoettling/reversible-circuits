"""Sample equal-weight, fixed-length bridges of adjacent upper CNOTs.

Mathematical labels 1..n-1 are stored as Python integers 0..n-2.
Use sample_dense(n, length, precision, randbits) for TV <= 2**-precision.
The caller can inject independent uniform fair-bit blocks. The default uses
secrets.randbits. Inputs outside the certified dense range are reported.
"""
from dataclasses import dataclass
from secrets import randbits as system_bits


def ceil_log2(value):
    return (value - 1).bit_length()


def binary_precision(digits):
    """Digit position of first 1 after the binary point on a valid input."""
    for position, digit in enumerate(digits, 1):
        if digit == "1":
            return position
        if digit != "0":
            raise ValueError("expected binary digits after the point")
    raise ValueError("accuracy must be positive")


@dataclass(frozen=True)
class Layout:
    singles: tuple       # number of literal positions per singleton interval
    windows: tuple       # sequence of (number of marked-pair trials, gap length)

    @property
    def length(self):
        return sum(self.singles) + sum(m * (2 + gap) for m, gap in self.windows)


def certified_layout(n, precision):
    if n < 3 or precision < 1:
        raise ValueError("layout requires n >= 3 and precision >= 1")
    k = n - 1
    dimension = n * k // 2
    h = dimension + n + ceil_log2(2 * n) + precision + 4
    m = 2 * k * k * h
    windows = []
    for i in range(k - 1):
        free = n - i - 3
        if free == 0:
            gap = 0
        elif free == 1:
            gap = k
        else:
            gap = 8 * free * k * n * n * (free + 2)
        windows.append((m, gap))
    return Layout((m,) * (k - 1), tuple(windows))


def identity(n):
    return tuple(1 << i for i in range(n))


def endpoint(n, word):
    rows = list(identity(n))
    for gate in reversed(word):
        rows[gate] ^= rows[gate + 1]
    return tuple(rows)


def first_diagonal(rows):
    return sum(((row >> (i + 1)) & 1) << i for i, row in enumerate(rows[:-1]))


def _reduce(v, combination, basis):
    """Eliminate known leading entries while tracking chosen input columns."""
    while v:
        lead = v.bit_length() - 1
        if lead not in basis:
            break
        column, coefficients = basis[lead]
        v ^= column
        combination ^= coefficients
    return v, combination


def repair(n, original, layout, target=None):
    """Return a uniformly decoded word on a good iid skeleton, or None.

    At fixed good skeleton, the pushforward of independent fair hidden bits
    is uniform on the literal target fiber. A target is a unitriangular
    matrix represented by its row masks. Layout may be reduced for testing.
    """
    if n < 3:
        raise ValueError("repair requires n >= 3")
    k = n - 1
    if len(layout.singles) != k - 1 or len(layout.windows) != k - 1:
        raise ValueError("one singleton and one pair interval required per row")
    if any(size < 0 for size in layout.singles) or any(
        m < 0 or gap < 0 for m, gap in layout.windows
    ):
        raise ValueError("negative interval size")
    word = list(original)
    if len(word) < layout.length or any(g < 0 or g >= k for g in word):
        raise ValueError("invalid input word or layout")
    target = identity(n) if target is None else tuple(target)
    if len(target) != n or any(
        row < 0 or row >= 1 << n or row % (2 << i) != 1 << i
        for i, row in enumerate(target)
    ):
        raise ValueError("target must be upper unitriangular")
    target_parity = first_diagonal(target)
    if (target_parity.bit_count() - len(word)) % 2:
        raise ValueError("target parity does not match length")

    parity = 0
    for gate in word:
        parity ^= 1 << gate
    start = 0
    for j, size in enumerate(layout.singles):
        pivot = next((p for p in range(start, start + size)
                      if word[p] == j or word[p] == k - 1), None)
        if pivot is None:
            return None
        if ((parity ^ target_parity) >> j) & 1:
            word[pivot] = k - 1 if word[pivot] == j else j
            parity ^= (1 << j) | (1 << (k - 1))
        start += size

    intervals = []
    for m, gap in layout.windows:
        intervals.append((start, m, gap + 2))
        start += m * (gap + 2)

    for i in reversed(range(k - 1)):
        start, trials, width = intervals[i]
        q = i + 2
        second_positions = {
            p + 1 for p in range(start, start + trials * width, width)
            if (word[p], word[p + 1]) in ((i, i + 1), (i + 1, i))
        }
        basis = {}
        pivots = []
        rows = list(identity(n))
        for pos in reversed(range(len(word))):
            if pos in second_positions and len(pivots) < n - q:
                direction = rows[q] >> q
                reduced, coefficients = _reduce(direction, 1 << len(pivots), basis)
                if reduced:
                    basis[reduced.bit_length() - 1] = (reduced, coefficients)
                    pivots.append(pos)
            gate = word[pos]
            rows[gate] ^= rows[gate + 1]
        if len(pivots) != n - q:
            return None
        residual, flips = _reduce((rows[i] ^ target[i]) >> q, 0, basis)
        if residual:
            raise AssertionError("full-rank system failed to span its target")
        for bit, pos in enumerate(pivots):
            if flips & (1 << bit):
                word[pos - 1], word[pos] = word[pos], word[pos - 1]
    return tuple(word)


def sample_dense(n, length, precision, randbits=system_bits):
    """Worst-case polynomial sampler in the certified long regime and base cases."""
    if n < 1 or length < 0 or precision < 1:
        raise ValueError("require n >= 1, length >= 0 and positive precision")
    if length == 0:
        return ()
    if n == 1 or length % 2:
        raise ValueError("infeasible literal bridge")
    if n == 2:
        return (0,) * length
    k = n - 1
    width = ceil_log2(k) + ceil_log2(length) + precision + 2
    if length == 2:
        gate = (k * randbits(width)) >> width
        return (gate, gate)
    layout = certified_layout(n, precision)
    if length < layout.length:
        raise ValueError("length below the certified dense threshold")
    word = [(k * randbits(width)) >> width for _ in range(length)]
    decoded = repair(n, word, layout)
    return (0,) * length if decoded is None else decoded


def sample_dense_epsilon(n, length, binary_fraction_digits, randbits=system_bits):
    """Use a promised valid positive binary fraction 0.digits < 1."""
    return sample_dense(n, length, binary_precision(binary_fraction_digits), randbits)
