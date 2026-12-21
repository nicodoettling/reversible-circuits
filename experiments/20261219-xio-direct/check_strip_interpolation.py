"""Forward identities for Q224 on small supplied binary factor lists."""

from itertools import product
import json


def transpose(a):
    return tuple(zip(*a))


def multiply(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) % 2 for col in transpose(b))
                 for row in a)


def add(a, b):
    return tuple(tuple(x ^ y for x, y in zip(r, s)) for r, s in zip(a, b))


def matrices(rows, cols):
    for bits in product((0, 1), repeat=rows*cols):
        yield tuple(bits[i*cols:(i+1)*cols] for i in range(rows))


def inner(a, b, q):
    # Only for the small supplied factors. Keep the two inverses separate.
    d = len(b)
    unit = tuple(tuple(int(i == j) for j in range(d)) for i in range(d))
    x = next((v for v in matrices(q, d) if multiply(tuple(r[:q] for r in b), v) == unit), None)
    y = next((v for v in matrices(d, q) if multiply(v, a[:q]) == unit), None)
    return multiply(x, y) if x and y else None


def read(y, h, u, g):
    q = len(g)
    f = add(y, h) if u else y
    v = multiply(multiply(tuple(row[:q] for row in f), g), f[:q])
    return add(v, h) if u else v


def sweep(q):
    checked = rank_fail = differing = 0
    for a0 in matrices(q, 2):
        a = a0 + ((1, 1),)
        for bt in matrices(q, 2):
            b = transpose(bt + ((1, 0),))
            star = inner(a, b, q)
            if star is None:
                rank_fail += 1
                continue
            fs, gs = [], []
            for s in (0, 1):
                left = tuple((row[s],) for row in a)
                right = (b[s],)
                fs.append(multiply(left, right))
                gs.append(inner(left, right, q))
            h = add(*fs)
            y = fs[0]
            for u, g in ((0, gs[0]), (0, star), (1, star), (1, gs[1])):
                assert read(y, h, u, g) == y
            differing += gs[0] != gs[1]
            checked += 1
    assert checked == ((2**q-1)*(2**q-2))**2
    return dict(q=q, accepted=checked, deficient=rank_fail, different_local=differing)


if __name__ == "__main__":
    print(json.dumps([sweep(q) for q in (2, 3)], indent=2))
