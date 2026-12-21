"""Finite identities for sphere-survival, not a sampler or a coverage test."""

import json
from collections import Counter
from fractions import Fraction as F
from itertools import product


def sq(z):
    return int(z.real)**2 + int(z.imag)**2


def moments(out):
    # S* S for the six isotropic two-coordinate row choices in the note.
    phases = (1, -1, 1j, -1j)
    rows = [(2, 0, 0), (0, 0, 2)] + [(1, z, 1) for z in phases]
    vectors = [(1, 0), (0, 1), (1, 1j), (1j, -1), (1, 1)]
    for d, u, v in product((1, 2), vectors, vectors):
        z = u[0]*v[0] + u[1]*v[1]
        norm = sum(map(sq, u))*sum(map(sq, v))
        var = F(2*norm-sq(z), 3*d)
        for head in (0, 1, -z, 1-z, 2j-z):
            total = 0
            for block in product(rows, repeat=d):
                a, b, c = map(sum, zip(*block))
                tail = u[0]*(a*v[0]+b*v[1]) + u[1]*(b.conjugate()*v[0]+c*v[1])
                for phase in phases:
                    total += sq(2*d*head + (2+phase)*tail)
                    out["atoms"] += 1
            exp = F(total, 4*d*d*4*len(rows)**d)
            assert exp == sq(head+z) + F(sq(z), 4) + F(5, 4)*var
            out["moments"] += 1


def bounds(out):
    for t, d in product((1, 2, 3, 10, 128, 4096), (2, 3, 8, 257, 1024)):
        raw = [F(1)]
        for j in range(1, 5):
            raw.append(raw[-1]*t*j/(t+j-1))
        var = raw[2]-1
        fourth = (raw[4]-4*raw[3]+6*raw[2]-3 + 3*(d-1)*var**2)/d
        assert var == F(t-1, t+1)
        assert fourth <= 28 and var*fourth <= 36
        if t >= 2:
            c = F(1, 512)
            assert -var/2 + 24*c < -F(1, 10)
        out["fourth_bounds"] += 1
    for T, extra in product(range(1, 129), (0, 1, 2, 8, 16, 65)):
        d = (32768*T) << extra
        delta2 = F(1, 4)
        while d*delta2 >= 4*8192*T:
            delta2 /= 4
        p = F(1, 128*T)
        assert 8192*T <= d*delta2 < 32768*T
        assert 4*p*p + 28*p/(d*delta2) <= p/(24*T)
        assert p/(24*T) + p*p/(1024*T) <= p/(16*T)
        assert (F(2, 3)-F(3, 16))*1024*T*p > 3
        out["floor_bounds"] += 1


if __name__ == "__main__":
    counts = Counter()
    moments(counts)
    bounds(counts)
    print(json.dumps(counts, sort_keys=True, indent=2))
