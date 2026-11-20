#!/usr/bin/env python3
"""E4 / Statement B: libraries with isomorphic labeled balls, and quotient examples.

For each pair of libraries (S,G,phi), (S,G',phi'):
  * compute the undirected-distance ball B_r and the out-ball B^->_r,
  * test the B2 hypothesis (labeled induced digraph isomorphism, rooted),
  * enumerate Omega_S(m;id) for m <= MAXM and report the first m where they differ.
Run: python3 -B b_examples.py -> b_examples.json
"""
import itertools
import json
from collections import deque


class Library:
    def __init__(self, name, elems, mul, inv, e, phi):
        self.name, self.elems, self.mul, self.inv, self.e, self.phi = name, elems, mul, inv, e, phi
        self.S = sorted(phi)

    def ev(self, word):
        g = self.e
        for s in word:
            g = self.mul(g, self.phi[s])
        return g

    def dist_undirected(self):
        d = {self.e: 0}
        dq = deque([self.e])
        while dq:
            g = dq.popleft()
            for s in self.S:
                for h in (self.mul(g, self.phi[s]), self.mul(g, self.inv(self.phi[s]))):
                    if h not in d:
                        d[h] = d[g] + 1
                        dq.append(h)
        return d

    def dist_out(self):
        d = {self.e: 0}
        dq = deque([self.e])
        while dq:
            g = dq.popleft()
            for s in self.S:
                h = self.mul(g, self.phi[s])
                if h not in d:
                    d[h] = d[g] + 1
                    dq.append(h)
        return d

    def omega(self, m):
        return {w for w in itertools.product(self.S, repeat=m) if self.ev(w) == self.e}


def ball_iso(L1, L2, r, directed=False):
    """Rooted labeled-digraph isomorphism of induced balls (forced by traversal)."""
    d1 = L1.dist_out() if directed else L1.dist_undirected()
    d2 = L2.dist_out() if directed else L2.dist_undirected()
    B1 = {g for g, x in d1.items() if x <= r}
    B2 = {g for g, x in d2.items() if x <= r}
    if len(B1) != len(B2) or L1.S != L2.S:
        return False
    f = {L1.e: L2.e}
    dq = deque([L1.e])
    while dq:
        g = dq.popleft()
        for s in L1.S:
            for (h1, h2) in ((L1.mul(g, L1.phi[s]), L2.mul(f[g], L2.phi[s])),
                             (L1.mul(g, L1.inv(L1.phi[s])), L2.mul(f[g], L2.inv(L2.phi[s])))):
                in1, in2 = h1 in B1, h2 in B2
                if in1 != in2:
                    return False
                if in1:
                    if h1 in f:
                        if f[h1] != h2:
                            return False
                    else:
                        f[h1] = h2
                        dq.append(h1)
    if len(f) != len(B1) or set(f.values()) != B2:
        return False
    # verify the iff edge condition exhaustively
    for g in B1:
        for h in B1:
            for s in L1.S:
                if (L1.mul(g, L1.phi[s]) == h) != (L2.mul(f[g], L2.phi[s]) == f[h]):
                    return False
    return True


def max_iso_radius(L1, L2, directed=False, rmax=12):
    r = -1
    for rr in range(0, rmax + 1):
        if ball_iso(L1, L2, rr, directed):
            r = rr
        else:
            break
    return r


def first_diff(L1, L2, maxm):
    for m in range(0, maxm + 1):
        if L1.omega(m) != L2.omega(m):
            return m
    return None


def cyclic(n, phi_vals, name):
    return Library(name, list(range(n)), lambda a, b: (a + b) % n, lambda a: (-a) % n, 0,
                   {s: v % n for s, v in phi_vals.items()})


def perm_lib(n, gens, name):
    def mul(p, q):
        return tuple(p[i] for i in q)   # p*q, q acts first

    def inv(p):
        r = [0] * len(p)
        for i, x in enumerate(p):
            r[x] = i
        return tuple(r)
    return Library(name, None, mul, inv, tuple(range(n)), gens)


def signed_perm(perm, signs):
    """element of B_3 as permutation of {+-1,+-2,+-3} encoded on 6 points."""
    # points 0..2 = +1,+2,+3 ; 3..5 = -1,-2,-3
    img = [0] * 6
    for i in range(3):
        j = perm[i]
        s = signs[i]
        img[i] = j if s > 0 else j + 3
        img[i + 3] = j + 3 if s > 0 else j
    return tuple(img)


def z2(n, phi_vals, name):
    return Library(name, None, lambda a, b: ((a[0] + b[0]) % n, (a[1] + b[1]) % n),
                   lambda a: ((-a[0]) % n, (-a[1]) % n), (0, 0),
                   {s: (v[0] % n, v[1] % n) for s, v in phi_vals.items()})


def main():
    out = {"pairs": [], "quotients": []}
    pairs = []
    r = 2
    pairs.append(("symmetric, injective: Z_6 vs Z_7, a->+1, b->-1",
                  cyclic(6, {"a": 1, "b": -1}, "Z6"), cyclic(7, {"a": 1, "b": -1}, "Z7")))
    pairs.append(("phi(S) not closed under inverses: Z_6 vs Z_7, a->+1",
                  cyclic(6, {"a": 1}, "Z6"), cyclic(7, {"a": 1}, "Z7")))
    pairs.append(("non-injective phi: Z_6 vs Z_7, a,b->+1, c->-1",
                  cyclic(6, {"a": 1, "b": 1, "c": -1}, "Z6"), cyclic(7, {"a": 1, "b": 1, "c": -1}, "Z7")))
    pairs.append(("not closed under inverses, later first difference: Z_7 vs Z_9, a->+1",
                  cyclic(7, {"a": 1}, "Z7"), cyclic(9, {"a": 1}, "Z9")))
    s1 = (1, 0, 2, 3)
    s2 = (0, 2, 1, 3)
    s3 = (0, 1, 3, 2)
    S4 = perm_lib(4, {"s1": s1, "s2": s2, "s3": s3}, "S4 Coxeter A3")
    b1 = signed_perm((1, 0, 2), (1, 1, 1))
    b2 = signed_perm((0, 2, 1), (1, 1, 1))
    b3 = signed_perm((0, 1, 2), (1, 1, -1))
    B3 = perm_lib(6, {"s1": b1, "s2": b2, "s3": b3}, "B3 hyperoctahedral")
    pairs.append(("non-abelian, different orders: S_4 (A_3) vs B_3 (order 48), Coxeter generators", S4, B3))
    for desc, L1, L2 in pairs:
        ru = max_iso_radius(L1, L2, directed=False)
        rd = max_iso_radius(L1, L2, directed=True)
        maxm = 9 if len(L1.S) <= 3 else 8
        fd = first_diff(L1, L2, maxm)
        rec = {"pair": desc, "max_radius_isomorphic_undirected_balls": ru,
               "max_radius_isomorphic_directed_out_balls": rd,
               "first_m_with_Omega_different": fd,
               "B2_guarantee_up_to_2r+1": 2 * ru + 1,
               "consistent_with_B2": fd is None or fd > 2 * ru + 1,
               "directed_guarantee_up_to_r+1": rd + 1,
               "consistent_with_directed_version": fd is None or fd > rd + 1}
        out["pairs"].append(rec)
        print(rec)
    # directed-ball tightness witness: Z_{r+2} vs Z_{r+3} with S={a}
    for rr in (2, 3):
        L1 = cyclic(rr + 2, {"a": 1}, f"Z{rr+2}")
        L2 = cyclic(rr + 3, {"a": 1}, f"Z{rr+3}")
        rec = {"directed witness": f"Z_{rr+2} vs Z_{rr+3}, a->+1",
               "max_radius_isomorphic_directed_out_balls": max_iso_radius(L1, L2, directed=True),
               "max_radius_isomorphic_undirected_balls": max_iso_radius(L1, L2, directed=False),
               "first_m_with_Omega_different": first_diff(L1, L2, 9)}
        out["pairs"].append(rec)
        print(rec)
    # B4 quotient examples: G = Z_n x Z_n -> H = Z_n, (i,j) -> i+j, kernel <(1,-1)>
    n = 5
    G = z2(n, {"a": (1, 0), "b": (0, 1)}, "Z5xZ5 positive")
    H = cyclic(n, {"a": 1, "b": 1}, "Z5 via i+j")
    fdq = first_diff(G, H, 7)
    dG = G.dist_undirected()
    kernel = [(i, (-i) % n) for i in range(n)]
    shortest_kernel = min(dG[k] for k in kernel if k != (0, 0))
    rec = {"quotient": "Z5xZ5 -> Z5, (i,j)->i+j, S={a->(1,0), b->(0,1)} (not closed under inverses)",
           "shortest nontrivial kernel element (undirected length)": shortest_kernel,
           "first m with Omega_G != Omega_H": fdq,
           "note": "distance condition ker cap B_m = {e} fails from m=2, yet equality holds for m<=4"}
    out["quotients"].append(rec)
    print(rec)
    G2 = z2(n, {"a": (1, 0), "A": (-1, 0), "b": (0, 1), "B": (0, -1)}, "Z5xZ5 symmetric")
    H2 = cyclic(n, {"a": 1, "A": -1, "b": 1, "B": -1}, "Z5 via i+j")
    rec = {"quotient": "same with inverses adjoined (symmetric phi(S))",
           "shortest nontrivial kernel element (undirected length)": shortest_kernel,
           "first m with Omega_G != Omega_H": first_diff(G2, H2, 6)}
    out["quotients"].append(rec)
    print(rec)
    with open("b_examples.json", "w") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()
