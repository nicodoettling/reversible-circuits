"""Count tilting and the signed submeasure identity, Q86. Exact fractions."""

from fractions import Fraction as F
from itertools import product
from math import comb
import json


def binom(n, p):
    return [comb(n, i) * p**i * (1 - p)**(n-i) for i in range(n+1)]


def counts(n, u, v, h):
    # n rows in each half, u and v fixed ones before masking.
    a = [0] * (2*n+1)
    for i, x in enumerate(binom(v, 1-h)):
        for j, y in enumerate(binom(n-v, h)):
            a[u+i+j] += x*y
    assert sum(a) == 1
    return a


def pgf(a, z):
    return sum(x * z**i for i, x in enumerate(a))


def check():
    tilts = gates = 0
    for n, c in product(range(2, 9), (F(1, 8), F(1, 7))):
        r = F(1, 19)
        h = (2*c - 2*r) / (1 - 2*r)
        ref = binom(2*n, c)
        for u, v in product(range(n+1), repeat=2):
            law = counts(n, u, v, h)
            mu = u + n*h + v*(1-2*h)
            assert mu == sum(j*x for j, x in enumerate(law))
            for j in range(1, 2*n):
                x = F(j, 2*n)
                z = x*(1-c) / (c*(1-x))
                hz = h*z / (1-h+h*z)
                g = pgf(law, z)
                assert g <= (1 + (z-1)*mu/(2*n))**(2*n)
                y = law[j] * z**j / g
                assert y <= max(binom(n-v, hz))
                ref_y = ref[j] * z**j / pgf(ref, z)
                assert ref_y == max(binom(2*n, x))
                assert law[j] / ref[j] == g*y / (pgf(ref, z)*ref_y)
                tilts += 1
            for cut in (0, 1, n):
                central = range(cut, 2*n+1-cut)
                scale = max([F(1)] + [law[j]/ref[j] for j in central])
                retain = [law[j]/(scale*ref[j]) if j in central else 0
                          for j in range(2*n+1)]
                assert all(0 <= p <= 1 for p in retain)
                assert [scale*p*q for p, q in zip(retain, ref)] == [
                    law[j] if j in central else 0 for j in range(2*n+1)]
                gates += 1
    return {"tilted_masses": tilts, "submeasures": gates}


if __name__ == "__main__":
    print(json.dumps(check(), sort_keys=True, indent=2))
