"""Q232 finite geometry and forward equality checks over binary tables."""

from itertools import combinations
import json


def sparse(l, radius):
    return [sum(1 << i for i in J) for k in range(radius+1)
            for J in combinations(range(l), k)]


def lines(side, n):
    grid = list(range(side*side))
    slopes = 4*n+1
    banks, incidence = [], [[] for _ in grid]
    for z in range(slopes):
        count = (1+z)*(side-1)+1
        rows = [0]*count
        for i in grid:
            a, b = divmod(i, side)
            c = b+z*a
            incidence[i].append(len(banks)+c)
            rows[c] |= 1 << i
        banks += rows
    incidence = [sum(1 << j for j in js) for js in incidence]
    assert all(v.bit_count() == slopes for v in incidence)
    assert all((u & v).bit_count() <= 1 for u, v in combinations(incidence, 2))

    def measure(x):
        return sum(((x & line).bit_count() & 1) << i for i, line in enumerate(banks))

    def read(s):
        return sum((int((s & mask).bit_count() > 2*n) << i)
                   for i, mask in enumerate(incidence))

    for x in sparse(len(grid), 2*n):
        assert read(measure(x)) == x
    vals = [(x, measure(x)) for x in sparse(len(grid), n)]
    shifts = 0
    for x, u in vals:
        for delta, v in vals:
            assert read(u ^ v) == x ^ delta
            shifts += 1
    return dict(side=side, n=n, slopes=slopes, lines=len(banks),
                occupied=sum(bool(x) for x in banks),
                decoded=len(sparse(len(grid), 2*n)), shifted=shifts)


def lifted():
    # r=w=1: full table in row-major order. L=[p,1], R=[q;1].
    count = toggles = 0
    for p in (0, 1):
        for q in (0, 1):
            def pi(x):
                return ((x >> 3) ^ (p & (x >> 1)) ^
                        (q & (x >> 2)) ^ (p & q & x)) & 1
            for x in range(16):
                for z in range(16):
                    for eh in (0, 1):
                        y = pi(x) ^ eh
                        for changed in (0, 1):
                            v = x ^ (z*changed)
                            h = eh ^ (pi(z)*changed)
                            head = v & 7
                            tail = y ^ h ^ pi(head)
                            assert v == head | (tail << 3)
                            assert pi(v) ^ h == y
                            count += 1
                            toggles += int(changed and pi(z))
    return dict(reads=count, changed_parity=toggles)


if __name__ == "__main__":
    print(json.dumps({"grids": [lines(t, n) for t, n in ((3, 1), (4, 2), (5, 2))],
                      "lifts": lifted()}, indent=2))
