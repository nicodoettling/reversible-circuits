"""O1, strict one-way statistical control for C1 at polynomial lengths.

sample(k, take, length=None) yields complete symbols. take(width) supplies
that many fresh fair bits, as an unsigned integer. The tape and previous
output are inaccessible. No retry. Public length defaults to p ceil(n^2/p).
"""

from dataclasses import dataclass

from c1_law_v1 import Model, tag


@dataclass
class _Data:
    """Running endpoint (U, X, B, center) outside the clock factor."""
    u: list
    x: list
    b: list
    y: int = 0

    @classmethod
    def zero(cls, m):
        return cls([0]*(m.a*m.k), [0]*m.a, [0]*m.a)

    def displacement(self, kind, j):
        if kind == "A":
            return self.u[j]
        if kind == "X":
            return self.x[j]
        if kind == "B":
            return self.b[j]
        raise ValueError("use a noncentral class")

    def include(self, m, i, c):
        kind, j, sign = tag(m, i)
        v = sign*c
        if kind == "A":
            self.u[j] = (self.u[j] + v) % m.q
        elif kind == "X":
            self.x[j] = (self.x[j] + v) % m.q
            self.y = (self.y + self.b[j]*v) % m.q
        elif kind == "B":
            self.b[j] = (self.b[j] + v) % m.q
        else:
            self.y = (self.y + v) % m.q


@dataclass(frozen=True)
class _Summary:
    length: int
    last_a: tuple
    fixed: dict
    other: dict


def _summarize(m, turns, target, digit, cap):
    """First tail draw. Return None if the empirical summary is unusable."""
    last = [None]*(m.a*m.k)
    remaining = list(target)
    other = {}
    seen = set()
    overflow = False
    for pos in range(turns*m.p):
        j = pos % m.p
        i = digit() if pos < (turns-1)*m.p else remaining[j]
        remaining[j] = (remaining[j] - i) % m.p
        kind, coord, _ = tag(m, i)
        if kind == "A":
            last[coord] = (pos, i)
        elif len(other) < cap:
            other[pos] = i
            seen.add((kind, coord))
        else:
            overflow = True
    if overflow or len(seen) != 2*m.a+1 or None in last:
        return None
    fixed = dict(other)
    fixed.update(last)
    return _Summary(turns*m.p, tuple(pos for pos, _ in last), fixed, other)


def _allowed(m, summary, pos):
    """Ascending permitted indices at an unrecorded A occurrence."""
    for i in range(2*m.a*m.k):
        if summary.last_a[i % (m.a*m.k)] > pos:
            yield i


def _moduli(bits):
    """Coprime prime powers, enough for exact integers up to 2**bits."""
    bound = 4*(bits + 1)
    product = 1
    for prime in range(2, bound+1):
        if any(prime % d == 0 for d in range(2, prime)):
            continue
        power = prime
        while power*prime <= bound:
            power *= prime
        yield power
        product *= power
        if product > (1 << bits):
            return
    raise AssertionError("lcm bound failed")


def _ways(m, summary, moduli, start, target):
    """Exact suffix count in one residue column. Reconstruct one scalar."""
    unknown = []
    for pos in range(start, summary.length, m.p):
        if pos in summary.fixed:
            target -= summary.fixed[pos]
        else:
            unknown.append(pos)
    target %= m.p
    if not unknown:
        return int(target == 0)
    if len(unknown) == 1:
        return int(target in _allowed(m, summary, unknown[0]))
    value, product = 0, 1
    for modulus in moduli:
        current = [1] + [0]*(m.p-1)
        for pos in unknown:
            new = [0]*m.p
            for i in _allowed(m, summary, pos):
                for residue, mass in enumerate(current):
                    if mass:
                        final = (residue + i) % m.p
                        new[final] = (new[final] + mass) % modulus
            current = new
        # The next CRT digit is unique since product is a unit mod modulus.
        wanted = current[target]
        for digit in range(modulus):
            if (value + product*digit) % modulus == wanted:
                value += product*digit
                product *= modulus
                break
        else:
            raise AssertionError("inconsistent CRT digits")
    return value


def _choose(m, summary, moduli, pos, need, rank_bits, take):
    """One conditional transition, biased by at most the dyadic rank grid."""
    total = _ways(m, summary, moduli, pos, need)
    if total < 1:
        raise AssertionError("dead column")
    rank = (total*take(rank_bits)) >> rank_bits
    for i in _allowed(m, summary, pos):
        count = _ways(m, summary, moduli, pos+m.p, need-i)
        if rank < count:
            return i
        rank -= count
    raise AssertionError("rank outside column")


def _other_values(m, summary, data, take):
    """Solve non-A tail coefficients against the true prefix endpoint."""
    last = {}
    for pos, i in summary.other.items():
        last[tag(m, i)[:2]] = pos
    values = {}
    for pos, i in summary.other.items():
        kind, j, sign = tag(m, i)
        if pos != last[kind, j]:
            c = take(m.w)
        elif kind == "Y":
            c = 0
        else:
            c = (-sign*data.displacement(kind, j)) % m.q
        values[pos] = c
        data.include(m, i, c)
    values[last["Y", 0]] = data.y
    data.y = 0
    return values


def _fallback(m, turns, target, data):
    """Undo an arbitrary prefix in at least two tail rows."""
    if turns < 2:
        raise AssertionError("first-period schedule already has full coverage")
    for i in range(m.p):
        kind, j, sign = tag(m, i)
        if kind == "Y":
            c = data.y
        elif sign > 0:
            c = (-data.displacement(kind, j)) % m.q
        else:
            c = 0
        yield i, c
    for _ in range((turns-2)*m.p):
        yield 0, 0
    for j in range(m.p):
        yield (target[j]-j) % m.p, 0


def _stream(m, r, take):
    if r == 0:
        return
    L = r*m.p
    turns = min(r, 1+m.k.bit_length()**2)
    u = (m.p-1).bit_length()
    b = turns*u
    precision = m.k + L.bit_length() + 8

    def digit():
        return take(u+precision) % m.p

    J = digit()
    target = [(J + r*j) % m.p for j in range(m.p)]
    data = _Data.zero(m)
    for pos in range((r-turns)*m.p):
        i, c = digit(), take(m.w)
        j = pos % m.p
        target[j] = (target[j] - i) % m.p
        data.include(m, i, c)
        yield i, c

    summary = _summarize(m, turns, target, digit, 4*m.p)
    if summary is None:
        yield from _fallback(m, turns, target, data)
        return

    coefficients = _other_values(m, summary, data, take)
    moduli = tuple(_moduli(b))
    for pos in range(turns*m.p):
        j = pos % m.p
        if pos in summary.fixed:
            i = summary.fixed[pos]
            if pos in summary.other:
                c = coefficients[pos]
            else:
                _, coord, sign = tag(m, i)
                c = (-sign*data.u[coord]) % m.q
        else:
            i = _choose(m, summary, moduli, pos, target[j], b+precision, take)
            c = take(m.w)
        if pos not in summary.other:
            data.include(m, i, c)
        target[j] = (target[j] - i) % m.p
        yield i, c


def sample(k, take, *, length=None):
    """Uniform strict bit algorithm with one-way coins and append-only output."""
    m = Model.at(k)
    if length is None:
        length = m.L
    if type(length) is not int or length < 0 or length % m.p:
        raise ValueError("use a nonnegative multiple of p")
    return _stream(m, length//m.p, take)
