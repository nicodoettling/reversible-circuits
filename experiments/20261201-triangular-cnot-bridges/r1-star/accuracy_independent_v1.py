"""Accuracy-independent long-length upper-neighbor CNOT bridge threshold."""
from pathlib import Path
from secrets import randbits as system_bits
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "coordinator"))
from triangular_dense_v1 import ceil_log2, certified_layout, endpoint, identity, repair, sample_dense


class SimulationCap(Exception):
    """Abort to the valid deterministic fallback."""


def uniform_index(size, cap, draw_bits):
    if size == 1:
        return 0
    width = ceil_log2(size)
    for _ in range(cap):
        x = draw_bits(width)
        if x < size:
            return x
    raise SimulationCap


def required_length(n):
    if type(n) is not int or n < 3:
        raise ValueError("the block threshold requires at least three wires")
    return (n*(n-1)//2-1)*certified_layout(n,1).length


def bad_block(n, block, layout):
    # The current endpoint has the right parity regardless of the block length.
    return repair(n, block, layout, endpoint(n,block)) is None


def first_good_repair(n, word, layout, blocks):
    m = layout.length
    for block_index in range(blocks):
        start = block_index*m
        end = start+m
        # A B C = I exactly if B = A^{-1} C^{-1}; every letter is involutive.
        required_word = tuple(reversed(word[:start])) + tuple(reversed(word[end:]))
        fill = repair(n, word[start:end], layout, endpoint(n,required_word))
        if fill is not None:
            return tuple(word[:start]) + fill + tuple(word[end:])
    return None


def doubled_bad_block(n, layout, steps, tickets, randbelow):
    """Truncated walker. A hit returns its accompanying bad block."""
    height = 0
    for _ in range(steps):
        for _ in range(tickets):
            if randbelow(3) == 0:
                height -= 1
                break
            block = tuple(randbelow(n-1) for _ in range(layout.length))
            if bad_block(n, block, layout):
                height += 1
                if height == 1:
                    return block
                break
        else:
            raise SimulationCap
    return None


def _sample_layout(n, length, precision, layout, draw_bits):
    """Internal engine; the public proof uses the checked certified layout."""
    blocks = n*(n-1)//2-1
    m = layout.length
    tail = length-blocks*m
    if tail < 0:
        raise ValueError("length below the multiple-block threshold")
    rounds = 3*(precision+4)
    walkers = rounds*blocks
    steps = 4*(precision+ceil_log2(walkers)+5)
    tickets = 2*(precision+ceil_log2(walkers*steps)+5)
    draws = rounds*(2*length+2)+walkers*steps*tickets*(m+1)
    cap = precision+ceil_log2(draws)+5

    def randbelow(size):
        return uniform_index(size, cap, draw_bits)

    try:
        for _ in range(rounds):
            if randbelow(2) == 0:
                word = tuple(randbelow(n-1) for _ in range(length))
                decoded = first_good_repair(n,word,layout,blocks)
                if decoded is not None:
                    return decoded
            else:
                word = []
                for _ in range(blocks):
                    sample = doubled_bad_block(n,layout,steps,tickets,randbelow)
                    if sample is None:
                        break
                    word.extend(sample)
                else:
                    word.extend(randbelow(n-1) for _ in range(tail))
                    if endpoint(n,word) == identity(n):
                        return tuple(word)
    except SimulationCap:
        pass
    return (0,)*length


def sample_precision_independent(n, length, precision, draw_bits=system_bits):
    """Strictly TV <= 2^-precision on even L >= required_length(n) and base cases."""
    if any(type(x) is not int for x in (n,length,precision)) or n < 1 or length < 0 or precision < 1:
        raise ValueError("require integer n>=1, length>=0, precision>=1")
    if length <= 2 or n < 3 or length % 2:
        return sample_dense(n,length,precision,draw_bits)
    return _sample_layout(n,length,precision,certified_layout(n,1),draw_bits)
