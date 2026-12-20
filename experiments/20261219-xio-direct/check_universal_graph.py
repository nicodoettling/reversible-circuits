"""Small deterministic checks of Q121 chart selection and parity identities."""

from collections import Counter
from fractions import Fraction
from itertools import product
from functools import reduce
from operator import xor
import json


def mul(x, y, modulus):
    n = modulus.bit_length()-1
    v = 0
    while y:
        if y & 1:
            v ^= x
        y >>= 1
        x <<= 1
        if x >> n:
            x ^= modulus
    return v


def linear(x, seed, modulus):
    y = 0
    for v in seed:
        y ^= mul(v, x, modulus)
        x = mul(x, x, modulus)
    return y


stats = Counter()
for size, mod in ((8, 11), (16, 19)):
    counts = Counter()
    triples = set()
    for seed in product(range(size), repeat=3):
        images = [linear(x, seed, mod) for x in range(size)]
        counts[images.count(0)-1] += 1
        triples.add(tuple(images[i] for i in (3, 5, 2)))
    assert len(triples) == size**3
    total = sum(counts.values())
    m1, m2, m3 = (sum(Fraction(c, total)*v for c, v in terms)
                  for terms in ([(c, v) for v, c in counts.items()],
                                [(c, v*(v-1)) for v, c in counts.items()],
                                [(c, v*(v-1)*(v-2)) for v, c in counts.items()]))
    assert m1 == Fraction(size-1, size)
    assert m2 == Fraction((size-1)*(size-2), size**2) >= Fraction(1, 2)
    assert m3 <= 2 and counts[0]*16 >= total
    stats["linearized_maps"] += total
    stats["invertible"] += counts[0]

n, m, w, k = 10, 9, 4, 2
size = 1 << n
modulus = (1 << n) + 9
seeds = ((5, 0, 0, 83), (0, 37, 0, 522))


def bits(x, length):
    return tuple((x >> i) & 1 for i in range(length))


def unpermuted(x, side):
    seed = seeds[side]
    return bits(linear(x, seed[:-1], modulus) ^ seed[-1], n)


def chart(x, side):
    y = unpermuted(x, side)
    return y if side else y[w:m]+y[:w]+y[m:]


def permute(x):
    for j in range(20):
        x ^= (((x >> (j % n)) & (x >> ((j+1) % n))) & 1) << ((j+3) % n)
        x ^= 1 << ((j+6) % n)
    return x


def index(block, toeplitz):
    return tuple(block[j] ^ (block[k] & toeplitz[j+1]) ^
                 (block[k+1] & toeplitz[j]) for j in range(k))


matrices = list(product((0, 1), repeat=3))
for v in product((0, 1), repeat=w):
    if any(v[k:]):
        assert set(Counter(index(v, t) for t in matrices).values()) == {2}
        stats["toeplitz_differences"] += 1

data = []
for x in range(size):
    y = permute(x)
    data.append((x, y, chart(x, 0), chart(y, 1)))
for col in zip(*data):
    assert len(set(col)) == size

# Pack 4-bit labels using GF(32); evaluate the univariate basis
# at all field elements, including non-labels.
field = 32
fmod = 37
multiply = [[mul(i, j, fmod) for j in range(field)] for i in range(field)]
inverse = [0]+[row.index(1) for row in multiply[1:]]
decoded = []
for value in range(field):
    row = [0]*4
    for label in range(16):
        basis = 1
        for other in range(16):
            if label != other:
                basis = multiply[basis][multiply[value ^ other][inverse[label ^ other]]]
        for j in range(4):
            if (label >> j) & 1:
                row[j] ^= basis
    if value < 16:
        assert tuple(row) == bits(value, 4)
    decoded.append(row)

for side in range(2):
    # Evaluate formal charts on basis seeds, independently of chart().
    seed = tuple(bit for coeff in seeds[side] for bit in bits(coeff, n))
    labels = [sum(b << j for j, b in enumerate(seed[i:i+4]))
              for i in range(0, len(seed), 4)]
    for x in range(0, size, 47):
        coeffs = []
        for j in range(len(seed)):
            p = [0]*4
            p[j//n] = 1 << (j % n)
            coeffs.append(bits(linear(x, p[:-1], modulus) ^ p[-1], n))
        for value in (0, 1, 11, 24):
            coordinates = [v for u in labels for v in decoded[u ^ value]]
            result = [reduce(xor, (v for v, b in zip(coordinates, col) if b), 0)
                      for col in zip(*coeffs)]
            if not value:
                assert tuple(result) == unpermuted(x, side)
            factor = 1
            for j, b in enumerate(result):
                p0, p1 = decoded[j ^ value][:2]
                factor = multiply[factor][p0 ^ multiply[p0 ^ p1][b]]
            for a, b in product((1, 3, 13, 30), repeat=2):
                assert multiply[multiply[a][b]][factor] == multiply[a][multiply[b][factor]]
                stats["scale_checks"] += 1

for left, right in [(0, m), (m, 0)]+[(j, m-1-j) for j in range(m)]:
    side = int(left >= right)
    z = left+right
    start = 0 if side else z-w
    keep = [j for j in range(z) if not start <= j < start+k]
    direct = Counter()
    records = []
    for x, y, a, b in data:
        h = b[:left]+a[m-right:m]
        assert h[start:start+w] == unpermuted(y if side else x, side)[:w]
        direct[h] += int((x & 1) == 1 and (y & 4) == 0 and a[-1] == b[-1] == 1)
        src = (y, x) if side else (x, y)
        raw = bits(src[0], n)+bits(src[1], n)
        images = (b+a) if side else (a+b)
        records.append((raw+images, unpermuted(src[0], side)[:w]))

    def pos(which, bit):
        return 2*n+(which ^ side)*n+bit

    address = [pos(1, j) for j in range(left)]+[
               pos(0, j) for j in range(m-right, m)]
    literals = [(n*side, 1), (n*(1-side)+2, 0), (pos(0, n-1), 1), (pos(1, n-1), 1)]
    for matrix in matrices:
        # Accumulate field answers by row and slot; a fixed slot mask
        # only accepts records contributing to that slot.
        grouped = Counter()
        for row, block in records:
            i = tuple(row[address[j]] for j in keep)
            grouped[index(block, matrix), i] += int(all(row[j] == v for j, v in literals))
        seen = set()
        for h in product((0, 1), repeat=z):
            key = index(h[start:start+w], matrix), tuple(h[j] for j in keep)
            assert key not in seen
            seen.add(key)
            assert grouped[key] % 2 == direct[h] % 2
            stats["address_comparisons"] += 1
            stats["nonzero"] += direct[h] % 2
    stats["reverse_positions" if side else "forward_positions"] += 1
assert stats["nonzero"]
print(json.dumps(stats, indent=2, sort_keys=True))
