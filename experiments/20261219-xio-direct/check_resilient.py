"""Small Q15 identities over GF(8); not an instantiation of any primitive."""

from itertools import combinations, product
import json

from check_vanishing import mul, poly


POINTS = tuple(range(1, 8))
INV = {x: next(y for y in POINTS if mul(x, y) == 1) for x in POINTS}


def multiply_linear(coeffs, a):
    result = [0] * (len(coeffs) + 1)
    for i, c in enumerate(coeffs):
        result[i] ^= mul(c, a)
        result[i+1] ^= c
    return tuple(result)


def mask_fibers():
    cases = 0
    for degree, t in ((2, 1), (3, 1), (3, 2)):
        for subset in combinations(POINTS, t):
            images = set()
            for r in product(range(8), repeat=degree-t):
                coeffs = (0, *r)
                for a in subset:
                    coeffs = multiply_linear(coeffs, a)
                images.add(coeffs)
            target = {c for c in product(range(8), repeat=degree+1)
                      if not c[0] and all(poly(c, a) == 0 for a in subset)}
            assert len(images) == 8**(degree-t)
            assert target == images
            cases += 1
    return cases


def weights(subset, x):
    result = []
    for i in subset:
        weight = 1
        for j in subset:
            if i != j:
                weight = mul(weight, mul(x ^ j, INV[i ^ j]))
        result.append(weight)
    return tuple(result)


def recover(received, degree, errors):
    output = set()
    for subset in combinations(POINTS, degree+1):
        values = []
        for x in (0, *POINTS):
            y = 0
            for i, c in zip(subset, weights(subset, x)):
                y ^= mul(c, received[i-1])
            values.append(y)
        if sum(x != y for x, y in zip(values[1:], received)) <= errors:
            output.add(values[0])
    assert len(output) <= 1
    return output


def decode():
    checked = 0
    # Test every nonzero error value on every set of <=e locations on zero.
    # Adding a codeword translates each interpolant by the same polynomial.
    for degree, errors in ((2, 2), (3, 1)):
        for k in range(errors+1):
            for locs in combinations(range(len(POINTS)), k):
                for vals in product(POINTS, repeat=k):
                    rec = [0]*len(POINTS)
                    for i, x in zip(locs, vals):
                        rec[i] = x
                    assert recover(rec, degree, errors) == {0}
                    checked += 1
        for coeffs in [(1, 5, 6), (0, 7, 3), (1, 6, 3, 1)[:degree+1]]:
            rec = [poly(coeffs, x) for x in POINTS]
            for i in range(errors):
                rec[i] ^= 6
            assert recover(rec, degree, errors) == {coeffs[0]}
            checked += 1
    # Degree 2, three errors can put the word nearer a different codeword.
    coeffs = multiply_linear(multiply_linear((1,), 1), 2)
    word = [poly(coeffs, x) for x in POINTS]
    assert sum(x != 0 for x in word) == 5
    boundary = word[:5] + [0, 0]
    assert sum(x != 0 for x in boundary) == 3
    assert recover(boundary, 2, 2) == {coeffs[0]} and coeffs[0] != 0
    return checked


if __name__ == "__main__":
    print(json.dumps({"mask_subspaces": mask_fibers(), "corrected": decode(),
                      "outside_radius": 1}, indent=2))
