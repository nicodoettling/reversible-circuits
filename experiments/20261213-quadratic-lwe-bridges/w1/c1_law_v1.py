"""Unchanged C1, many periods. Literal order, rightmost gate acts first.

sample is the strict statistical reference. Supply bits(w) returning an
unsigned w-bit integer from fresh fair bits. Only the integer parameters and
output word are public. Model.at(k) gives production parameters. Independent
a and power-of-two q can also be supplied to Model for finite checks.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Model:
    k: int
    a: int
    q: int

    def __post_init__(self):
        if any(type(x) is not int or x < 1 for x in (self.k, self.a, self.q)):
            raise ValueError("positive integers required")
        if self.q < 2 or self.q & (self.q - 1):
            raise ValueError("q must be a power of two greater than one")

    @classmethod
    def at(cls, k):
        if type(k) is not int or k < 1:
            raise ValueError("k must be a positive integer")
        return cls(k, k*k, 1 << (4*k.bit_length()))

    @property
    def p(self):
        return 2*self.a*self.k + 4*self.a + 1

    @property
    def M(self):
        return self.a*self.k + 2*self.a + 1

    @property
    def w(self):
        return (self.q - 1).bit_length()

    @property
    def N(self):
        return self.p**self.p * self.q**(self.a*self.k + self.a + 1)

    @property
    def n(self):
        return (self.N - 1).bit_length()

    @property
    def L(self):
        return self.p * ((self.n**2 + self.p - 1)//self.p)


def tag(m, i):
    """Return family, local zero-based index, and sign of the data update."""
    if not 0 <= i < m.p:
        raise ValueError("invalid index")
    width = m.a*m.k
    if i < 2*width:
        return "A", i % width, 1 if i < width else -1
    block, j = divmod(i - 2*width, m.a)
    return ("B", "X", "B", "X", "Y")[block], j, 1 if block < 2 else -1


def act(m, gate, point, inverse=False):
    """One literal point action, including invalid packed clock labels."""
    i, c = gate
    kind, j, sign = tag(m, i)
    if not 0 <= c < m.q:
        raise ValueError("invalid coefficient")
    t, u, z, v = point
    if any(not 0 <= value < m.p for value in t):
        return point
    t, u, z = list(t), list(u), list(z)
    if inverse:
        t[0] = (t[0] - i) % m.p
        t[1] = (t[1] + i + 1) % m.p
        t = t[1:] + t[:1]
        sign = -sign
    else:
        t = t[-1:] + t[:-1]
        t[0] = (t[0] + i) % m.p
        t[1] = (t[1] - i - 1) % m.p
    value = sign*c
    if kind == "A":
        u[j] = (u[j] + value) % m.q
    elif kind == "X":
        z[j] = (z[j] + value) % m.q
    elif kind == "B":
        v = (v + value*z[j]) % m.q
    else:
        v = (v + value) % m.q
    return tuple(t), tuple(u), tuple(z), v


def endpoint(m, word):
    """Return (clock exponent, displacement, A, X, B, center)."""
    t, u = [0]*m.p, [0]*(m.a*m.k)
    x, b = [0]*m.a, [0]*m.a
    power = center = 0
    for i, c in word:
        kind, j, sign = tag(m, i)
        if not 0 <= c < m.q:
            raise ValueError("invalid coefficient")
        t[power] = (t[power] + i) % m.p
        power = (power + 1) % m.p
        t[power] = (t[power] - i - 1) % m.p
        value = sign*c
        if kind == "A":
            u[j] = (u[j] + value) % m.q
        elif kind == "B":
            b[j] = (b[j] + value) % m.q
        elif kind == "X":
            center = (center + b[j]*value) % m.q
            x[j] = (x[j] + value) % m.q
        else:
            center = (center + value) % m.q
    return power, tuple(t), tuple(u), tuple(x), tuple(b), center


def finish_row(m, r, J, sums):
    """Complete any nonempty clock schedule given the first r-1 column sums."""
    if type(r) is not int or r < 1 or len(sums) != m.p:
        raise ValueError("need positive r and p sums")
    return tuple((J + r*j - sums[j]) % m.p for j in range(m.p))


def complete(m, r, J, free):
    if len(free) != (r - 1)*m.p:
        raise ValueError("wrong number of free positions")
    sums = [0]*m.p
    for pos, index in enumerate(free):
        sums[pos % m.p] += index
    return tuple(free) + finish_row(m, r, J, sums)


def clock_ok(m, indices):
    """Check all columns directly. Includes r=0 and validates indices."""
    r, rem = divmod(len(indices), m.p)
    if rem:
        return False
    sums = [0]*m.p
    for pos, i in enumerate(indices):
        if not 0 <= i < m.p:
            return False
        sums[pos % m.p] += i
    return all((sums[j] - sums[j-1] - r) % m.p == 0 for j in range(m.p))


def schedule(m, r, bits, cap=None):
    """One capped schedule draw. Return None if any digit exhausts."""
    if type(r) is not int or r < 0:
        raise ValueError("use a nonnegative number of turns")
    if r == 0:
        return ()
    if cap is None:
        cap = m.k
    if type(cap) is not int or cap < 0:
        raise ValueError("use a nonnegative digit cap")
    width = (m.p - 1).bit_length()
    digits = []
    for _ in range(1 + (r-1)*m.p):
        for _ in range(cap):
            value = bits(width)
            if value < m.p:
                digits.append(value)
                break
        else:
            return None
    return complete(m, r, digits[0], digits[1:])


def fallback(m, r):
    if type(r) is not int or r < 0:
        raise ValueError("use a nonnegative number of turns")
    return tuple((i, 0) for i in range(m.p))*r


def classes(m, indices):
    return {tag(m, i)[:2] for i in indices}


def rank(m, indices):
    """Bilinear dimension after linear closure on each X and B class."""
    tracks = [[] for _ in range(m.a)]
    for index in indices:
        kind, j, _ = tag(m, index)
        if kind in ("B", "X"):
            tracks[j].append(kind)
    result = 0
    for track in tracks:
        runs = sum(value == "B" and track[h-1] == "X"
                   for h, value in enumerate(track))
        result += max(0, runs - 1)
    return result


def weight(m, indices):
    """Exact number of full identity coefficient completions."""
    if not clock_ok(m, indices):
        return 0
    present = classes(m, indices)
    free = len(indices) - len(present)
    if ("Y", 0) in present:
        return m.q**free
    dim = rank(m, indices)
    # After closure there are 2*dim independent dot-product coordinates.
    if dim == 0:
        return m.q**free
    total = m.q**free
    for i in range(1, m.w + 1):
        total += (1 << (i-1)) * (m.q**free >> (i*dim))
    return total // m.q


def fill(m, indices, values):
    """Close each present class with its last occurrence.

    Supply raw literal values for every nonpivot in position order.
    If no Y occurs, this closes only the linear coordinates.
    """
    labels = [tag(m, i) for i in indices]
    last = {label[:2]: pos for pos, label in enumerate(labels)}
    sums = dict.fromkeys(last, 0)
    values = iter(values)
    coeffs = []
    for pos, (kind, j, sign) in enumerate(labels):
        key = (kind, j)
        if pos != last[key]:
            c = next(values)
            if not 0 <= c < m.q:
                raise ValueError("invalid coefficient")
        elif kind == "Y":
            c = 0
        else:
            c = (-sign*sums[key]) % m.q
        sums[key] = (sums[key] + sign*c) % m.q
        coeffs.append(c)
    if ("Y", 0) in last:
        # Y subtracts the literal coefficient from the center.
        pivot = last["Y", 0]
        coeffs[pivot] = endpoint(m, zip(indices, coeffs, strict=True))[-1]
    return tuple(zip(indices, coeffs, strict=True))


def word_from_free(m, indices, values):
    """Decode a clock schedule with full class coverage to a return."""
    if not clock_ok(m, indices) or len(classes(m, indices)) != m.M:
        raise ValueError("need a clock schedule with full class coverage")
    return fill(m, indices, values)


def statistical(m, r, bits, cap=None):
    indices = schedule(m, r, bits, cap)
    if indices is None or len(classes(m, indices)) != m.M:
        return fallback(m, r)
    return word_from_free(m, indices, (bits(m.w) for _ in range(len(indices) - m.M)))


def sample(k, bits, L=None):
    """Production strict statistical reference, all feasible nonnegative L."""
    m = Model.at(k)
    if L is None:
        L = m.L
    if type(L) is not int or L < 0 or L % m.p:
        raise ValueError("length must be a nonnegative multiple of p")
    return statistical(m, L//m.p, bits)
