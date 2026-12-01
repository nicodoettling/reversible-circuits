"""Exact expected-polynomial dense bridges with polynomial worst-case workspace.

Uses zero-based literal labels and row-bit matrices as in triangular_dense_v1.
The rare branch trades exponential time for polynomial space.
"""
from dataclasses import dataclass
from secrets import randbits as system_bits

from triangular_dense_v1 import ceil_log2, certified_layout, identity, repair


def uniform_below(bound, randbits):
    if bound <= 0:
        raise ValueError("empty integer interval")
    if bound == 1:
        return 0
    width = ceil_log2(bound)
    while True:
        z = randbits(width)
        if z < bound:
            return z


def exact_layout(n, length):
    dimension = n * (n - 1) // 2
    depth = ceil_log2(max(2, length))
    return certified_layout(n, (dimension + 1) * depth)


def _tokenize(n, proposal, layout):
    """Keep A's skeleton; discard every B letter and all fair orientations."""
    k = n - 1
    tokens = []
    pos = 0
    for j, size in enumerate(layout.singles):
        for letter in proposal[pos:pos + size]:
            if letter in (j, k - 1):
                tokens.append(((j,), (k - 1,)))
            else:
                tokens.append(((letter,),))
        pos += size
    for i, (trials, gap) in enumerate(layout.windows):
        options = ((i, i + 1), (i + 1, i))
        for _ in range(trials):
            pair = tuple(proposal[pos:pos + 2])
            tokens.append(options if pair in options else (pair,))
            pos += 2
            for letter in proposal[pos:pos + gap]:
                tokens.append(((letter,),))
            pos += gap
    free = tuple((j,) for j in range(k))
    tokens.extend([free] * (len(proposal) - pos))
    return tuple(tokens)


def _append_word(rows, option):
    # Right-multiplying a matrix by g_j adds its j-th column into column j+1.
    for j in option:
        rows = tuple(row ^ (((row >> j) & 1) << (j + 1)) for row in rows)
    return rows


def _matrix(n, packed):
    rows = []
    for i in range(n):
        width = n - 1 - i
        tail = packed & ((1 << width) - 1)
        rows.append((1 << i) | (tail << (i + 1)))
        packed >>= width
    return tuple(rows)


@dataclass
class _Frame:
    lo: int
    hi: int
    start: tuple
    end: tuple
    next_matrix: int = 0
    subtotal: int = 0
    stage: str = "next"
    left_count: int = 0
    middle_matrix: tuple = ()


class TokenFiber:
    """Count and unrank token words from the identity to a given endpoint."""
    def __init__(self, n, tokens, target=None):
        self.n = n
        self.tokens = tokens
        self.target = identity(n) if target is None else target
        self.order = 1 << (n * (n - 1) // 2)

    def suffix_count(self, lo, start):
        stack = [_Frame(lo, len(self.tokens), start, self.target)]
        returned = None
        while stack:
            frame = stack[-1]
            middle = (frame.lo + frame.hi) // 2
            if returned is not None:
                if frame.stage == "left" and returned:
                    frame.left_count = returned
                    frame.stage = "right"
                    returned = None
                    stack.append(_Frame(middle, frame.hi, frame.middle_matrix, frame.end))
                    continue
                if frame.stage == "right":
                    frame.subtotal += frame.left_count * returned
                frame.stage = "next"
                returned = None
            if frame.lo == frame.hi:
                returned = int(frame.start == frame.end)
            elif frame.hi == frame.lo + 1:
                returned = sum(_append_word(frame.start, option) == frame.end
                               for option in self.tokens[frame.lo])
            elif frame.next_matrix == self.order:
                returned = frame.subtotal
            else:
                frame.middle_matrix = _matrix(self.n, frame.next_matrix)
                frame.next_matrix += 1
                frame.stage = "left"
                stack.append(_Frame(frame.lo, middle, frame.start, frame.middle_matrix))
                continue
            stack.pop()
        return returned

    def unrank(self, rank):
        if rank < 0:
            raise ValueError("rank must be nonnegative")
        current = identity(self.n)
        output = []
        for pos, choices in enumerate(self.tokens):
            for option in choices:
                trial_endpoint = _append_word(current, option)
                count = self.suffix_count(pos + 1, trial_endpoint)
                if rank < count:
                    output.extend(option)
                    current = trial_endpoint
                    break
                rank -= count
            else:
                raise ValueError("rank outside literal token fiber")
        if rank or current != self.target:
            raise ValueError("rank outside literal token fiber")
        return tuple(output)


def exact_trial(n, proposal, layout, randbits):
    """One trial. The envelope proof assumes enough untouched B positions.

    The caller of this kernel must generate the whole proposal exactly iid and
    provide an A layout disjoint from a sufficient B layout. For tiny tests the
    envelope may instead be verified by complete direct enumeration.
    """
    repaired = repair(n, proposal, layout)
    if repaired is not None:
        return repaired if randbits(1) == 0 else None

    tokens = _tokenize(n, proposal, layout)
    denominator = 1
    for choices in tokens:
        denominator *= len(choices)
    fiber = TokenFiber(n, tokens)
    count = fiber.suffix_count(0, identity(n))
    if not count:
        return None
    scale_bits = n * (n - 1) // 2 - 2
    cutoff = count << scale_bits
    if cutoff > denominator:
        raise ValueError("proposal does not satisfy the exact acceptance envelope")
    z = uniform_below(denominator, randbits)
    return fiber.unrank(z >> scale_bits) if z < cutoff else None


def sample_exact(n, length, randbits=system_bits):
    """Uniform literal bridges in the E1 dense regime and feasible base cases."""
    if n < 1 or length < 0:
        raise ValueError("require n >= 1 and nonnegative length")
    if length == 0:
        return ()
    if n == 1 or length % 2:
        raise ValueError("infeasible literal bridge")
    if n == 2:
        return (0,) * length
    if length == 2:
        gate = uniform_below(n - 1, randbits)
        return (gate, gate)
    layout = exact_layout(n, length)
    if length < layout.length + certified_layout(n, 1).length:
        raise ValueError("length below the exact dense certificate threshold")
    while True:
        proposal = [uniform_below(n - 1, randbits) for _ in range(length)]
        result = exact_trial(n, proposal, layout, randbits)
        if result is not None:
            return result
