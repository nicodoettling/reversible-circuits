"""Deterministic controls for the native J/W reduction. No sampling."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import lcm, prod, gcd
from pathlib import Path
import importlib.util
import json
import sys

file = Path(__file__).resolve().parents[1] / '20261221-133146-posterior-hardness' / 'check.py'
spec = importlib.util.spec_from_file_location('posterior', file)
posterior = importlib.util.module_from_spec(spec)
spec.loader.exec_module(posterior)
decode = posterior.decode


def report(**record):
    print(json.dumps(record, sort_keys=True, default=str), flush=True)


class Native:
    """Small systems with w<=4. All windows intersect, so at most one is last."""
    def __init__(self, m, t):
        self.m = m
        self.t = t
        self.w = m - 3
        assert 1 <= self.w <= 4
        self.words = list(product(range(3), repeat=m))
        self.n = len(self.words)
        self.g = [int(x[0] == 0) for x in self.words]
        gates = [(1, 2, 0), (0, 2, 1), (0, 1, 2)]
        self.blocks = []
        for j in range(self.w):
            fibers = defaultdict(list)
            for i, x in enumerate(self.words):
                letters = tuple(gates[k] for k in x[j:j+4])
                key = x[:j], posterior.table(letters), x[j+4:]
                fibers[key].append(i)
            self.blocks.append(list(fibers.values()))
        self.den = lcm(*(len(b) for blocks in self.blocks for b in blocks))
        self.c = 2 * self.w * self.den

    def scaled_step(self, x):
        """Returns c K x, integral for integral x."""
        out = [(self.c // 2) * y for y in x]
        for blocks in self.blocks:
            for b in blocks:
                add = (self.den // len(b)) * sum(x[i] for i in b)
                for i in b:
                    out[i] += add
        return out

    def power(self, x):
        for _ in range(self.t):
            x = self.scaled_step(x)
        return x

    def local(self, x, y):
        """Sum over windows of conditional covariance, scaled by den^2."""
        out = [0] * self.n
        for blocks in self.blocks:
            for b in blocks:
                k = len(b)
                delta = k * sum(x[i]*y[i] for i in b)
                delta -= sum(x[i] for i in b) * sum(y[i] for i in b)
                delta *= (self.den // k)**2
                for i in b:
                    out[i] += delta
        return out

    def ratio(self, u, v, coeff):
        """Calculate W and J of coeff*g(U)+u(Z)*v(U) by integer contractions."""
        h = [[1]*self.n, u]
        f = [[coeff*x for x in self.g], v]
        ct = self.c**self.t
        kf = [self.power(y) for y in f]
        W = J = 0
        for i, j in ((0, 0), (0, 1), (1, 1)):
            a = [(1+(i != j))*x*y for x,y in zip(h[i], h[j])]
            bc = self.power([x*y for x,y in zip(f[i], f[j])])
            W += sum(x*(ct*y-b*c) for x,y,b,c in zip(a, bc, kf[i], kf[j]))
            # r attempts before the final nonhold, then t-1-r holds.
            S = self.local(f[i], f[j])
            for r in range(self.t):
                J += sum(x*y for x,y in zip(a, S))*(self.c//2)**(self.t-1-r)
                S = self.scaled_step(S)
        W = Q(W, self.n * ct**2)
        J = Q(J, self.n * ct * self.den)
        assert 0 <= J <= W
        return J, W

    def bits(self, y):
        return [int(y == x) for x in self.words]

    def explicit(self, z, terminal, coeff):
        """Independently enumerate each path to t=2 for an event on one root."""
        assert self.t == 2
        n = self.n
        branches = [[(-1, None, i, self.c//2)] for i in range(n)]
        for j, blocks in enumerate(self.blocks):
            for k, b in enumerate(blocks):
                for i, p in product(b, repeat=2):
                    branches[i].append((j, k, p, self.den//len(b)))
        W = J = 0
        for root, x in enumerate(self.words):
            events = defaultdict(lambda: [0, 0, 0])
            for j, bj, p, a in branches[root]:
                for k, bk, q, b in branches[p]:
                    key = (j, k, bk if k >= 0 else bj)
                    score = coeff*self.g[q] + int(z == x and self.words[q] == terminal)
                    for i in range(3):
                        events[key][i] += a*b*score**i
            for mass, first, second in events.values():
                J += second - Q(first**2, mass)
            mass, first, second = map(sum, zip(*events.values()))
            W += second - Q(first**2, mass)
        return J/(n*self.c**2), W/(n*self.c**2)

def anchors():
    native = Native(7, 12)
    z = (1, 1, 0, 0, 0, 0, 0)
    u = (0,)*7
    g = [0]*native.n
    J, W = native.ratio(g, g, 1)
    v = Q(sum(native.local(native.g, native.g)), native.n*native.den**2)
    assert J == Q(2**12-1, 4*2**12)*v
    assert W >= (1-Q(7,8)**12)*v
    assert J/W <= Q(1,3)
    report(test='anchor', M=7, t=12, J=J, W=W, ratio=J/W)
    for root in (z, (1,)+(0,)*6):
        x, y = native.bits(root), native.bits(u)
        j, w = native.ratio(x, y, 0)
        alpha = Q(native.power(y)[native.words.index(root)], native.n*native.c**native.t)
        assert Q(2, 3)*alpha <= j <= w <= alpha
        assert (alpha > 0) == (root == z)
        jj, ww = native.ratio([2**100*a for a in x], y, 1)
        assert jj/ww >= Q(3,4) if alpha else jj/ww == J/W
        report(test='separated', M=7, t=12, positive=bool(alpha), mass=alpha,
               ratio_rounded=float(jj/ww), weight='2^-100')


def small_lines():
    native = Native(5, 2)
    H, L = 2**15, 2**19
    sizes = [27, 9, 27, 9]
    D = len(sizes)
    a = 2*D
    anchor = [L-2027-k*9 for k in range(D)]
    block_ids = [(9*x[0]+3*x[1]+x[2], 3*x[3]+x[4]) for x in native.words]
    base = [[L-3017-7*j-19*k-j*k for k in range(n)] for j,n in enumerate(sizes)]
    errors = 2
    count = 2*(a+errors)+1
    for bit in (True, False):
        ix = (1, int(bit), 0, 0, 0)
        iy = (0,)*5
        u, v = native.bits(ix), native.bits(iy)
        assert native.explicit(ix, iy, 8) == native.ratio(u, v, 8)
        target = block_ids[native.words.index(ix)] + block_ids[0]
        vals = []
        for k in range(3):
            values = []
            for t in range(1, count+1):
                b = 8 * prod(x+t for x in anchor)
                table = [[x+t*int(l == target[j])*(k if j == 0 else 1)
                          for l,x in enumerate(row)] for j,row in enumerate(base)]
                assert all(L-H <= x < L for row in table for x in row)
                p = [table[0][i]*table[1][j] for i,j in block_ids]
                q = [table[2][i]*table[3][j] for i,j in block_ids]
                J, W = native.ratio(p, q, b)
                values.append(J/W if t not in (4, 11) else Q(3,17))
            num, den = decode(values, a, errors)
            limit = num[-1]/den[-1] if len(num)==len(den) else Q(0)
            J, W = native.ratio([k*x for x in u], v, 8)
            assert limit == J/W
            vals.append(limit)
            report(test='line', M=5, t=2, positive=bit, k=k, limit=limit,
                   samples=count, errors=errors, reduced_degree=len(den)-1)
        assert (len(set(vals)) > 1) == bit


def full_errors():
    for a in (2, 4):
        # Common factor of positive degree. Error positions come first.
        y = [Q(1, 9) if x<=6*a else Q((x+1)*(x**(a-1)+1), (x+1)*(2*x**(a-1)+3))
             for x in range(1, 16*a+1)]
        p, q = decode(y, a, 6*a)
        assert len(p)==len(q)==a and p[-1]/q[-1]==Q(1, 2)
        report(test='cancellation', degree=a, wrong=6*a, values=16*a, limit='1/2')


def reconstruct():
    count = 0
    for B in (1, 2, 3, 5, 11, 64):
        for b in range(1, B+1):
            for a in range(b+1):
                if gcd(a, b) != 1:
                    continue
                z = Q(a, b)
                for h in (-1, 0, 1):
                    y = z+Q(h, 4*B**2)
                    assert y.limit_denominator(B) == z
                    count += 1
    report(test='rounding', checks=count)


if __name__ == '__main__':
    report(test='metadata', version=sys.version.split()[0], seed=None,
           base_commit='2fd03c2d382715024983f6dbe1bc3a86f889259d')
    anchors()
    small_lines()
    full_errors()
    reconstruct()
