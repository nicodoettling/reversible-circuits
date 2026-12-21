"""Finite second moments and protected path exponents for Q174."""

import json
from fractions import Fraction as F
from itertools import product


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def phases(m):
    # Uniform complex row of length sqrt(m) up to fourth moments.
    # Common eighth roots would also work; fourth roots suffice here.
    assert m in (1, 4)
    for i, t in product(range(m), (1, -1, 1j, -1j)):
        yield tuple((1 if m == 1 else 2)*t*int(i == j) for j in range(m)), F(1, 4*m*(m+1))
    for v in product((1, -1, 1j, -1j), repeat=m):
        yield v, F(m, (m+1)*4**m)


def cost(x, y, z, h):
    # Direct use of the equal-bank part of (174.4) for D=1, T=3.
    m, n = len(x), len(z)
    a = b = F(m, m+1)
    c = d = F(n, n+1)
    fx, fz = dot(x, x), dot(z, z)
    first = [[a*x[i]*x[j] + (b*fx+h[0]**2)*int(i == j)
              for j in range(m)] for i in range(m)]
    middle = [[sum(y[i][k]*first[i][j]*y[j][l] for i, j in product(range(m), repeat=2))
               for l in range(n)] for k in range(n)]
    scalar = (h[0]**2+fx)*h[1]**2
    trace = sum(middle[i][i] for i in range(n))
    all_head = h[0]*h[1]*h[2]
    all_aux = dot(x, [dot(row, z) for row in y])
    return ((scalar+trace)*h[2]**2 + (scalar+d*trace)*fz
            + c*dot(z, [dot(row, z) for row in middle]) + 2*all_head*all_aux)


def check_price():
    count = 0
    nonzero = 0
    for m, n in product((1, 4), repeat=2):
        x = tuple(i+1 for i in range(m))
        z = tuple(1-j for j in range(n))
        y = [[(i+2*j) % 5 - 2 for j in range(n)] for i in range(m)]
        h = (1, -2, 1)
        full = h[0]*h[1]*h[2] + dot(x, [dot(row, z) for row in y])
        mean_real = mean_imag = price = F(0)
        for (u, pu), (v, pv) in product(phases(m), phases(n)):
            first = h[0]+dot(x, [a.conjugate() for a in u])
            mid = h[1]+dot(u, [dot(row, [a.conjugate() for a in v]) for row in y])
            val = first*mid*(h[2]+dot(v, z))
            re, im = int(val.real), int(val.imag)
            assert val == complex(re, im)
            mean_real += pu*pv*re
            mean_imag += pu*pv*im
            price += pu*pv*(re*re+im*im)
            count += 1
            nonzero += im != 0
        assert mean_real == full and not mean_imag
        assert price == cost(x, y, z, h)
    return count, nonzero


def check_exponents():
    # Coordinates are already in the basis adapted to the current word.
    # 0=head, 1=reachable, 2=complement. Auxiliary paths can stay
    # connected, or disappear when the prefix becomes zero.
    count = 0
    for length in range(2, 8):
        for death in range(1, length+1):
            weights = [((0, 0),)]
            for t in range(1, length):
                site = [(0, 0), (2, t-length)]
                if t < death:
                    site.append((1, t))
                weights.append(site)
            weights.append(((0, 0),))
            for t in range(1, length+1):
                for (i, a), (j, b) in product(weights[t-1], weights[t]):
                    if t == 1:
                        allowed = j == 1
                    elif t == length:
                        allowed = i == 2
                    else:
                        allowed = i*j != 0 and not (i == 1 and j == 2)
                    if allowed:
                        assert b-a in (1, length+1)
                        count += 1
    return count


if __name__ == "__main__":
    total, complex_count = check_price()
    print(json.dumps({"two_bond_instances": total,
                      "nonreal_values": complex_count,
                      "positive_transition_exponents": check_exponents()}, indent=2))
