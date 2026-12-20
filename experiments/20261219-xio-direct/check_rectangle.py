"""Modular matrix identities in Q17. Deterministic fixtures, no primitives."""

from itertools import product
import json


def box(c):
    q = 2*c*c

    def add(*terms):
        return tuple(tuple(sum(vals) % q for vals in zip(*rows))
                     for rows in zip(*terms))

    def scale(a, x):
        return tuple(tuple(a*v % q for v in row) for row in x)

    def mul(a, b):
        assert len(a[0]) == len(b)
        return tuple(tuple(sum(u*v for u, v in zip(row, col)) % q
                           for col in zip(*b)) for row in a)

    return q, add, scale, mul


def fixture(m, n, seed):
    return tuple(tuple((seed+1)*(i+1)-j*j+seed*(j-2*i)+3*i*j
                       for j in range(n)) for i in range(m))


def unit(length, i):
    return tuple((int(i == j),) for j in range(length))


def transpose(a):
    return tuple(zip(*a))


def rectangles():
    count = high = 0
    for c, (l, p) in product((2, 4, 8), ((2, 1), (2, 3), (3, 2))):
        q, add, scale, mul = box(c)
        delta = c*c

        def sub(a, b):
            return add(a, scale(-1, b))

        def keys(T, U, x, y, M, r, h):
            X = add(sub(T, mul(x, h)), mul(M, W))
            Z = add(sub(U, mul(r, y)), mul(V, sub(mul(x, y), M)))
            return X, Z

        def reading(X, Z, r, h):
            return add(mul(V, X), mul(Z, W), mul(r, h))

        for s, t, sign, seed in product(range(l), range(l), (-1, 1), range(6)):
            u, b = unit(l, s), transpose(unit(l, t))
            pt = mul(u, b)
            V, W = fixture(l, p, seed), fixture(p, l, seed+3)
            v = fixture(p-1, 1, seed+2) + ((1,),)
            w = transpose(fixture(p-1, 1, seed+5) + ((1,),))
            # Define the two exact residuals for arbitrary integer matrices.
            e, f = sub(mul(V, v), scale(c, u)), sub(mul(w, W), scale(c, b))
            d, g = fixture(l, 1, seed+1), fixture(1, l, seed-2)
            x, y = fixture(p, 1, seed+3), fixture(1, p, seed+9)
            T, U, M = fixture(p, l, 4), fixture(l, p, 2), fixture(p, p, seed)
            r, h = add(mul(V, x), d), add(mul(y, W), g)
            X, Z = keys(T, U, x, y, M, r, h)
            assert reading(X, Z, r, h) == add(mul(V, T), mul(U, W), mul(d, g))
            T1 = add(T, scale(sign*c, mul(v, b)))
            x1, y1 = sub(x, v), sub(y, w)
            M1 = sub(M, mul(v, y1))
            d1, g1 = add(d, e), add(g, f)
            r1 = add(mul(V, x1), scale(c, u), d1)
            h1 = add(mul(y1, W), scale(c, b), g1)
            assert (r, h) == (r1, h1)
            X1, Z1 = keys(T1, U, x1, y1, M1, r1, h1)
            assert sub(X1, X) == add(mul(v, g1), scale((1+sign)*c, mul(v, b)))
            assert sub(Z1, Z) == mul(d, w)
            if sign == 1:
                assert sub(X1, X) != mul(v, g1)
                assert mul(V, scale(2*c, v)) == scale(2*c, e)
                high += 1
            assert reading(X1, Z1, r, h) == add(
                mul(V, T1), mul(U, W), scale(delta, pt), mul(d1, g1),
                scale(c, add(mul(u, g1), mul(d1, b))))
            # (17.6), using the integer coefficient change -sign.
            assert mul(V, T) == add(mul(V, T1), scale(-sign*delta, pt),
                                    scale(-sign*c, mul(e, b)))
            count += 1
    return count, high


def bijections():
    q = 8
    triples = set(product(range(q), repeat=3))
    count = 0
    for v, w in product(range(q), repeat=2):
        changed = {((x-v) % q, (y-w) % q, (a-v*(y-w)) % q)
                   for x, y, a in triples}
        assert changed == triples
        count += len(triples)
    return count


if __name__ == "__main__":
    matrix, high = rectangles()
    print(json.dumps(dict(rectangles=matrix, required_high=high,
                          triangular=bijections()), indent=2))
