"""Encode random binary syndrome equations as fixed-length K144 identities.

The ideal code-game branch is near uniform on the framed relation language.
Both branches have a simple literal distinguisher from the full K144 cover.
"""

import argparse
import json
import math
from pathlib import Path
import secrets
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "coordinator"))
from ring_sweep_v1 import INDEX, sweep


def sizes(s):
    if not isinstance(s, int) or s < 15:
        raise ValueError("s must be an integer at least 15")
    rows = math.isqrt(s // 15)
    cols = 2 * rows
    return rows, cols, cols // 16


def syndrome(matrix, vector):
    return sum(((row & vector).bit_count() % 2) << i for i, row in enumerate(matrix))


def coset_sample(matrix, cols, rhs, getbits):
    rows = [row | (((rhs >> i) & 1) << cols) for i, row in enumerate(matrix)]
    pivots = []
    for bit in range(cols):
        start = len(pivots)
        which = next((j for j in range(start, len(rows)) if rows[j] & (1 << bit)), None)
        if which is None:
            continue
        rows[start], rows[which] = rows[which], rows[start]
        for j in range(len(rows)):
            if j != start and rows[j] & (1 << bit):
                rows[j] ^= rows[start]
        pivots.append(bit)
        if len(pivots) == len(rows):
            break
    if len(pivots) != len(rows):
        return None
    mask = sum(1 << bit for bit in pivots)
    vector = getbits(cols) & ~mask
    for bit, equation in zip(pivots, rows):
        value = ((equation >> cols) ^ (equation & vector).bit_count()) & 1
        vector |= value << bit
    return vector


def weight_mask(n, weight, rank):
    if rank < 0 or rank >= math.comb(n, weight):
        raise ValueError("rank outside weight layer")
    answer = 0
    for i in range(n):
        if not weight:
            break
        zero_count = math.comb(n - i - 1, weight) if weight <= n - i - 1 else 0
        if rank >= zero_count:
            rank -= zero_count
            answer |= 1 << i
            weight -= 1
    return answer


def polynomial_product(left, right):
    result = 0
    while right:
        if right & 1:
            result ^= left
        left <<= 1
        right >>= 1
    return result


def relation_word(s, matrix, rhs, vector):
    """Encode given H,y,x, including potentially false equations for testing."""
    rows, cols, _ = sizes(s)
    if len(matrix) != rows or any(not 0 <= row < (1 << cols) for row in matrix):
        raise ValueError("wrong matrix shape")
    if not 0 <= rhs < (1 << rows) or not 0 <= vector < (1 << cols):
        raise ValueError("out-of-range equation")
    tag = []
    for value in (*matrix, vector):
        for bit in range(cols):
            symbol = (value >> bit) & 1
            tag.extend((symbol, symbol))
    spacing = 2 * cols - 1
    matrix_poly = sum(row << (i * spacing) for i, row in enumerate(matrix))
    vector_poly = sum(((vector >> j) & 1) << (cols - 1 - j) for j in range(cols))
    product = polynomial_product(matrix_poly, vector_poly)
    witness_poly = product
    for i in range(rows):
        pos = i * spacing + cols - 1
        witness_poly = (witness_poly & ~(1 << pos)) | (((rhs >> i) & 1) << pos)
    first = sweep(0, 0, 1, matrix_poly)
    second = sweep(0, 1, 2, vector_poly)
    third = sweep(0, 0, 2, witness_poly)
    word = tuple(tag) + first + second + first[::-1] + second[::-1] + third
    if len(word) % 2:
        a = INDEX[0, 0, 1, "I"]
        b = INDEX[0, 1, 2, "I"]
        c = INDEX[0, 0, 2, "I"]
        word += (a, b, a, b, c)
    remaining = 36 * s - len(word)
    if remaining < 0 or remaining % 2:
        raise AssertionError("literal schedule bound failed")
    return word + (0,) * remaining


def from_challenge(s, matrix, rhs, getbits=secrets.randbits):
    rows, cols, _ = sizes(s)
    if len(matrix) != rows or any(not 0 <= row < (1 << cols) for row in matrix):
        raise ValueError("wrong matrix shape")
    if not 0 <= rhs < (1 << rows):
        raise ValueError("out-of-range syndrome")
    vector = coset_sample(matrix, cols, rhs, getbits)
    if vector is None:
        return (0,) * (36 * s)
    return relation_word(s, matrix, rhs, vector)


def sample(s, getbits=secrets.randbits, planted=True):
    rows, cols, weight = sizes(s)
    matrix = tuple(getbits(cols) for _ in range(rows))
    if planted:
        count = math.comb(cols, weight)
        rank = getbits(count.bit_length() + 18 * s) % count
        rhs = syndrome(matrix, weight_mask(cols, weight, rank))
    else:
        rhs = getbits(rows)
    return from_challenge(s, matrix, rhs, getbits)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("s", type=int)
    parser.add_argument("--null", action="store_true")
    args = parser.parse_args()
    print(json.dumps(sample(args.s, planted=not args.null)))
