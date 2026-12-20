"""Finite arithmetic checks for the binary lines and Q12. No private primitives."""

from fractions import Fraction
from itertools import combinations, product
import json


ROWS = range(16)
SLOPES = range(3)


def line(i, slope):
    x, y = divmod(i, 4)
    # Multiply in F2[X]/(X^2 + X + 1), with X represented by 2.
    return y ^ (0, x, (x << 1) ^ (7 if x >= 2 else 0))[slope]


LINES = [[sum(1 << j for j in ROWS if line(j, v) == line(i, v))
          for v in SLOPES] for i in ROWS]


def parity(x):
    return x.bit_count() & 1


def majority(x, y, z):
    return (x & y) ^ (x & z) ^ (y & z)


def flags():
    # All columns of flags, all changed rows, with all targets packed in a word.
    masks = [0] * (1 << 16)
    ties = [[0] * (1 << 16) for _ in ROWS]
    for i, incident in enumerate(LINES):
        assert all(m.bit_count() == 4 for m in incident)
        assert all(x & y == 1 << i for x, y in combinations(incident, 2))
        for pattern in range(1 << 16):
            p = [parity(pattern & x) for x in incident]
            e = (pattern >> i) & 1
            z = [v ^ e for v in p]
            f = int(sum(z) >= 2)
            assert majority(*p) == e ^ f
            masks[pattern] |= f << i
            for v in SLOPES:
                if sum(z) - z[v] == 1:
                    pts = incident[v] ^ (1 << i)
                    while pts:
                        bit = pts & -pts
                        ties[bit.bit_length() - 1][pattern] |= 1 << i
                        pts ^= bit

    for j in ROWS:
        for pattern, f in enumerate(masks):
            assert f ^ masks[pattern ^ (1 << j)] == ties[j][pattern]
    assert all(not masks[p] for p in range(1 << 16) if p.bit_count() < 2)
    boundary = sum(bool(x) for i, x in enumerate(masks) if i.bit_count() == 2)
    assert boundary > 0
    return dict(patterns=len(masks), differences=len(masks)*16*16,
                boundary_with_nonzero_residual=boundary)


def cosets():
    # One H row, six columns, D=2. A feature is a packed column string.
    h = 0b110101
    all_cols = (1 << 6) - 1
    u0 = 0b0100110111000001
    checked = 0
    max_size = 0
    for changes, erased in [(1, 0), (3, h), (0x1234, h), (0xffff, all_cols)]:
        u1 = u0 ^ changes
        truth = [(h if (u0 >> i) & 1 else 0) ^ (2 if i == 7 else 0)
                 for i in ROWS]
        keep = all_cols ^ erased
        for i in ROWS:
            c = [0, 0, 0]
            for j in ROWS:
                for v in SLOPES:
                    if (LINES[i][v] >> j) & 1:
                        c[v] ^= truth[j]
            features = [all_cols, *c, h]
            features += [x & y for x, y in combinations(features[1:], 2)]
            images = [0]
            for x in features:
                images += [z ^ (x & keep) for z in images]
            zero = {j for j, x in enumerate(images) if not x}
            prescribed = {j for j, x in enumerate(images) if x == truth[i] & keep}
            for u in (u0, u1):
                a = [parity(u & mask) for mask in LINES[i]]
                # Pair indices: 5=01, 6=02, 7=0H, 8=12, 9=1H, 10=2H.
                coeff = (1 << 5) | (1 << 6) | (1 << 8)
                for v, idx in enumerate((7, 9, 10)):
                    coeff |= ((sum(a) - a[v]) & 1) << idx
                coeff |= (((u >> i) & 1) ^ majority(*a)) << 4
                assert {coeff ^ k for k in zero} == prescribed
                checked += 1
                max_size = max(max_size, len(zero))
    return dict(fibers=checked, largest_fiber=max_size)


def read_bound():
    # Three seed coordinates for each of three rows; each seed used twice.
    # Check the moment inequality with exp(1/b0) replaced by 2.
    pairs = list(combinations(range(3), 2))
    checks = 0
    for rate in [Fraction(0), Fraction(1, 8), Fraction(1, 2), Fraction(1)]:
        for threshold in (1, 2, 3):
            mass, lhs = 0, 0
            rhs = [0] * 3
            for bits in product(range(2), repeat=9):
                wt = sum(bits)
                prob = rate**wt * (1-rate)**(9-wt)
                mass += prob
                counts = [sum(bits[j+x] | bits[j+y] for j in (0, 3, 6))
                          for x, y in pairs]
                events = [int(c >= threshold) for c in counts]
                lhs += prob * 2**sum(events)
                for j, x in enumerate(events):
                    rhs[j] += prob * 4**x
            assert mass == 1 and lhs**2 <= rhs[0] * rhs[1] * rhs[2]
            checks += 1
    return checks


if __name__ == "__main__":
    print(json.dumps(dict(lines=flags(), publication=cosets(),
                          read_bounds=read_bound()), indent=2))
