"""Exact finite arithmetic for Q173. No sampled security experiments."""

import json
from fractions import Fraction as F
from itertools import product


def check_radii():
    count = 0
    for logm in range(1, 13):
        m = 1 << logm
        radii = [F(i, m-i) for i in range(1, m)] + [F(m-1)]
        assert sum(radii)/m == sum(F(1, i) for i in range(1, m))
        assert sum(p*p for p in radii) <= 3*m*m
        assert F(m, m-1)**2 <= 1 + F(6, m)
        count += m
    return count


def check_phases():
    # Use signs for this second moment only.
    count = 0
    for a, b in product((F(1, 2), F(1), F(3)), repeat=2):
        for c, left, right, u, v in product((-1, 0, 1), repeat=5):
            direct = sum((c+(left+a*z*u)*(right+b*w*v))**2
                         for z, w in product((-1, 1), repeat=2))/4
            target = ((c+left*right)**2 + (a*b*u*v)**2
                      + (a*u*right)**2 + (b*left*v)**2)
            assert direct == target
            count += 1
    return count


def check_tail_bounds():
    count = 0
    for j in range(1, 65):
        m = 1 << j
        for frac in (F(1), F(5, 4), F(3, 2), F(7, 4)):
            root = frac/m
            # 1+log m <= 1+j; only the algebraic envelope is checked.
            upper = F(m, m-1)**2*(1-root*root + 3*m*root*root + 24*(1+j)*root)
            assert upper <= 1 + 128*root*(1+j)
            count += 1
    return count


if __name__ == "__main__":
    print(json.dumps({"radius_entries": check_radii(),
                      "second_moments": check_phases(),
                      "tail_bounds": check_tail_bounds()}, indent=2))
