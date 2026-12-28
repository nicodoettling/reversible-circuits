"""Exact functional checks on intentionally transparent group presentations."""
from collections import Counter
import json
from itertools import product


def emit(kind, **fields):
    print(json.dumps({"check": kind, **fields}, sort_keys=True))


def rot(x, width, bit=0):
    return ((x << 1) & ((1 << width) - 1)) ^ (x >> (width - 1)) ^ bit


def split(x, m):
    mask = (1 << m) - 1
    a, b, c = x >> (2*m), (x >> m) & mask, x & mask
    return ((a ^ b) << m) | (a ^ c), a ^ b ^ c


def join(z, w, m):
    h, low = z >> m, z & ((1 << m)-1)
    return ((h ^ low ^ w) << (2*m)) | ((low ^ w) << m) | (h ^ w)


def mul_x(z, m):
    k = 2*m
    return (z << 1) ^ (((1 << k) | (1 << m) | 1) if z >> (k-1) else 0)


def rank(rows):
    basis = {}
    for value in rows:
        while value:
            i = value.bit_length()
            if i not in basis:
                basis[i] = value
                break
            value ^= basis[i]
    return len(basis)


def through(x, func, steps):
    for _ in range(steps):
        x = func(x)
    return x


def parity(x):
    return x.bit_count() & 1


def check_basis(m):
    s, k = 3*m, 2*m
    alpha = lambda v: mul_x(v, m)
    assert through(1, alpha, s) == 1 and through(1, alpha, m) != 1
    assert pow(2, k, s) == 1 and pow(2, k//2, s) != 1
    if k % 3 == 0:
        assert pow(2, k//3, s) != 1
    for x in [0] + [1 << i for i in range(s)]:
        z, w = split(x, m)
        assert join(z, w, m) == x
        for bit in (0, 1):
            assert split(rot(x, s, bit), m) == (alpha(z) ^ bit, rot(w, m, bit))
    emit("basis", s=s, k=k, tested_inputs=s+1, choices=2)


class Example:
    """An explicit change of names for correctness tests. The inverse is easy."""
    def __init__(self, m):
        self.m = m
        self.k = 2*m
        self.s = 3*m
        self.q = 1 << self.k
        self.mask = (1 << m) - 1

    def name(self, z):
        return (5*z + 3) % self.q

    def read(self, y):
        return ((y-3) * pow(5, -1, self.q)) % self.q

    def op(self, y, t):
        return self.name(self.read(y) ^ self.read(t))

    def D(self, y):
        return self.name(mul_x(self.read(y), self.m))

    def U(self, y):
        return self.op(y, self.name(1))

    def T(self, y, t):
        for i in range(self.k):
            if (t >> i) & 1:
                y = through(self.U(through(y, self.D, self.s-i)), self.D, i)
        return y

    def P(self, x):
        z, w = split(x, self.m)
        return (self.name(z) << self.m) | w

    def inverse(self, value):
        return join(self.read(value >> self.m), value & self.mask, self.m)

    def A(self, value, bit):
        w = value & self.mask
        out = self.D(value >> self.m)
        if bit:
            out = self.U(out)
        return (out << self.m) | rot(w, self.m, bit)


def check_group(e):
    m, q, k = e.m, e.q, e.k
    words = range(q)
    for a, b in product(words, repeat=2):
        assert e.op(e.name(a), e.name(b)) == e.name(a ^ b)
        assert e.D(e.op(a, b)) == e.op(e.D(a), e.D(b))
        assert e.T(e.name(a), b) == e.name(a ^ b)
    for g in range(1, q):
        names = [through(e.name(g), e.D, i) for i in range(k)]
        assert rank(e.read(y) for y in names) == k
        assert through(e.name(g), e.D, e.s) == e.name(g)
        assert through(e.name(g), e.D, m) != e.name(g)
    for mask in range(1, q):
        # Rows indexed by i, columns indexed by j.
        rows = [sum(parity(mask & e.read(through(e.name(1 << j), e.D, i))) << j
                    for j in range(k)) for i in range(k)]
        assert rank(rows) == k
        # Independently evaluate on the full domain.
        codes = set()
        for z in words:
            code = sum(parity(mask & e.read(through(e.name(z), e.D, i))) << i
                       for i in range(k))
            assert code == sum(parity(z & row) << i for i, row in enumerate(rows))
            codes.add(code)
        assert len(codes) == q
    emit("group", s=e.s, products=q*q, nonzero_bases=q-1, nonzero_characters=q-1,
         character_inputs=q*(q-1))


def check_walk(e):
    s, m = e.s, e.m
    size = 1 << s
    assert {e.P(x) for x in range(size)} == set(range(size))
    supports = set()
    for x in range(size):
        y = e.P(x)
        assert e.inverse(y) == x
        assert (x & 1) == (((e.read(y >> m) >> m) ^ y) & 1)
        for bit in (0, 1):
            assert e.A(y, bit) == e.P(rot(x, s, bit))
        assert through(e.A(y, 1), lambda a: e.A(a, 0), s-1) == e.P(x ^ (1 << (s-1)))
        endpoints = [y]
        for j in range(s):
            if j == s-1:
                supports.add(frozenset(endpoints))
            endpoints = [e.A(v, choice) for v in endpoints for choice in (0, 1)]
        assert endpoints == [e.P(x ^ w) for w in range(size)]
    assert len(supports) == 2 and not set.intersection(*map(set, supports))
    assert all(len(support) == size//2 for support in supports)
    emit("walk", s=s, names=size, move_entries=2*size, paths=size*size,
         rank_one_step_before=len(supports), paths_per_target=1)


def check_reduction(e):
    # The simulation sees h and translations. The explicit witness is test data.
    m, q = e.m, e.q
    size = 1 << e.s
    for h in range(q):
        counts = Counter()
        for t in range(q):
            shifted = e.T(h, t)
            for w in range(1 << m):
                challenge = (shifted << m) | w
                counts[challenge] += 1
                word = e.inverse(challenge)
                z, _ = split(word, m)
                assert e.name(z ^ t) == h
        assert len(counts) == size and max(counts.values()) == 1
    emit("randomization", s=e.s, keys=q, challenges_per_key=size,
         checked_equalities=q*size, uniform_for_every_key=True)


def check_lanes(e, r):
    # Extract the lanes by positions in the input, most significant bit first.
    s = r * e.s

    def encoded_lanes(x):
        return [e.P(sum(((x >> (s-1-i-r*j)) & 1) << (e.s-1-j)
                        for j in range(e.s))) for i in range(r)]

    for x in range(1 << s):
        lanes = encoded_lanes(x)
        for bit in (0, 1):
            assert encoded_lanes(rot(x, s, bit)) == lanes[1:] + [e.A(lanes[0], bit)]
    emit("lanes", s=s, lane_length=e.s, lanes=r, inputs=1 << s)


def check_minimal_axis():
    # A finite map has deterministic updates iff equal inputs to each
    # induced map have equal outputs.
    q = 4
    counts = Counter()
    for f in product(range(q), repeat=q):
        if all(f[x] != f[y] or (f[x^1] == f[y^1] and f[mul_x(x, 1)] == f[mul_x(y, 1)])
               for x, y in product(range(q), repeat=2)):
            counts[len(set(f))] += 1
            assert (f[0] == f[1]) == (len(set(f)) == 1)
    assert counts == {1: 4, 4: 24}
    emit("dichotomy", k=2, all_functions=q**q,
         admissible_constant=counts[1], admissible_bijective=counts[4])


def check_triples(e):
    q = e.q
    words = range(q)
    if q <= 4:
        sets = {frozenset(x for x in words if (mask >> x) & 1)
                for mask in range(1 << q)}
    else:
        sets = {frozenset(range(i)) for i in range(q+1)}
        for mask in range(1, q):
            for bit in (0, 1):
                sets.add(frozenset(x for x in words if parity(mask & e.read(x)) == bit))
                sets.add(frozenset(x for x in words if parity(mask & x) == bit))
    counts = Counter()
    for chosen in sets:
        n = len(chosen)
        triples = sum(e.op(x, y) in chosen for x in chosen for y in chosen)
        spectrum = [sum((-1)**parity(mask & e.read(x)) for x in chosen)
                    for mask in range(1, q)]
        difference = triples*q - n**3
        assert sum(t**3 for t in spectrum) == difference
        assert sum(t**2 for t in spectrum) == n*(q-n)
        assert abs(difference) <= max(map(abs, spectrum))*n*(q-n)
        if triples == 0:
            counts[n] += 1
            assert 2*n <= q
    assert counts[q//2] == q-1
    emit("product_triples", k=e.k, sets=len(sets), exhaustive=q <= 4,
         product_free_by_size=dict(sorted(counts.items())))


if __name__ == "__main__":
    check_minimal_axis()
    for j in range(7):
        check_basis(3**j)
    for m in (1, 3):
        case = Example(m)
        check_group(case)
        check_triples(case)
        check_walk(case)
        check_reduction(case)
    for r in (2, 3, 4):
        check_lanes(Example(1), r)
