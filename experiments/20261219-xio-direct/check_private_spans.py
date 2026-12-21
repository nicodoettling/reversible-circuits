"""Exact finite arithmetic of Q179. Not a cryptographic experiment."""

import json
from collections import Counter
from itertools import product


def lifted(q, u, v, side, x):
    # A two-coordinate lattice. The third read coordinate equals the first.
    # Y=(1,1,1)^tr; V consists of triples with first and third equal.
    # The affine residual at the third coordinate differs from the first by 1.
    assert (u-v) % q == 0
    det = v-u
    d = abs(det)
    assert d and d % q == 0
    # U = [Y | q I] on the first two coordinates.
    counts = Counter()
    reps = {}
    for i, j, k in product(range(d), repeat=3):
        a, b = i+q*j, i+q*k
        name = (b-a) % d
        counts[name] += 1
        reps[name] = (a, b, i)
    assert len(set(counts.values())) == 1
    assert len(reps) == d//q
    hist = Counter()
    h = max(1, abs(u), abs(v))
    cells = range(-x//2, x//2)
    for a, b, word in reps.values():
        a += side
        b += side
        for z, w in product(cells, repeat=2):
            # Inverse of [[1,u],[1,v]], floor including negative determinants.
            t = (v*(z-a)-u*(w-b))//det
            s = ((w-b)-(z-a))//det
            p, r = a+t+u*s, b+t+v*s
            assert max(abs(p-z), abs(r-w)) <= 2*h
            assert (p-r) % q == 0
            read = (side+word+t+u*s) % q
            # Third signal coordinate is -1. Its residual is p+1.
            assert (p % q, r % q, (-1+p+1) % q) == (read,)*3
            hist[p, r] += 1
    assert hist.total() == x*x*len(reps)
    lo, hi = -x//2+2*h, x//2-2*h
    inner = {(i, j) for i, j in product(range(lo, hi), repeat=2)
             if (i-j) % q == 0}
    assert {hist[key] for key in inner} == {d}
    return hist, len(reps)


def cells():
    total = checks = 0
    for q, u, v, a, b, x in (
        (4, 2, -2, -4, 4, 128),
        (4, -2, 2, 6, -6, 112),
        (6, -3, 3, 5, -7, 140),
        (8, 4, -4, -8, 8, 160),
    ):
        left, i = lifted(q, u, v, 1, x)
        right, j = lifted(q, a, b, 3, x)
        assert i != j
        h = max(abs(u), abs(v), abs(a), abs(b))
        assert x > 16*h
        # Exact agreement of interior point weights after normalizing.
        start, stop = -x//2+2*h, x//2-2*h
        for p, r in product(range(start, stop), repeat=2):
            assert left[p, r]*j == right[p, r]*i
            checks += 1
        overlap = sum(min(n*j, right[key]*i) for key, n in left.items())
        assert (i*j*x*x-overlap)*x <= (16*h)*i*j*x*x
        total += left.total()+right.total()
    return total, checks


def example():
    cnt = 0
    for ell in range(3, 81):
        q = 2**ell
        for coeff in (1, 3):
            z = [coeff*2**j for j in range(ell)]
            y = [z[0]]
            for a, b in zip(z, z[1:]):
                y.extend((a-a, a-a, b-a-a))
            y.append(z[-1])
            assert y[0] == coeff and not any(y[1:-1])
            assert y[-1] % q == q//2
            assert [2*t % q for t in y] == [2*coeff]+[0]*(len(y)-1)
            cnt += 1
    return cnt


def all_powers():
    cases = 0
    for ell in range(3, 9):
        q = 2**ell
        for bit, errors in product((0, 1), product((-2, 0, 1), repeat=ell)):
            residues = [((bit << t)+e) % q for t, e in enumerate(errors)]
            witness = [residues[0]]
            witness.extend(2*a-b for a, b in zip(residues, residues[1:]))
            witness.append(2*residues[-1])
            lifts = [bit+errors[0]]
            lifts.extend(2*a-b for a, b in zip(errors, errors[1:]))
            lifts.append(2*errors[-1])
            assert all((u-v) % q == 0 for u, v in zip(lifts, witness))
            following = 0
            for t in reversed(range(ell)):
                following, rem = divmod(lifts[t+1]+following, 2)
                assert rem == 0 and following == errors[t]
            assert lifts[0]-following == bit
            cases += 1
    return cases


if __name__ == "__main__":
    total, checks = cells()
    print(json.dumps({"cell_assignments": total, "interior_equalities": checks,
                      "binary_recurrences": example(),
                      "power_lifts": all_powers()}, indent=2))
