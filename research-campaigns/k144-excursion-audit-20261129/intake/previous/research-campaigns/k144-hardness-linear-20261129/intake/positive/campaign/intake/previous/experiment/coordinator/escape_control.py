"""Exact symbolic implementation of escape-law-v2.md. Pass a fresh fair-bit source."""
from itertools import product

SYMBOLS = tuple((h, i, j, c) for h, i, j, c in
                product(range(6), range(3), range(3), ("I", "A", "B", "G"))
                if i != j)
ZERO = SYMBOLS[0]
CYCLE = ((0, 1), (1, 2), (2, 0))


def commutator(left, right):
    return left + right + left[::-1] + right[::-1]


def unit_relation(symbol):
    h, i, j, c = symbol
    b = 3 - i - j
    return commutator([(h, i, b, c)], [(h, b, j, "I")]) + [symbol]


def deletion_chunks(symbol, depth):
    h, i, j, _ = symbol
    b = 3 - i - j
    other = (h + 1) % 6
    word = unit_relation(symbol) + unit_relation((other, 0, 2, "I"))
    for t in range(depth):
        yield word
        if t + 1 < depth:
            word = commutator(commutator(word, [(h, j, b, "B")]),
                              [(h, b, j, "I")])


def menu_length(depth):
    return 4 * (4 ** depth - 1) - 2 * depth


def projected_stack(word):
    stack = []
    for h, i, j, c in word:
        if h == 0 and c == "I" and (i, j) in CYCLE:
            if stack and stack[-1] == (i, j):
                stack.pop()
            else:
                stack.append((i, j))
    return tuple(stack)


def sample(s, m, bits):
    """bits(n) supplies a uniform n-bit integer. Model s>=15, even m>=0."""
    if s < 15 or m < 0 or m % 2:
        raise ValueError("M1 requires s>=15 and this control takes an even length")
    if m < 2888:
        return [ZERO] * m
    depth = 0
    while depth < s and 288 * menu_length(depth + 1) <= m:
        depth += 1
    if depth == 0:
        return [ZERO] * m

    syndrome = [bits(1) for _ in range(143)]
    syndrome.append(sum(syndrome) % 2)
    output = [ZERO, ZERO]
    for a, selected in zip(SYMBOLS, syndrome):
        if selected:
            output.extend(unit_relation(a))
    output.extend([ZERO] * (722 - len(output)))

    for a in SYMBOLS:
        for chunk in deletion_chunks(a, depth):
            output.extend(chunk if bits(1) else [ZERO] * len(chunk))

    for _ in range(m // 24):
        draw = bits(2)
        i, j = CYCLE[(0, 0, 1, 2)[draw]]
        output.extend([(0, i, j, "I"), (0, j, i, "I")] * 3)

    output.extend([ZERO] * (m - len(output)))
    return output
