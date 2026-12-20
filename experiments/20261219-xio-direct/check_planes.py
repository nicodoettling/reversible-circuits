"""Deterministic geometry checks for Q13 at Q=4, D=2."""

from itertools import combinations
import json


ROWS = range(64)


def mul(v, x):
    return (0, x, (x << 1) ^ (7 if x >= 2 else 0))[v]


def label(i, v, transverse):
    x, y, z = i >> 4, (i >> 2) & 3, i & 3
    if transverse:
        return (y ^ mul(v, x), z)
    return (x, z ^ mul(v, y))


def lines(i, transverse):
    return [sum(1 << j for j in ROWS
                if label(i, v, transverse) == label(j, v, transverse))
            for v in range(3)]


def read(mask, a, b, c):
    x = (mask & a).bit_count() & 1
    y = (mask & b).bit_count() & 1
    z = (mask & c).bit_count() & 1
    return (x & y) ^ (x & z) ^ (y & z)


def check():
    plane_only = extra = incidences = boundary = 0
    for w in range(4):
        offset = 16*w
        plane = 65535 << offset
        for i in ROWS:
            selected = lines(i, i >> 4 == w)
            assert all(x.bit_count() == 4 for x in selected)
            assert all((x & plane) == ((1 << i) & plane) for x in selected)
            assert all((x & y) == 1 << i for x, y in combinations(selected, 2))
            incidences += 3
            # All plane configurations, with contributions restricted to that plane.
            a, b, c = [(x & plane) >> offset for x in selected]
            target = ((1 << i) & plane) >> offset
            for pattern in range(65536):
                assert read(pattern, a, b, c) == int(bool(pattern & target))
            plane_only += 65536
            for pattern in (0, 1, 0xaaaa, 0x9619, 65535):
                for j in ROWS:
                    if (1 << j) & plane:
                        continue
                    mask = (pattern << offset) | (1 << j)
                    assert read(mask, *selected) == ((mask >> i) & 1)
                    extra += 1
            # One extra, non-target neighbor on each of two selected lines.
            mask = 0
            for line in selected[:2]:
                others = line ^ (1 << i)
                mask |= others & -others
            assert not (mask & plane) and not (mask & (1 << i))
            assert mask.bit_count() == 2 and read(mask, *selected) == 1
            boundary += 1
    return dict(incidences=incidences, plane_only=plane_only,
                one_extra=extra, two_extra_boundary=boundary)


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
