"""Finite incidence and Walsh identities for Q81, no scheme experiments."""

from itertools import product
from collections import Counter
import json


def supports():
    # Three squares, two columns per square. Each path edge reserves
    # every square where it succeeded before any later edge can use it.
    cases = 0
    for marks in product(range(4), repeat=3):
        base = [sum((1 << (2 * i + j)) for i, mask in enumerate(marks)
                    if mask & (1 << j)) for j in range(2)]
        base.append(0)
        for proposals in product(range(64), repeat=2):
            used = {i for i, e in enumerate(marks) if e}
            masks = [0]
            for proposed in proposals:
                m = 0
                for off in range(2):
                    for i in range(3):
                        bit = 1 << (2 * i + off)
                        if i not in used and bit & proposed:
                            m |= bit
                            used.add(i)
                masks.append(m)
            masks.append(0)
            total = 0
            for j in range(3):
                actual = base[j] ^ masks[j] ^ masks[j + 1]
                for i in range(3):
                    assert (actual >> (2 * i)) & 3 != 3
                total ^= actual
            assert total == base[0] ^ base[1]
            cases += 1
    return cases


def edge_splits():
    cases = 0
    for p in (2, 3, 4):
        for terms in product(range(4), repeat=p):
            outputs = set()
            want = 0
            for t in terms:
                want ^= t
            for a in product(range(4), repeat=p - 1):
                edges = (0,) + a + (0,)
                y = tuple(t ^ edges[j] ^ edges[j + 1] for j, t in enumerate(terms))
                actual = 0
                for t in y:
                    actual ^= t
                assert actual == want
                outputs.add(y)
                cases += 1
            assert len(outputs) == 4**(p - 1)
            for i in range(p):
                assert set(Counter(y[i] for y in outputs).values()) == {4**(p - 2)}
    return cases


def split_moment():
    # Integer Walsh numerator; means scaled by 2 and no rational rounding.
    cases = 0
    for f in product(range(-2, 3), repeat=4):
        for m in (1, 2):
            a = sum((-1 if j & m else 1) * f[j] for j in range(4))
            g = [1, 0, 0, 0]
            for p in range(1, 9):
                g = [sum(g[y ^ j] * f[j] for j in range(4)) for y in range(4)]
                assert sum((-1 if j & m else 1) * g[j] for j in range(4)) == a**p
                cases += 1
    return cases


def sizes():
    n_cases = 0
    for b in range(24, 961):
        s = 1 << (b // 24)
        k0 = 1 << (2 * (b // 5))
        k = 1 << (2 * ((5 * b) // 12))
        blocks = 2**b // s**2
        width = k0 + k0**2 + 2 * k * s**2
        assert width**12 <= (4**12) * 2**(11 * b)
        assert s**2 * blocks == 2**b
        assert (2**b // s)**24 <= 2**(23 * b + 24)
        n_cases += 1
    return n_cases


if __name__ == "__main__":
    print(json.dumps({"reserved_supports": supports(), "edge_splits": edge_splits(),
                      "walsh_moments": split_moment(), "dimensions": sizes()},
                     sort_keys=True, indent=2))
