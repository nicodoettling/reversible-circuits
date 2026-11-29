"""One-bit native terminals encoding a crossed equality relation."""
from clock_fiber_v1 import INDEX


def axis_word(h, bits):
    drive = (INDEX[h, 1, 2, "B"], INDEX[h, 2, 1, "I"])
    word = []
    for b in bits:
        word.append(INDEX[h, 2 if b else 1, 0, "A"])
        word.extend(drive)
    return tuple(word) + drive[::-1] * len(bits)


def prefix(x, y, xx, yy):
    sizes = {len(w) for w in (x, y, xx, yy)}
    if len(sizes) != 1:
        raise ValueError("unequal block lengths")
    return axis_word(0, x) + axis_word(1, y) + axis_word(0, xx)[::-1] + axis_word(1, yy)[::-1]
