"""Methods GROUPDP and BRUTE: |Omega(N,m)| from explicit permutations.

Convention implemented: a permutation is a tuple p with p[x] the image of x
(points 0..N-1).  Products act rightmost first: (p*q)[x] = p[q[x]].  The
evaluation of a word w_1...w_m is w_1 * w_2 * ... * w_m.

GROUPDP: counts c_j[g] of words of length j with product g, for every g in
S_N (indexed explicitly), via c_{j+1}[g*t] += c_j[g].  Then
|Omega(N,m)| = c_m[id], computed either directly or as
sum_g c_h[g] * c_{m-h}[g^{-1}].

BRUTE: iterate over all M^m words with itertools.product and compose the
permutations literally.  Only for tiny cases.

Shares no code with the character formula or the cycle-type DP.
"""

import itertools


def compose(p, q):
    return tuple(p[x] for x in q)


def transposition(n, a, b):
    p = list(range(n))
    p[a], p[b] = p[b], p[a]
    return tuple(p)


def all_transpositions(n):
    return [transposition(n, a, b) for a in range(n) for b in range(a + 1, n)]


def inverse(p):
    inv = [0] * len(p)
    for x, y in enumerate(p):
        inv[y] = x
    return tuple(inv)


class SymmetricGroup:
    def __init__(self, n):
        self.n = n
        self.elems = list(itertools.permutations(range(n)))
        self.index = {g: i for i, g in enumerate(self.elems)}
        self.ts = all_transpositions(n)
        # right multiplication tables: rmul[k][i] = index(elems[i] * ts[k])
        self.rmul = [[self.index[compose(g, t)] for g in self.elems] for t in self.ts]
        self.inv = [self.index[inverse(g)] for g in self.elems]
        self.id = self.index[tuple(range(n))]

    def layers(self, steps):
        size = len(self.elems)
        cur = [0] * size
        cur[self.id] = 1
        out = [cur]
        for _ in range(steps):
            new = [0] * size
            for tab in self.rmul:
                for i, c in enumerate(cur):
                    if c:
                        new[tab[i]] += c
            cur = new
            out.append(cur)
        return out


def omega_groupdp(n, ms):
    G = SymmetricGroup(n)
    mmax = max(ms)
    lay = G.layers(mmax)
    res = {}
    for m in ms:
        direct = lay[m][G.id]
        h = m // 2
        mitm = sum(lay[h][i] * lay[m - h][G.inv[i]] for i in range(len(G.elems)))
        assert direct == mitm, (n, m, direct, mitm)
        res[m] = direct
    return res


def omega_brute(n, m):
    ts = all_transpositions(n)
    ident = tuple(range(n))
    count = 0
    for word in itertools.product(ts, repeat=m):
        p = ident
        for t in word:
            p = compose(p, t)
        if p == ident:
            count += 1
    return count
