"""Forward identities for Q181, using only small integer and rational tables."""

import json
from fractions import Fraction
from itertools import product


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def plus(x, y):
    return tuple(a+b for a, b in zip(x, y, strict=True))


def scale(a, x):
    return tuple(a*b for b in x)


def step(matrix, col):
    return tuple(dot(row, col) for row in matrix)


def upper(a, b, c):
    return ((0, a, b), (0, 0, c), (0, 0, 0))


def expansions():
    checks = cuts = 0
    letters = (-1, 0, 1)
    first = ((1, -2, 0), (0, 1, 1))
    for entries in product(letters, repeat=6):
        matrices = (upper(*entries[:3]), upper(*entries[3:]))
        for a, b in product(letters, repeat=2):
            errors = (a, b)
            T = upper(*plus(scale(a, entries[:3]), scale(b, entries[3:])))
            r = plus(scale(a, first[0]), scale(b, first[1]))
            power, partial = r, (0, 0, 0)
            for p in range(4):
                image = plus(partial, step(T, partial))
                residual = plus(r, scale(-1, image))
                assert residual == scale((-1)**p, power)
                if p == 3:
                    assert residual == (0, 0, 0)
                cuts += 1
                expanded = (0, 0, 0)
                for word in product((0, 1), repeat=p+1):
                    col = first[word[0]]
                    coefficient = errors[word[0]]
                    for letter in word[1:]:
                        col = step(matrices[letter], col)
                        coefficient *= errors[letter]
                    expanded = plus(expanded, scale(coefficient, col))
                    checks += 1
                assert expanded == power
                partial = plus(partial, residual)
                power = step(T, power)
    return cuts, checks


def recurrence(coefficients):
    z = coefficients[:-4]
    # The companion variables b_j,c_j have been set to -z_j.
    rows = [z[0]]
    for a, b in zip(z, z[1:]):
        rows.extend((0, 0, b-2*a))
    rows.append(z[-1])
    block = coefficients[-4:]
    rows.extend(sum(block)-a for a in block)
    return tuple(rows)


def combined():
    checks = 0
    for ell in range(4, 101):
        q = 2**ell
        for sign in (-1, 1):
            # Two power reads with the same nonzero residual outside U.
            h = []
            for s in (2, 4):
                z = tuple((s+2)*2**i for i in range(ell))
                offset = sign if s == 4 else 0
                candidate = z + ((offset*pow(3, -1, q)) % q,)*4
                h.append(candidate)
                y = recurrence(candidate)
                assert [v % q for v in y] == (
                    [s+2]+[0]*(len(y)-5)+[offset % q]*4)
            # Test the difference with signal 2 and its reverse with signal -2.
            for direction in (-1, 1):
                m = q//4
                base = scale(m*direction, plus(h[1], scale(-1, h[0])))
                t = Fraction(direction*sign*m, 3)
                floor = t.numerator//t.denominator
                H = plus(base, (0,)*ell+(-floor,)*4)
                y = [v % q for v in recurrence(H)]
                rem = 3*(t-floor)
                assert rem in (1, 2)
                assert y == [q//2]+[0]*(len(y)-5)+[int(rem)]*4
                checks += 1
    return checks


def signed():
    checks = 0
    for ell in range(1, 10):
        for c in product((-1, 0, 1), repeat=ell):
            S = sum(v << j for j, v in enumerate(c))
            if not any(c):
                assert S == 0
                continue
            q = 2**ell
            assert 0 < abs(S) < q
            m = (q//2)//(S & -S)
            assert m*S % q == q//2
            checks += 1
    return checks


if __name__ == "__main__":
    cuts, terms = expansions()
    print(json.dumps({"partial_corrections": cuts, "ordered_terms": terms,
                      "fractional_corrections": combined(),
                      "signed_signals": signed()}, indent=2))
