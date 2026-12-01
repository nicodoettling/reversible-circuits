"""Literal UT_n(F_2) bridges through exact fixed-base extension counts.

Gate labels are 1,...,n-1, and matrices accumulate by right multiplication.
The full base enumerator and dense syndrome table are finite references.
"""
from bisect import bisect_right
from itertools import product


def base_profile(n, base):
    """Return whether the base closes, and its successive final columns."""
    if n < 2:
        raise ValueError("the column decomposition requires n >= 2")
    cols = [1 << i for i in range(n - 1)]
    identity = tuple(cols)
    gaps = [cols[-1]]
    for gate in base:
        if not 1 <= gate < n - 1:
            raise ValueError("base gate outside alphabet")
        cols[gate] ^= cols[gate - 1]
        gaps.append(cols[-1])
    return tuple(cols) == identity, gaps


class FixedBaseLifts:
    """Exact count and unranking of a single base and insertion budget."""

    def __init__(self, n, base, extra):
        if extra < 0:
            raise ValueError("negative insertion count")
        self.base = tuple(base)
        self.terminal = n - 1
        self.extra = extra
        closed, self.vectors = base_profile(n, self.base)
        self.table = []
        self.count = 0
        if not closed:
            return

        width = 1 << (n - 1)
        gap_count = len(self.vectors)
        self.table = [
            [[0] * width for _ in range(extra + 1)]
            for _ in range(gap_count + 1)
        ]
        self.table[gap_count][0][0] = 1
        for t in reversed(range(gap_count)):
            vector = self.vectors[t]
            for left in range(extra + 1):
                row = self.table[t][left]
                after = self.table[t + 1][left]
                if left == 0:
                    row[:] = after
                    continue
                take = self.table[t][left - 1]
                for syndrome in range(width):
                    row[syndrome] = after[syndrome] + take[syndrome ^ vector]

        self.count = self.table[0][extra][0]

    def unrank(self, rank):
        if not 0 <= rank < self.count:
            raise ValueError("rank outside fixed-base fiber")
        t = 0
        left = self.extra
        syndrome = 0
        word = []
        while t < len(self.vectors):
            skip = self.table[t + 1][left][syndrome]
            if rank < skip:
                if t < len(self.base):
                    word.append(self.base[t])
                t += 1
            else:
                rank -= skip
                word.append(self.terminal)
                left -= 1
                syndrome ^= self.vectors[t]
        if (rank, left, syndrome) != (0, 0, 0):
            raise AssertionError("inconsistent terminal DP state")
        return tuple(word)


class ExplicitBridge:
    """Global unranking using every possible base, exponential in general."""

    def __init__(self, n, length):
        if n < 1 or length < 0:
            raise ValueError("expected n >= 1 and length >= 0")
        self.n = n
        self.length = length
        self.fibers = []
        self.ends = []
        self.count = 0
        if length == 0:
            self.count = 1
            return
        if n == 1 or length % 2:
            return
        for h in range(0, length + 1, 2):
            for base in product(range(1, n - 1), repeat=h):
                fiber = FixedBaseLifts(n, base, length - h)
                if fiber.count:
                    self.count += fiber.count
                    self.ends.append(self.count)
                    self.fibers.append(fiber)

    def unrank(self, rank):
        if not 0 <= rank < self.count:
            raise ValueError("rank outside identity fiber")
        if self.length == 0:
            return ()
        i = bisect_right(self.ends, rank)
        start = self.ends[i - 1] if i else 0
        return self.fibers[i].unrank(rank - start)

    def sample(self, getrandbits):
        """Uniform exact output, expected fewer than two rank proposals."""
        if not self.count:
            raise ValueError("empty bridge")
        bits = (self.count - 1).bit_length()
        if not bits:
            return self.unrank(0)
        while True:
            rank = getrandbits(bits)
            if rank < self.count:
                return self.unrank(rank)

    def sample_dyadic(self, getrandbits, accuracy_bits):
        """At most 2**(-accuracy_bits) TV, with bounded fair-bit consumption."""
        if accuracy_bits < 1 or not self.count:
            raise ValueError("expected positive accuracy_bits and nonempty bridge")
        bits = (self.count - 1).bit_length() + accuracy_bits
        return self.unrank((getrandbits(bits) * self.count) >> bits)
