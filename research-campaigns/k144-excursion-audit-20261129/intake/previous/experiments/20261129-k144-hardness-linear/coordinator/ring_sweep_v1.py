"""Emit literal K144 shears with polynomial-in-B coefficients by a linear sweep."""
from itertools import product


SYMBOLS = tuple((h, i, j, c) for h, i, j, c in
                product(range(6), range(3), range(3), "IABG") if i != j)
INDEX = {symbol: index for index, symbol in enumerate(SYMBOLS)}


def laurent_bits(poly):
    """Bits for f(z+z^-1) at offsets exponent + deg(f)."""
    if poly < 0:
        raise ValueError("binary coefficient mask must be nonnegative")
    n = poly.bit_length() - 1
    if n < 0:
        return 0
    result = 0
    power = 1 << n
    for j in range(n + 1):
        if (poly >> j) & 1:
            result ^= power
        if j < n:
            power = (power << 1) ^ (power >> 1)
    return result


def sweep(axis, target, source, poly):
    """Return only original M1 indices; bit j of poly is the X^j coefficient."""
    if not 0 <= axis < 6 or {target, source} not in ({0,1}, {0,2}, {1,2}):
        raise ValueError("invalid axis or root")
    bits = laurent_bits(poly)
    if not bits:
        return ()
    n = poly.bit_length() - 1
    other = 3-target-source
    positive = (INDEX[axis,target,other,"B"], INDEX[axis,other,target,"I"])
    negative = positive[::-1]
    add = INDEX[axis,target,source,"I"]
    # Tour exponents -n,...,n; start and finish at zero.
    word = list(negative * n)
    for pos in range(2*n + 1):
        if (bits >> pos) & 1:
            word.append(add)
        if pos < 2*n:
            word.extend(positive)
    word.extend(negative * n)
    return tuple(word)


def ring_identity(s, getbits):
    """Linear schedule example: two polynomials differing by X^s+1."""
    if s < 15:
        raise ValueError("M1 requires s >= 15")
    mask = getbits(s)
    if not 0 <= mask < (1 << s):
        raise ValueError("getbits(s) must return an s-bit rank")
    left = sweep(0, 0, 2, mask)
    right = sweep(0, 0, 2, mask ^ (1 << s) ^ 1)
    word = left + right
    # Each sweep is an involutive shear; the composite is the identity.
    if len(word) % 2:
        x = INDEX[0,0,1,"I"]
        y = INDEX[0,1,2,"I"]
        z = INDEX[0,0,2,"I"]
        word += (x,y,x,y,z)
    remaining = 36*s - len(word)
    assert remaining >= 0 and remaining % 2 == 0
    return word + (INDEX[0,0,1,"I"],) * remaining
