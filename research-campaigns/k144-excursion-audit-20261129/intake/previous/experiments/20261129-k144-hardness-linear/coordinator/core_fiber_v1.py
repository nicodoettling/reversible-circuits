"""Uniformly lift a freely reduced K144 relation, conditional on its core."""
from secrets import randbits


def reduce_word(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def path_counts(degree, length):
    """counts[t][r] walks of length t from distance r to a fixed vertex."""
    if degree < 2 or length < 0:
        raise ValueError("need degree >= 2 and a nonnegative length")
    counts = [[0] * (length + 2) for _ in range(length + 1)]
    counts[0][0] = 1
    for t in range(1, length + 1):
        previous = counts[t - 1]
        counts[t][0] = degree * previous[1]
        for r in range(1, t + 1):
            counts[t][r] = previous[r-1] + (degree-1) * previous[r+1]
    return counts


def unrank(core, degree, length, rank, counts=None):
    """Decode one lexicographic rank without testing the semantic endpoint."""
    core = tuple(core)
    if any(not 0 <= a < degree for a in core) or reduce_word(core) != core:
        raise ValueError("invalid reduced core")
    if len(core) > length or (length-len(core)) % 2:
        raise ValueError("empty fiber")
    if counts is None:
        counts = path_counts(degree, length)
    if not 0 <= rank < counts[length][len(core)]:
        raise ValueError("rank outside fiber")

    # The stack represents red(current^{-1} core), written in reverse order.
    # Prepending the next edge letter either pops the top or pushes that letter.
    relative = list(reversed(core))
    result = []
    for remaining in range(length-1, -1, -1):
        distance = len(relative)
        toward = relative[-1] if relative else None
        for letter in range(degree):
            neighbor = distance-1 if letter == toward else distance+1
            weight = counts[remaining][neighbor]
            if rank < weight:
                result.append(letter)
                if letter == toward:
                    relative.pop()
                else:
                    relative.append(letter)
                break
            rank -= weight
        else:
            raise ArithmeticError("missing rank interval")
    return tuple(result)


def inflate(s, core, getbits=randbits, length=None):
    """The caller supplies a certified core. Default length is exactly 36s."""
    if s < 15:
        raise ValueError("s outside M1")
    m = 36*s if length is None else length
    core = tuple(core)
    if len(core) > m or (m-len(core)) % 2:
        raise ValueError("empty fiber")
    counts = path_counts(144, m)
    total = counts[m][len(core)]
    width = (total-1).bit_length()
    for _ in range(18*s):
        rank = getbits(width)
        if rank < total:
            return unrank(core, 144, m, rank, counts)
    return unrank(core, 144, m, 0, counts)
