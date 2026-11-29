"""Kassabov K144 v1. The least significant field is coordinate zero."""

from itertools import product


COEFFICIENTS = ("I", "A", "B", "G")
SYMBOLS = tuple(
    (h, i, j, c)
    for h, i, j, c in product(range(6), range(3), range(3), COEFFICIENTS)
    if i != j
)


def matrix_image(s, coefficient, vector, line_rank=0):
    """Multiply an s-bit column by one coefficient on this line."""
    if coefficient == "I":
        return vector
    if coefficient == "A":
        return (vector & 1) << 1
    if coefficient == "B":
        return (vector >> 1) | ((vector & 1) << (s - 1))
    if coefficient != "G":
        raise ValueError("unknown coefficient")
    mask = (1 << s) - 1
    answer = 0
    for row in range(s):
        row_bits = line_rank & mask
        answer |= ((row_bits & vector).bit_count() & 1) << row
        line_rank >>= s
    return answer


def apply(s, symbol, point):
    """Apply one symbol to a tuple of six binary vector coordinates."""
    if s < 15 or symbol not in SYMBOLS:
        raise ValueError("parameter or symbol outside K144")
    side = (1 << (3 * s)) - 1
    if len(point) != 6 or any(x < 0 or x > side for x in point):
        raise ValueError("point encoding out of range")
    if 0 in point:
        return point
    h, i, j, c = symbol
    line = 0
    if c == "G":
        for t, x in enumerate(point):
            if t != h:
                line = side * line + x - 1
    source = (point[h] >> (s * j)) & ((1 << s) - 1)
    change = matrix_image(s, c, source, line)
    result = list(point)
    result[h] ^= change << (i * s)
    return tuple(result)


def eval_word(s, word, point):
    for symbol in reversed(word):
        point = apply(s, symbol, point)
    return point


def apply_label(s, symbol, label):
    field_bits = 3 * s
    if not 0 <= label < 1 << (6 * field_bits):
        raise ValueError("label encoding out of range")
    side = (1 << field_bits) - 1
    point = tuple((label >> (h * field_bits)) & side for h in range(6))
    changed = apply(s, symbol, point)
    return sum(x << (h * field_bits) for h, x in enumerate(changed))
