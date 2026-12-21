"""Forward identities for Q167 on tiny public truth tables. No security tests."""

from fractions import Fraction
from itertools import product
import json

BITS = 3
Q = 1 << BITS
W = 2*BITS
GAMMA = [[(j // BITS == i) << (j % BITS) for j in range(W)] for i in range(2)]


def embed(x, k, row, err):
    return [[(err[j]-k*row[j]+x*GAMMA[0][j]) % Q for j in range(W)],
            [(row[j]+x*GAMMA[1][j]) % Q for j in range(W)]]


def mul(left, right):
    cols = [[(right[t//BITS][j] >> (t % BITS)) & 1 for t in range(W)]
            for j in range(W)]
    return [[sum(a*b for a, b in zip(row, col, strict=True)) % Q for col in cols]
            for row in left], cols


def inv(x):
    return [[(g-a) % Q for g, a in zip(z, w, strict=True)]
            for z, w in zip(GAMMA, x, strict=True)]


def apply_key(c, k):
    return [(u+k*v) % Q for u, v in zip(*c, strict=True)]


def test_products():
    seen = 0
    for k, x, y, a, b, delta in product(range(Q), range(2), range(2),
                                         range(W), range(W), (-1, 0, 1)):
        e = [delta*(j == a) for j in range(W)]
        f = [-delta*(j == b) for j in range(W)]
        left = embed(x, k, [(j+a) % Q for j in range(W)], e)
        right = embed(y, k, [(2*j+b) % Q for j in range(W)], f)
        out, cols = mul(left, right)
        expected = [(x*y*g + x*f[j] + delta*cols[j][a]) % Q
                    for j, g in enumerate(apply_key(GAMMA, k))]
        assert apply_key(out, k) == expected
        assert apply_key(inv(out), k) == [
            (g-z) % Q for g, z in zip(apply_key(GAMMA, k), expected, strict=True)]
        seen += 1
    return seen


def gate(table, x, y, k):
    # Disjoint cases of the four-entry multiplexer, combined by OR.
    zero = [0]*W
    out = embed(0, k, zero, zero)
    for idx, bit in enumerate(table):
        left = embed(int(x == idx//2), k, zero, zero)
        right = embed(int(y == idx % 2), k, zero, zero)
        choice = mul(left, right)[0]
        digit = embed(bit, k, [(j+3*idx) % Q for j in range(W)], zero)
        term = mul(choice, digit)[0]
        out = inv(mul(inv(out), inv(term))[0])
    return out


def test_equal():
    seen = 0
    for table in product(range(2), repeat=4):
        transposed = (table[0], table[2], table[1], table[3])
        for x, y, k in product(range(2), range(2), range(Q)):
            k2 = (k+3) % Q
            c = gate(table, x, y, k)
            d = gate(transposed, y, x, k2)
            assert apply_key(c, k)[BITS-1] == (Q//2)*table[2*x+y]
            pair = [row[BITS-1] for row in c+d]
            v = [-1, -k, 1, k2]
            assert sum(a*b for a, b in zip(pair, v, strict=True)) % Q == 0
            seen += 1
    return seen


if __name__ == "__main__":
    for h in range(7, 1025):
        t = h//7
        assert 6*t <= h-t < 6*t+7
        assert 28*t <= 5*(h-t)
    xi = Fraction(1, 8)
    chi = xi/4
    alpha = chi/(2+chi)
    assert 1-xi-Fraction(6, 7) == Fraction(1, 56)
    assert alpha/144 == Fraction(1, 9360)
    print(json.dumps({
        "forward_products_and_complements": test_products(),
        "truth_tables": 16,
        "swapped_input_pairs": test_equal(),
        "dimension_floor_checks": 1024-7+1,
        "conditional_saving": str(alpha/144),
    }, indent=2))
