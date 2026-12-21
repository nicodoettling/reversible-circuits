"""Q172 exact arithmetic. A finite moment ensemble is NOT a log sampler."""

import json
from fractions import Fraction as F
from itertools import product
from math import comb


def coefficients(d, k):
    s = F(1)
    for j in range(k, d):
        s *= 1 + F(2, j) + F(4, j*j)
    a = F(k*(d*k-1), d*(d*d-1))
    b = F(k*(d-k), d*(d*d-1))
    return s, a, b


def check_moments():
    count = 0
    for d in range(3, 80):
        for k in range(2, d):
            s, a, b = coefficients(d, k)
            assert a + d*b == F(k, d)
            assert d*d*a + d*b == k*k
            assert s*a >= 1
            if d == k+1:
                assert s*a - 1 == F(3*k*k + 2*k - 4, k*k*(k+1)*(k+2))
                assert b == F(1, (k+1)*(k+2))
            count += 1
    return count


def check_disk_terms():
    # Integrate z^p conjugate(z)^q under (172.2) with H fixed.
    # After scaling by c only the total degree remains to integrate.
    count = 0
    for k in range(2, 20):
        r = F(2, k)
        for p, q in product(range(9), repeat=2):
            circle = lateral = disk = F(0)
            for i, j in product(range(p+1), range(q+1)):
                value = comb(p, i)*comb(q, j)*r**(i+j)
                if i == j:
                    circle += value
                    disk += value/(1+i)
                if abs(i-j) == 1:
                    lateral += value/2
            left = k*(circle+lateral)/(k+p+q)
            right = disk + (k-2)*(circle-disk)/(k+p+q)
            assert left == right
            if not p or not q:
                assert left == 1
            count += 1
    return count


def ensemble(d):
    # Unit rays supported on a coordinate, or flat with fourth-root phases.
    # This reproduces the first and second projector moments only.
    for i in range(d):
        yield tuple(int(j == i) for j in range(d)), 1, F(1, d*(d+1))
    for tail in product((1, -1, 1j, -1j), repeat=d-1):
        yield (1, *tail), d, F(d, (d+1)*4**(d-1))


def check_one_bond():
    cases = samples = 0
    for d in range(3, 6):
        k = d-1
        s, a, b = coefficients(d, k)
        for p, q in [(tuple(range(d)), tuple(range(d, 0, -1))),
                     ((1,)+(0,)*(d-1), (0, 1)+(0,)*(d-2)),
                     ((1,)*d, (1,)*d)]:
            center = sum(x*y for x, y in zip(p, q, strict=True))
            for offset in (0, -center, 1-center, 1+center):
                mean = price = F(0)
                for v, den, prob in ensemble(d):
                    x = sum(u*y for u, y in zip(p, v, strict=True))
                    y = sum(u.conjugate()*z for u, z in zip(v, q, strict=True))
                    w = den*center - x*y
                    for phase, weight in [(1, F(1, 2)), (1j, F(1, 4)), (-1j, F(1, 4))]:
                        # Work on Gaussian integers at denominator den*k.
                        t = (k+2*phase)*w + offset*den*k
                        re, im = int(t.real), int(t.imag)
                        assert t == complex(re, im)
                        mean += prob*weight*F(re, den*k)
                        price += prob*weight*F(re*re+im*im, den*den*k*k)
                        samples += 1
                assert mean == offset+center
                assert price == ((offset+center)**2 + (s*a-1)*center**2
                                 + s*b*sum(x*x for x in p)*sum(x*x for x in q))
                cases += 1
    return cases, samples


def check_damping():
    count = 0
    for i, j in product(range(1, 25), repeat=2):
        b, c = F(i, 24), F(24, j)
        r = b/(4*c)
        assert 1 - 2*r*(1-r)*b + r*r*(c-1) <= 1-b*b/(4*c)
        count += 1
    return count


if __name__ == "__main__":
    count, samples = check_one_bond()
    print(json.dumps({
        "projection_moment_pairs": check_moments(),
        "disk_monomials": check_disk_terms(),
        "offset_examples": count,
        "weighted_samples": samples,
        "damping_bounds": check_damping(),
    }, indent=2))
