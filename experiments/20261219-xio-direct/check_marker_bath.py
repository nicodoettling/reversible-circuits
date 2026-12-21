"""Forward checks of the Q217 wrapper and fixed-slot paths on small circuits."""
from functools import lru_cache
import json


@lru_cache(maxsize=16384)
def multiply(left, right):
    return tuple(left[i] for i in right)


def check(n, conditional):
    size = 1 << n
    identity = tuple(range(size))

    def action(word):
        acc = identity
        for g in reversed(word):
            acc = multiply(g, acc)
        return acc

    def toggle(t, controls=0):
        assert not t & controls and controls.bit_count() <= 2
        return tuple(x ^ t if x & controls == controls else x for x in identity)

    def mixed(t, negative, positive=0):
        pre = [toggle(1 << j) for j in range(n) if (1 << j) & negative]
        return pre + [toggle(t, negative | positive)] + pre[::-1]

    # The extra swap in either enlarged leg misses the other leg entirely.
    a = mixed(1, 2, 8 if conditional else 0)
    b = mixed(2, 5)
    c = mixed(1, 6)
    d = mixed(2, 1, 8 if conditional else 0)
    w = (a + b) * 2
    v = (c + d) * 2 + [toggle(8), toggle(8)]
    desired = tuple((x & ~7) | (x % 8 + 1) % 3
                    if x % 8 < 3 and (not conditional or x & 8)
                    else x for x in identity)
    assert action(w) == action(v) == desired
    m = max(len(w), len(v))
    slots = 8 * (n + 1) * (m + 1)

    def marker(level, index):
        gate = (1, 0, 2, 4, 3, 5, 6, 7)
        return tuple((x & ~7) | gate[x % 8] if x >> (n - level) == index else x
                     for x in identity)

    def root(word, mark):
        return word[::-1] + [mark] + word

    table = marker(0, 0)
    line = root(w, table)
    assert multiply(action(line), table) == desired
    active = len(line)
    line += [identity] * (slots - active)
    peak = active
    edits = slides = leaves = 0

    def replace(i, left, right, slide=False):
        nonlocal edits, slides
        assert 0 <= i < slots - 1
        assert multiply(*line[i:i + 2]) == multiply(left, right)
        if slide:
            assert identity in (left, right)
        line[i:i + 2] = left, right
        edits += 1
        slides += int(slide)

    def insert(i, old, pair):
        nonlocal active, peak
        assert old in (0, 1)
        for _ in range(2 - old):
            assert active < slots and line[active] == identity
            for j in range(active - 1, i + old - 1, -1):
                replace(j, identity, line[j], True)
            active += 1
        replace(i, *pair)
        peak = max(active, peak)

    def contract(i, new):
        nonlocal active
        replace(i, new, identity)
        for _ in range(1 + int(new == identity)):
            for j in range(i + int(new != identity), active - 1):
                replace(j, line[j + 1], identity, True)
            active -= 1

    def conjugate(g, atom):
        out = multiply(multiply(g, atom), g)
        assert sum(x != y for x, y in enumerate(out)) == 4
        assert multiply(out, out) == identity
        return out

    def visit(i, level, index):
        nonlocal leaves
        mark = marker(level, index)
        assert line[i:i + 2 * len(w) + 1] == root(w, mark)
        if level == n - 3:
            leaves += 1
            for j, g in reversed(list(enumerate(w[::-1]))):
                pos = i + j
                atom = conjugate(g, line[pos + 1])
                replace(pos, atom, g)
                contract(pos + 1, identity)
            assert line[i] == action(root(v, mark))
            for j, g in enumerate(v[::-1]):
                pos = i + j
                insert(pos + 1, 0, (g, g))
                replace(pos, g, conjugate(g, line[pos]))
        else:
            pos = i + len(w)
            insert(pos, 1, (marker(level + 1, 2 * index), marker(level + 1, 2 * index + 1)))
            for j, g in enumerate(w):
                insert(pos + 1 + j, 0, (g, g))
            visit(i, level + 1, 2 * index)
            visit(i + 2 * len(v) + 1, level + 1, 2 * index + 1)
            for j in reversed(range(len(v))):
                contract(i + len(v) + 1 + j, identity)
            contract(i + len(v), mark)
        assert line[i:i + 2 * len(v) + 1] == root(v, mark)

    visit(0, 0, 0)
    assert line == root(v, table) + [identity] * (slots - 2 * len(v) - 1)
    assert multiply(action(line), table) == desired
    assert edits < 100 * size * (slots + 1)**3 and leaves == size // 8
    return dict(n=n, conditional=conditional, lengths=[len(w), len(v)],
                slots=slots, peak=peak, leaves=leaves, edits=edits, slides=slides)


if __name__ == "__main__":
    print(json.dumps([check(n, cond) for n in (4, 5, 6, 7) for cond in (False, True)],
                     indent=2))
