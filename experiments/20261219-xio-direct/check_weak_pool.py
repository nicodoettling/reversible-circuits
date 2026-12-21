"""Finite arithmetic for Q161. All inputs are abstract bits or tables."""

import json
from itertools import product

from check_balanced_quotient import image, section


def check_signs(b, alphabet):
    # Enumerate signed rules on b iid symbols including asymmetric rules.
    atoms = list(product(range(alphabet), repeat=b))
    m = len(atoms)
    counts = [[sum(x == t for x in a) for a in atoms] for t in range(alphabet)]
    sharp = 0
    for code in range(1 << m):
        outputs = [2 * ((code >> i) & 1) - 1 for i in range(m)]
        total = sum(outputs)
        # Random-position conditional mean has denominator b*m.
        centered = [alphabet * sum(x * y for x, y in zip(outputs, row)) - b * total
                    for row in counts]
        assert sum(centered) == 0
        lhs = sum(d*d for d in centered)
        rhs = alphabet * b * (m*m - total*total)
        assert lhs <= rhs
        sharp += lhs == rhs and rhs != 0
    return 1 << m, sharp


def translate(vector, p):
    return sum(((vector >> i) & 1) << (i ^ p) for i in range(2))


def check_votes():
    # Aggregate B=2, with one column on each block and two addresses.
    # G is the first table with its D correction; V = G + U0.
    count = 0
    for left, right, d, z in product(range(4), range(4), range(4), range(2)):
        u = left ^ right ^ (d*z)
        for v, extra0, extra1, d2, z2, shift in product(
                range(4), range(4), range(4), range(4), range(2), range(2)):
            g = left ^ (v & 1)*d
            u0 = v ^ g
            extra_u = extra0 ^ extra1 ^ d2*z2
            pooled = translate(u ^ extra_u, shift)
            a = translate(extra0, shift)
            given = translate(g, shift) ^ a
            for pos in (0, 1):
                cols = [translate(d, shift), translate(d2, shift)]
                if pos:
                    cols.reverse()
                cols.append(pooled)
                split = section(cols)
                y, c = split(given)
                assert split(translate(left ^ extra0, shift))[0] == y
                assert split(translate(right ^ extra1, shift))[0] == y
                for err in (0, 1, 2, 3):
                    prediction = y ^ err
                    out = translate(prediction ^ image(cols, c) ^ a, shift) ^ u0
                    assert out ^ v == translate(err, shift)
                    count += 1
    return count


def compose(left, right):
    return tuple(left[i] for i in right)


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def cycle5(p):
    seen = {0}
    i = 0
    for _ in range(5):
        i = p[i]
        seen.add(i)
    return i == 0 and len(seen) == 5


def check_and():
    one = tuple(range(5))
    a = (1, 2, 3, 4, 0)
    b = (1, 3, 0, 4, 2)
    assert cycle5(a) and cycle5(b)
    for x, y in product((False, True), repeat=2):
        u, v = (a if x else one), (b if y else one)
        c = compose(compose(u, v), compose(inverse(u), inverse(v)))
        assert (cycle5(c) if x and y else c == one)
    return c


if __name__ == "__main__":
    print(json.dumps({
        "and_commutator_images": check_and(),
        "vote_identities": check_votes(),
        "rules_and_nonconstant_equalities": {
            f"{b}_blocks_{k}_symbols": check_signs(b, k)
            for b, k in ((1, 2), (2, 3), (2, 4), (3, 2), (4, 2))
        },
    }, indent=2))
