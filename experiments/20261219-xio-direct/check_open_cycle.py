"""Q75: exact distribution of eight links and the weighted parity statistic."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json


def open_cycles():
    total = 0
    for links in range(256):
        counts = Counter(z ^ (links & (((z << 1) & 255) | (z >> 7))) for z in range(256))
        for y in range(256):
            expected = 1 if links != 255 else (2 if y.bit_count() % 2 == 0 else 0)
            assert counts[y] == expected
            total += 1
    return total


def guard():
    for a, b, u in product((0, 1), repeat=3):
        wins = [i for i, t in enumerate((b, a)) if (a ^ b) and (u ^ t)]
        assert wins == ([u ^ a] if a != b else [])
    return 8


def corrected():
    # Two positions. Compute all eight-reader moments by enumerating the
    # conditional distribution on two independent columns of parity bits.
    hist = {}
    for active in range(4):
        count = Counter()
        for x, y in product(range(256), repeat=2):
            if (active & 1 and x.bit_count() & 1) or (active & 2 and y.bit_count() & 1):
                continue
            both = (x & y).bit_count()
            nx, ny = x.bit_count() - both, y.bit_count() - both
            count[(8 - nx - ny - both, nx, ny, both)] += 1
        hist[active] = count
    checks = 0
    for table in product((-1, 0, 1), repeat=4):
        moments = []
        for count in hist.values():
            num = 0
            for exponents, times in count.items():
                term = times
                for a, b in zip(table, exponents):
                    term *= a**b
                num += term
            moments.append(F(num, count.total()))
        coeff = [F(sum(f * (-1)**((j & s).bit_count()) for j, f in enumerate(table)), 4)
                 for s in range(4)]
        for good, bit in product(range(4), (1, 2)):
            measured = sum(moments[q & good] * (1 if q & bit else -1) for q in range(4)) / 4
            predicted = sum(coeff[s]**8 / (2**s.bit_count()) for s in range(4)
                            if s & bit and (s & good) == s)
            assert measured == predicted
            checks += 1
    return checks


if __name__ == "__main__":
    print(json.dumps(dict(output_masses=open_cycles(), public_branches=guard(),
                          signed_averages=corrected()), sort_keys=True, indent=2))
