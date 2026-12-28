"""Exact toy checks of the marked and order reductions in classification.tex."""
from collections import defaultdict
from fractions import Fraction as F
import itertools as it
import math
from check_endpoint import apply, tables, gate, report


def path(z, vs):
    return tuple(gate(z, i, j) for i, j in zip(vs, vs[1:]))


def order():
    z, v0, v1, a, b, v3, v4 = range(7)
    bits = tables(7)
    cycles = []
    orders = []
    for m in (a, b):
        w = path(z, (v0, v1, m, v3, v4, v0))
        state = list(bits)
        names = v0, v1, m, v3, v4
        for r, k in enumerate(names):
            state[k] ^= bits[z] & bits[names[r-1]]
        state[v1] ^= bits[z] & bits[v4]
        assert apply(w, bits) == tuple(state)
        length = next(i for i in range(1, 22) if apply(w*i, bits) == bits)
        assert length == 21
        orders.append(length)
        cycles.append(w * 21)
    n_windows = 0
    for p, q in it.product(cycles, repeat=2):
        word = p + q
        for i in range(len(word) - 3):
            block = word[i:i+4]
            assert all(t == j for (_, _, t), (_, j, _) in zip(block, block[1:]))
            assert len({k for g in block for k in g}) == 6
            n_windows += 1
        assert apply(word, bits) == bits
    report("five-cycle data and all joins", width=7, orders=orders,
           states_per_check=128, windows=n_windows)


def windows():
    # Exhaustive two-plus-two enumeration, allowing extra spectator wires.
    n = 8
    z, p, q, x, y = 0, 1, 2, 3, 4
    choices = tuple(gate(a,b,t) for a,b in it.combinations(range(n), 2)
                    for t in range(n) if t not in (a,b))
    b = tables(n)
    pairs = list(it.product(choices, repeat=2))
    suffixes = defaultdict(list)
    for g in pairs:
        suffixes[apply(g, b)].append(g)

    def complete(word, expected):
        right = apply(word, b)
        actual = set()
        for prefix in pairs:
            key = apply(prefix[::-1], right)
            for suffix in suffixes.get(key, ()):
                actual.add(prefix + suffix)
        assert actual == expected, (word, actual, expected)
        return len(actual)

    w = path(z, (1, 2, 3, 4, 5))
    counts = [complete(w, {w})]
    w = path(z, (3, 4, 5, 6))
    with_probe = {w[:i] + (gate(z, p, q),) + w[i:] for i in range(4)}
    for u in sorted(with_probe):
        counts.append(complete(u, with_probe))
    # A,B,E followed by one path edge, then each possible suffix of ABE.
    A, B, E = gate(z,p,x), gate(z,q,y), gate(x,y,5)
    w = (A, B, E, gate(z,5,6))
    uw = (B, A) + w[2:]
    counts.append(complete(w, {w, uw}))
    counts.append(complete(uw, {w, uw}))
    for g in A,B:
        w = (g, E) + path(z, (5,6,7))
        counts.append(complete(w, {w}))
    w = (E,) + path(z, (5,6,7,1))
    counts.append(complete(w, {w}))
    assert counts == [1,4,4,4,4,2,2,1,1,1]
    report("all four-gate representatives by exact pair products",
           width=n, gates=len(choices), candidates_per_window=len(choices)**4,
           distinct_two_products=len(suffixes), counts=counts)


def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)]
            for row in a]


def power(a,t):
    result = [[int(i==j) for j in range(len(a))] for i in range(len(a))]
    while t:
        if t & 1:
            result = mul(result,a)
        t >>= 1
        if t:
            a = mul(a,a)
    return result


def signal():
    for m in (5,7,10,14):
        w = m-3
        t = m**3
        f = [2*i-m+1 for i in range(m)]
        h = [[0]*m for _ in range(m)]
        for r in range(w):
            for i in range(m):
                if r <= i < r+4:
                    for j in range(r,r+4):
                        h[i][j] += 1
                else:
                    h[i][i] += 4
        num = [[h[i][j]+4*w*(i==j) for j in range(m)] for i in range(m)]
        q = 8*w
        assert all(sum(x)==q for x in num)
        p = power(num,t)
        den = q**t
        assert all(sum(x)==den for x in p)
        assert p == list(map(list,zip(*p)))
        k = mul(num,p)
        # 2*kernel difference gives the position test numerator times two.
        test = F(sum((q*p[i][j]-k[i][j])*f[i]*f[j] for i in range(m)
                     for j in range(m)), q*den*m*(m-1)**2)
        diff = 0
        for r in range(w):
            for i in range(r,r+4):
                for j in range(m):
                    diff += abs(4*p[i][j]-sum(p[u][j] for u in range(r,r+4)))
        tv = F(diff, 8*den*m*w)
        assert 0 < test <= tv <= 1
        rayleigh = F(sum((q*(i==j)-num[i][j])*f[i]*f[j] for i in range(m)
                         for j in range(m)), q*sum(a*a for a in f))
        assert F(1,8*m**3) <= rayleigh <= F(40,m**3)
        assert test > F(1,48*m**3*2**230)
        # Match the exact two-state error estimate for slow flips.
        r = F(1,4*w)
        dev = (1-2*r)**t
        D = ((F(1,4),F(3,4)),(F(2,3),F(1,3)))
        distance = abs(D[0][0]-D[1][0])
        variation = sum(abs(r*D[b][a]*(1+(-1)**(1-b+c)*dev)/4 -
                            r*D[1-b][a]*(1+(-1)**(b+c)*dev)/4)
                        for a,b,c in it.product(range(2),repeat=3))/2
        assert abs(variation-r*distance) <= dev
        report("exact slow position component and two-state component", M=m,
               T=t, integer_denominator_bits=den.bit_length(),
               scaled_test_rounded=format(float(test*m**3),".7g"),
               scaled_tv_rounded=format(float(tv*m**3),".7g"),
               scaled_rayleigh=str(rayleigh*m**3))


if __name__ == "__main__":
    order()
    windows()
    signal()
