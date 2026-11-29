#!/usr/bin/env python3
"""R1_check.py -- independent reviewer checker for proofs/c-dense.md (unit WP1a).

Written from definitions.md and the statements in proofs/c-dense.md only.  It
shares no code with scripts/check_cdense.py.  Standard library only.
Deterministic: there is no randomness; the few "arbitrary" kernels and tests
come from one fixed linear congruential sequence.  Arithmetic is exact
(int / fractions.Fraction).  The only floats are the logarithms of
Corollary N1 and the decimal renderings in the printed lines.

Conventions (those of the files under review).  A word (s_1, ..., s_k)
evaluates to the group product ev(s_1) ev(s_2) ... ev(s_k).  Permutations are
tuples p with p[x] the image of x, and (p q)(x) = p(q(x)): the right factor
acts first.  Every symbol has equal weight; two symbols with the same group
element are two symbols.

How the two sides of each comparison are kept apart.
  * "literal": every word of S^m is enumerated and multiplied out left to
    right with the group law; U is the uniform law on the words whose product
    is the identity; Q is built from its definition (uniform prefix, inverse
    of its product, literal list of all completions, failure symbol if that
    list is empty); TV is the half L1 distance over S^m plus the failure
    symbol.
  * "formula": p_j comes from a counting recursion that PREPENDS symbols
    (left multiplication table), and the right-hand side of Lemma 1 is
    evaluated as written, with inverses computed as powers g^(ord(g)-1).
  * chi_k^2, d_k, eps_inf(k) are computed from their definitions as norms of
    delta_k = |G_0| p_k - 1 over the explicit coset C_k = a^k G_0, where G_0
    is computed as the normal closure of {ev(s)^-1 ev(t)} (valid for any
    library, not only involutions).

Usage:  python3 -B R1_check.py [--quick]
  --quick skips GL_4(F_2) and the 10^6-word enumeration for S_5, m = 6.
"""

import sys
import time
import math
from collections import Counter
from fractions import Fraction as Fr
from math import isqrt

T_START = time.time()


# ---------------------------------------------------------------------------
# bookkeeping
# ---------------------------------------------------------------------------

class Tally:
    """Counts checks per label.  A failed check is recorded, not raised."""

    def __init__(self):
        self.stat = {}
        self.order = []
        self.failures = []

    def claim(self, label, ok, detail=""):
        if label not in self.stat:
            self.stat[label] = [0, 0]
            self.order.append(label)
        self.stat[label][0 if ok else 1] += 1
        if not ok and len(self.failures) < 400:
            self.failures.append((label, detail))
        return ok

    def report(self):
        for label in self.order:
            p, f = self.stat[label]
            flag = "ok  " if f == 0 else "FAIL"
            print(f"  [{flag}] {label}: {p} passed, {f} failed")


def fs(x):
    """Short rendering of an exact rational."""
    x = Fr(x)
    s = str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"
    return s if len(s) <= 26 else f"~{float(x):.6g}"


def lcg(seed):
    """Fixed linear congruential sequence (deterministic stand-in for 'arbitrary')."""
    x = seed
    while True:
        x = (1103515245 * x + 12345) % (1 << 31)
        yield x >> 8


def sqrt_bracket(q, digits=40):
    """Rationals lo <= sqrt(q) <= hi with hi - lo <= 10^-digits, q >= 0 rational."""
    scale = 10 ** digits
    target = q.numerator * scale * scale
    lo = isqrt(target // q.denominator)
    if lo * lo * q.denominator == target:
        return Fr(lo, scale), Fr(lo, scale)
    return Fr(lo, scale), Fr(lo + 1, scale)


def tv_dict(P, Q):
    keys = set(P) | set(Q)
    return sum(abs(P.get(x, 0) - Q.get(x, 0)) for x in keys) / 2


# ---------------------------------------------------------------------------
# group elements
# ---------------------------------------------------------------------------

def pmul(p, q):
    """(p q)(x) = p(q(x)); the right factor acts first."""
    return tuple([p[q[x]] for x in range(len(q))])


def pinv(p):
    out = [0] * len(p)
    for x, y in enumerate(p):
        out[y] = x
    return tuple(out)


def cyc(n, *cycles):
    """Permutation of range(n) given by disjoint cycles (x_0 x_1 ...): x_i -> x_(i+1)."""
    p = list(range(n))
    for c in cycles:
        for i, x in enumerate(c):
            p[x] = c[(i + 1) % len(c)]
    return tuple(p)


def gl_mul(A, B):
    """F_2 matrices as tuples of COLUMN bitmasks: bit i of A[j] is the (i, j) entry.
    Column j of AB is A applied to column j of B."""
    out = []
    for col in B:
        acc = 0
        k = 0
        while col:
            if col & 1:
                acc ^= A[k]
            col >>= 1
            k += 1
        out.append(acc)
    return tuple(out)


def gl_dense(A):
    n = len(A)
    return [[(A[j] >> i) & 1 for j in range(n)] for i in range(n)]


def gl_naive_mul(A, B):
    """Schoolbook product on 0/1 entry tables, used only to cross-check gl_mul."""
    n = len(A)
    a, b = gl_dense(A), gl_dense(B)
    c = [[sum(a[i][t] * b[t][j] for t in range(n)) % 2 for j in range(n)] for i in range(n)]
    return tuple(sum(c[i][j] << i for i in range(n)) for j in range(n))


def gl_transpose(A):
    n = len(A)
    return tuple(sum(((A[i] >> j) & 1) << i for i in range(n)) for j in range(n))


def rank_g_minus_1(A):
    """Rank over F_2 of A - I for a matrix stored as column bitmasks (Gauss-Jordan on rows)."""
    n = len(A)
    rows = [sum((((A[j] >> i) & 1) ^ (1 if i == j else 0)) << j for j in range(n)) for i in range(n)]
    rk = 0
    for bit in range(n):
        idx = next((t for t in range(rk, n) if (rows[t] >> bit) & 1), None)
        if idx is None:
            continue
        rows[rk], rows[idx] = rows[idx], rows[rk]
        for t in range(n):
            if t != rk and (rows[t] >> bit) & 1:
                rows[t] ^= rows[rk]
        rk += 1
    return rk


def transvections(n):
    """All I + u c^T over F_2 with u, c nonzero and c.u = 0 (column j is e_j + c_j u)."""
    lib = []
    for u in range(1, 1 << n):
        for c in range(1, 1 << n):
            if bin(u & c).count("1") % 2 == 0:
                lib.append(tuple((1 << j) ^ (u if (c >> j) & 1 else 0) for j in range(n)))
    return lib


# ---------------------------------------------------------------------------
# gate model
# ---------------------------------------------------------------------------

class Model:
    def __init__(self, name, one, mul, symbols, full_normal_check_limit=1100):
        self.name = name
        self.one = one
        self.mul = mul
        self.ev = list(symbols)
        self.nS = len(self.ev)
        assert self.nS >= 1
        # closure <ev(S)> by LEFT multiplication; ltab[s][i] = index(ev(s) * elem_i)
        index = {one: 0}
        elems = [one]
        length = [0]
        ltab = [[] for _ in range(self.nS)]
        i = 0
        while i < len(elems):
            g = elems[i]
            for s in range(self.nS):
                h = mul(self.ev[s], g)
                j = index.get(h)
                if j is None:
                    j = len(elems)
                    index[h] = j
                    elems.append(h)
                    length.append(length[i] + 1)
                ltab[s].append(j)
            i += 1
        self.elems, self.index, self.length, self.ltab = elems, index, length, ltab
        self.n = len(elems)
        # inverses as powers g^(ord(g)-1), verified on both sides
        inv = {}
        for g in elems:
            x, y = one, g
            while y != one:
                x, y = y, mul(y, g)
            assert mul(g, x) == one and mul(x, g) == one
            inv[g] = x
        self.inv = inv
        self.inv_i = [index[inv[g]] for g in elems]
        c = Counter(self.ev)
        self.symmetric = all(c[x] == c[inv[x]] for x in c)      # nu(x) = nu(x^-1)
        self.involutive = all(mul(x, x) == one for x in self.ev)
        self.distinct = len(c) == self.nS
        # G_0 = normal closure in G of {ev(s)^-1 ev(t)}: the least normal
        # subgroup having ev(S) inside a single coset.
        gens = sorted(c, key=index.get)
        base = self.ev[0]
        gen0 = [d for d in (mul(inv[base], y) for y in gens) if d != one]
        while True:
            H = self.subgroup(gen0)
            extra = []
            for d in gen0:
                for x in gens:
                    cj = mul(mul(inv[x], d), x)
                    if cj not in H and cj not in extra:
                        extra.append(cj)
            if not extra:
                break
            gen0 = gen0 + extra
        self.G0 = frozenset(H)
        if self.n <= full_normal_check_limit:
            for g in elems:
                gi = inv[g]
                for h in self.G0:
                    assert mul(mul(gi, h), g) in self.G0, "G_0 not normal"
            self.normal_checked = "all g in G"
        else:
            self.normal_checked = "generators (by construction)"
        # cosets C_k = a^k G_0, a = ev(first symbol)
        self.a = base
        self.cosets = []
        ak = one
        while True:
            C = frozenset(mul(ak, h) for h in self.G0)
            if self.cosets and C == self.cosets[0]:
                break
            self.cosets.append(C)
            ak = mul(ak, base)
        self.period = len(self.cosets)
        assert all(x in self.cosets[1 % self.period] for x in self.ev), "COSET fails"
        assert self.period * len(self.G0) == self.n, "G/G_0 must be cyclic generated by a G_0"
        self._tv = {}

    def subgroup(self, gens):
        one, mul = self.one, self.mul
        H = {one}
        used = []
        for d in gens:
            if d in H:
                continue
            used.append(d)
            H = {one}
            frontier = [one]
            while frontier:
                nxt = []
                for h in frontier:
                    for u in used:
                        y = mul(h, u)
                        if y not in H:
                            H.add(y)
                            nxt.append(y)
                frontier = nxt
        return H

    def coset(self, k):
        return self.cosets[k % self.period]

    def word_counts(self, K):
        """cnt[j][i] = number of words of length j with product elem_i (symbols are prepended)."""
        cur = [0] * self.n
        cur[0] = 1
        out = [cur]
        for _ in range(K):
            nxt = [0] * self.n
            for s in range(self.nS):
                row = self.ltab[s]
                for i, v in enumerate(cur):
                    if v:
                        nxt[row[i]] += v
            out.append(nxt)
            cur = nxt
        return out

    def stats(self, cnt, j):
        """delta_j on C_j and its norms, from the definitions.  D[g] = delta_j(g) * |S|^j."""
        tot = self.nS ** j
        G0 = len(self.G0)
        C = self.coset(j)
        D = {}
        X = L1 = Linf = mean = supp = off = 0
        for i, g in enumerate(self.elems):
            c = cnt[j][i]
            if g in C:
                d = G0 * c - tot
                D[g] = d
                X += d * d
                L1 += abs(d)
                Linf = max(Linf, abs(d))
                mean += d
                if c:
                    supp += 1
            elif c:
                off += 1
        return {"chi2": Fr(X, G0 * tot * tot), "d": Fr(L1, 2 * G0 * tot), "eps": Fr(Linf, tot),
                "supp": supp, "off": off, "mean": mean, "D": D, "tot": tot}

    def tv_rhs(self, cnt, m, r):
        """Right-hand side of Lemma 1 as written, and whether p_m(id) = sum_g p_k(g) p_r(g^-1)."""
        key = (m, r)
        if key in self._tv:
            return self._tv[key]
        k = m - r
        nS = self.nS
        pm = Fr(cnt[m][0], nS ** m)
        acc = Fr(0)
        conv = Fr(0)
        for i in range(self.n):
            ck = cnt[k][i]
            if ck == 0:
                continue
            pk = Fr(ck, nS ** k)
            pr = Fr(cnt[r][self.inv_i[i]], nS ** r)
            conv += pk * pr
            acc += pk * abs(pr / pm - 1)
        self._tv[key] = (acc / 2, conv == pm)
        return self._tv[key]

    def tv_lemma2(self, st, m, r):
        """Normalized form of Lemma 2, summed over the explicit coset C_k."""
        k = m - r
        G0 = len(self.G0)
        sk, sr, sm = st[k], st[r], st[m]
        dm = Fr(sm["D"][self.one], sm["tot"])
        num = Fr(0)
        cross = Fr(0)
        for g in self.coset(k):
            dk = Fr(sk["D"][g], sk["tot"])
            dr = Fr(sr["D"][self.inv[g]], sr["tot"])      # KeyError if g^-1 is not in C_r
            cross += dk * dr
            num += (1 + dk) * abs(dr - dm)
        return num / G0 / (2 * (1 + dm)), cross / G0 == dm


# ---------------------------------------------------------------------------
# literal enumeration
# ---------------------------------------------------------------------------

def iter_words(M, L):
    """All words of S^L in lexicographic order with their products, multiplied left to right."""
    ev, mul, nS = M.ev, M.mul, M.nS
    if L == 0:
        yield (), M.one
        return
    word = [-1] + [0] * (L - 1)
    prods = [M.one] * (L + 1)
    d = 0
    while d >= 0:
        word[d] += 1
        if word[d] == nS:
            d -= 1
            continue
        prods[d + 1] = mul(prods[d], ev[word[d]])
        if d == L - 1:
            yield tuple(word), prods[L]
        else:
            d += 1
            word[d] = -1


_FIB = {}
_IDW = {}


def fibers(M, L):
    """Literal Omega_S(L; g) for every g, as lists of words."""
    key = (M.name, L)
    if key not in _FIB:
        f = {}
        for w, g in iter_words(M, L):
            f.setdefault(g, []).append(w)
        _FIB[key] = f
    return _FIB[key]


def identity_words(M, m):
    key = (M.name, m)
    if key not in _IDW:
        one = M.one
        _IDW[key] = [w for w, g in iter_words(M, m) if g == one]
    return _IDW[key]


def eval_word(M, w):
    g = M.one
    for s in w:
        g = M.mul(g, M.ev[s])
    return g


def literal_case(M, m, r, keep=False):
    """U_S(m;id), Q_{m,r}, their TV, the prefix marginal and all cyclic windows, literally."""
    k = m - r
    nS = M.nS
    idw = identity_words(M, m)
    n_id = len(idw)
    if n_id == 0:
        return None
    idset = set(idw)
    fib = fibers(M, r)
    wpref = Fr(1, nS ** k)
    Q = {}
    nfail = 0
    for w1, g in iter_words(M, k):
        comps = fib.get(M.inv[g])
        if not comps:
            nfail += 1
        else:
            q = wpref / len(comps)
            for w2 in comps:
                Q[w1 + w2] = q
    qfail = nfail * wpref
    Uw = Fr(1, n_id)
    total_q = qfail
    dist = qfail                       # |U(fail) - Q(fail)| with U(fail) = 0
    rmin = rmax = None
    for w in idset:
        q = Q.get(w, 0)
        total_q += q
        dist += abs(Uw - q)
        if q:
            ratio = Uw / q
            rmin = ratio if rmin is None or ratio < rmin else rmin
            rmax = ratio if rmax is None or ratio > rmax else rmax
    q_outside = [w for w in Q if w not in idset]
    for w in q_outside:
        total_q += Q[w]
        dist += Q[w]
    # all m cyclic windows of length k
    hists = [dict() for _ in range(m)] if k else [dict()]
    for w in idw:
        ww = w + w
        for t in range(len(hists)):
            key = ww[t:t + k]
            hists[t][key] = hists[t].get(key, 0) + 1
    windows_same = all(h == hists[0] for h in hists)
    h0 = hists[0]
    prefix_tv = (sum(abs(Fr(c, n_id) - wpref) for c in h0.values()) + (nS ** k - len(h0)) * wpref) / 2
    # shorter windows: TV of the first k' symbols to Unif(S^k') for k' <= k
    short = []
    for kk in range(0, k + 1):
        hh = {}
        for key, c in h0.items():
            hh[key[:kk]] = hh.get(key[:kk], 0) + c
        u = Fr(1, nS ** kk)
        short.append((sum(abs(Fr(c, n_id) - u) for c in hh.values()) + (nS ** kk - len(hh)) * u) / 2)
    out = {"n_id": n_id, "tv": dist / 2, "qfail": qfail, "total_q": total_q, "q_outside": len(q_outside),
           "rmin": rmin, "rmax": rmax, "windows_same": windows_same, "nwin": len(hists),
           "prefix_tv": prefix_tv, "short": short}
    if keep:
        out["Q"] = Q
    return out


# ---------------------------------------------------------------------------
# claim labels
# ---------------------------------------------------------------------------

SET_SUPP = "Setup: supp p_k inside C_k = a^k G_0"
SET_MEAN = "Setup: E_{u_k}[delta_k] = 0"
SET_NORM = "Setup: d_k <= 1 and d_k <= chi_k/2"
SET_CHI = "Setup: 1 + chi_k^2 = |G_0| sum_g p_k(g)^2"
L1_LIT = "Lemma 1: literal TV(U,Q) = literal TV(U_1,Unif(S^k)) = formula RHS"
L1_CNT = "Lemma 1 (aux): literal word counts and fiber sizes agree with the counting recursion"
L1_Q = "Lemma 1 (aux): literal Q is a probability law on identity words + failure symbol"
L1_FAIL = "Lemma 1: literal failure mass = sum of p_k(g) over g with p_r(g^-1) = 0"
L1_CONV = "Lemma 1: p_m(id) = sum_g p_k(g) p_r(g^-1)"
L2_BIJ = "Lemma 2: inversion maps C_k onto C_r (when a^m in G_0)"
L2_CROSS = "Lemma 2: delta_m(id) = E_{u_k}[delta_k delta~_r]"
L2_TV = "Lemma 2: normalized formula = Lemma 1 RHS"
T1_NOFAIL = "Theorem (1): eps_inf(r) < 1 => Q never fails"
T1_RATIO = "Theorem (1): (1-eps)/(1+eps) <= U(w)/Q(w) <= (1+eps)/(1-eps)"
T1_TV = "Theorem (1): TV <= eps/(1-eps)"
T2_A = "Theorem (2): TV <= (d_r + eta(1+d_k))/(1-eta) when eta = chi_k chi_r < 1"
T2_B = "Theorem (2): TV <= (chi_r/2 + 2 eta)/(1-eta)"
T2_SHARP = "Reviewer's sharpening (not in the file): TV <= (d_r + eta)/(1-eta)"
T2_POS = "Reviewer's remark: a^m in G_0 and chi_k chi_r < 1 force p_m(id) > 0"
L3_ID = "Lemma 3: delta_j(g) = E_{h~u_j1}[delta_j1(h) delta_j2(h^-1 g)], all g in C_j, all splits"
L3_INEQ = "Lemma 3: eps_inf(j) <= chi_j1 chi_j2, all splits"
L3_RET = "Lemma 3: nu symmetric => |G_0| p_2j(id) - 1 = chi_j^2"
L4 = "Lemma 4: chi_(k+1) <= chi_k"
CORD = "Corollary D: TV(U_S(m;id), Q_{m,m0/2}) <= (eps/2+2eps^2)/(1-eps^2), eps^2 = theta_m0 < 1, m >= m0"
CORW_SAME = "Corollary W: all m cyclic windows of length k have the same law (literal)"
CORW_SHORT = "Corollary W: shorter windows are at least as close (literal)"
PROPN = "Proposition N: |S|^j >= |supp p_j| >= |G_0|/(1+chi_j^2)"
PROPN_M = "Proposition N: theta_m <= eps^2 => |S|^(m/2) (1+eps^2) >= |G_0| (exact integer form)"
SEC5_RM = "Section 5: r = m gives TV = 0"
SEC5_R0 = "Section 5: r = 0 gives TV = 1 - p_m(id)"
DEF_INV = "definitions.md: involution library => G_0 = <ev(s)ev(t)>, index 1 or 2"


def l2_bounds(tally, tv, sr, sk, where):
    """Both forms of Theorem (2) and the reviewer's sharpening; rational brackets for the roots."""
    eta2 = sr["chi2"] * sk["chi2"]
    if eta2 >= 1:
        return None
    lo, hi = sqrt_bracket(eta2)
    clo, chi = sqrt_bracket(sr["chi2"])
    dr, dk = sr["d"], sk["d"]
    a_lo = (dr + lo * (1 + dk)) / (1 - lo)
    b_lo = (clo / 2 + 2 * lo) / (1 - lo)
    s_lo = (dr + lo) / (1 - lo)
    tally.claim(T2_A, tv <= a_lo, where)
    tally.claim(T2_B, tv <= b_lo, where)
    tally.claim(T2_SHARP, tv <= s_lo, where)
    return a_lo, s_lo


# ---------------------------------------------------------------------------
# formula-level battery on a grid
# ---------------------------------------------------------------------------

def formula_battery(M, K, J3, tally, lemma2=True, grid="full"):
    nS = M.nS
    G0 = len(M.G0)
    cnt = M.word_counts(K)
    st = [M.stats(cnt, j) for j in range(K + 1)]
    info = {"cnt": cnt, "st": st, "tight": 0.0, "ret_nonsym": []}
    for j in range(K + 1):
        s = st[j]
        w = f"{M.name} k={j}"
        tally.claim(SET_SUPP, s["off"] == 0, w)
        tally.claim(SET_MEAN, s["mean"] == 0, w)
        tally.claim(SET_NORM, s["d"] <= 1 and 4 * s["d"] ** 2 <= s["chi2"], w)
        tally.claim(SET_CHI, 1 + s["chi2"] == Fr(G0 * sum(c * c for c in cnt[j]), s["tot"] ** 2), w)
        tally.claim(PROPN, nS ** j >= s["supp"] and s["supp"] * (1 + s["chi2"]) >= G0, w)
        if j < K:
            tally.claim(L4, st[j + 1]["chi2"] <= s["chi2"], w)
    # Lemma 3, every split, every g, in exact integers:
    #   |G_0| D_j(g) = sum_{h in C_j1} D_j1(h) D_j2(h^-1 g)
    for j in range(0, J3 + 1):
        Cj = M.coset(j)
        for j1 in range(0, j + 1):
            j2 = j - j1
            D1, D2, Dj = st[j1]["D"], st[j2]["D"], st[j]["D"]
            ok = True
            try:
                for g in Cj:
                    acc = 0
                    for h, d1 in D1.items():
                        acc += d1 * D2[M.mul(M.inv[h], g)]
                    if acc != G0 * Dj[g]:
                        ok = False
                        break
            except KeyError:
                ok = False
            w = f"{M.name} j={j1}+{j2}"
            tally.claim(L3_ID, ok, w)
            tally.claim(L3_INEQ, st[j]["eps"] ** 2 <= st[j1]["chi2"] * st[j2]["chi2"], w)
    for j in range(0, K // 2 + 1):
        if M.one in M.coset(2 * j):
            lhs = Fr(G0 * cnt[2 * j][0], nS ** (2 * j)) - 1
            if M.symmetric:
                tally.claim(L3_RET, lhs == st[j]["chi2"], f"{M.name} j={j}: {fs(lhs)} vs {fs(st[j]['chi2'])}")
            else:
                info["ret_nonsym"].append((j, lhs, st[j]["chi2"]))
        else:
            assert not M.symmetric
            info["ret_nonsym"].append((j, None, st[j]["chi2"]))
    bij_cache = {}
    for m in range(1, K + 1):
        in_g0 = M.one in M.coset(m)
        for r in range(0, m + 1):
            k = m - r
            if in_g0 and st[r]["chi2"] * st[k]["chi2"] < 1:
                tally.claim(T2_POS, cnt[m][0] > 0, f"{M.name} m={m} r={r}")
        if cnt[m][0] == 0:
            continue
        pm = Fr(cnt[m][0], nS ** m)
        rs = range(0, m + 1) if grid == "full" else sorted({0, 1, m // 2, m - 1, m})
        for r in rs:
            k = m - r
            w = f"{M.name} m={m} r={r}"
            tv, conv_ok = M.tv_rhs(cnt, m, r)
            tally.claim(L1_CONV, conv_ok, w)
            if r == m:
                tally.claim(SEC5_RM, tv == 0, w)
            if r == 0:
                tally.claim(SEC5_R0, tv == 1 - pm, w)
            key = (k % M.period, r % M.period)
            if key not in bij_cache:
                bij_cache[key] = frozenset(M.inv[g] for g in M.coset(k)) == M.coset(r)
            tally.claim(L2_BIJ, bij_cache[key], w)
            if lemma2:
                try:
                    tv2, cross_ok = M.tv_lemma2(st, m, r)
                except KeyError:
                    tv2, cross_ok = None, False
                tally.claim(L2_CROSS, cross_ok, w)
                tally.claim(L2_TV, tv2 == tv, w)
            sr, sk = st[r], st[k]
            if sr["eps"] < 1:
                eps = sr["eps"]
                pre = [i for i in range(M.n) if cnt[k][i] > 0]
                tally.claim(T1_NOFAIL, all(cnt[r][M.inv_i[i]] > 0 for i in pre), w)
                ratios = [Fr(cnt[r][M.inv_i[i]], nS ** r) / pm for i in pre]
                tally.claim(T1_RATIO, all((1 - eps) / (1 + eps) <= x <= (1 + eps) / (1 - eps) for x in ratios), w)
                tally.claim(T1_TV, tv <= eps / (1 - eps), w)
            b = l2_bounds(tally, tv, sr, sk, w)
            if b and b[0] > 0 and m >= 4 and 2 * r == m:
                info["tight"] = max(info["tight"], float(tv / b[0]))
    if M.symmetric:
        for m0 in range(0, K + 1, 2):
            theta = st[m0 // 2]["chi2"]
            if theta >= 1:
                continue
            lo, _ = sqrt_bracket(theta)
            bound = (lo / 2 + 2 * lo * lo) / (1 - lo * lo)
            for m in range(max(m0, 2), K + 1, 2):
                if cnt[m][0] == 0:
                    continue
                tv, _ = M.tv_rhs(cnt, m, m0 // 2)
                tally.claim(CORD, tv <= bound, f"{M.name} m0={m0} m={m}")
        for m in range(0, K + 1, 2):
            if cnt[m][0] == 0:
                continue
            theta = Fr(G0 * cnt[m][0], nS ** m) - 1
            # eps^2 := theta_m exactly; the claim is |S|^(m/2) (1 + theta_m) >= |G_0|
            tally.claim(PROPN_M, nS ** (m // 2) * (1 + theta) >= G0, f"{M.name} m={m}")
    return info


def literal_battery(M, cnt, st, cases, tally, verbose=True, keep=False):
    """Literal U and Q against the formula, plus the literal parts of the Theorem and Corollary W."""
    nS = M.nS
    kept = {}
    for (m, r) in cases:
        k = m - r
        w = f"{M.name} (m,r)=({m},{r})"
        res = literal_case(M, m, r, keep=keep)
        if res is None:
            tally.claim(L1_CNT, cnt[m][0] == 0, w)
            continue
        fib = fibers(M, r)
        ok_cnt = (res["n_id"] == cnt[m][0]
                  and all(len(v) == cnt[r][M.index[h]] for h, v in fib.items())
                  and sum(len(v) for v in fib.values()) == nS ** r)
        tally.claim(L1_CNT, ok_cnt, w)
        tally.claim(L1_Q, res["total_q"] == 1 and res["q_outside"] == 0, w)
        rhs, _ = M.tv_rhs(cnt, m, r)
        tally.claim(L1_LIT, res["tv"] == rhs and res["prefix_tv"] == rhs,
                    f"{w}: literal {fs(res['tv'])}, prefix {fs(res['prefix_tv'])}, formula {fs(rhs)}")
        fail_formula = Fr(sum(cnt[k][i] for i in range(M.n) if cnt[r][M.inv_i[i]] == 0), nS ** k)
        tally.claim(L1_FAIL, res["qfail"] == fail_formula, w)
        tally.claim(CORW_SAME, res["windows_same"], w)
        tally.claim(CORW_SHORT, all(res["short"][i] <= res["short"][i + 1] for i in range(k))
                    and res["short"][k] == res["tv"], w)
        sr, sk = st[r], st[k]
        notes = []
        if sr["eps"] < 1:
            eps = sr["eps"]
            tally.claim(T1_NOFAIL, res["qfail"] == 0, w + " literal")
            tally.claim(T1_RATIO, (1 - eps) / (1 + eps) <= res["rmin"] and res["rmax"] <= (1 + eps) / (1 - eps),
                        w + " literal")
            tally.claim(T1_TV, res["tv"] <= eps / (1 - eps), w + " literal")
            notes.append(f"(i) eps={fs(eps)}: bound {fs(eps / (1 - eps))}, U/Q in [{fs(res['rmin'])},{fs(res['rmax'])}]")
        else:
            notes.append(f"(i) n/a (eps_inf(r)={fs(sr['eps'])})")
        b = l2_bounds(tally, res["tv"], sr, sk, w + " literal")
        if b:
            notes.append(f"(ii) eta^2={fs(sr['chi2'] * sk['chi2'])}: bound {float(b[0]):.6g}, sharpened {float(b[1]):.6g}")
        else:
            notes.append(f"(ii) n/a (eta^2={fs(sr['chi2'] * sk['chi2'])})")
        if verbose:
            print(f"  {w}: |Omega|={res['n_id']}  TV(U,Q)={fs(res['tv'])}  = prefix TV = Lemma-1 RHS: "
                  f"{res['tv'] == rhs and res['prefix_tv'] == rhs};  Q(fail)={fs(res['qfail'])};  "
                  f"windows {res['nwin']}/{res['nwin']} same law: {res['windows_same']}")
            print(f"      k={k}: chi2={fs(sk['chi2'])} d={fs(sk['d'])} eps_inf={fs(sk['eps'])};  "
                  f"r={r}: chi2={fs(sr['chi2'])} d={fs(sr['d'])} eps_inf={fs(sr['eps'])};  " + ";  ".join(notes))
        if keep:
            kept[(m, r)] = res
    return kept


# ---------------------------------------------------------------------------
# Lemma F: maps claimed to preserve U_S(m; id)
# ---------------------------------------------------------------------------

LF_ROT = "Lemma F: cyclic rotation is a bijection of Omega_S(m;id)"
LF_HUR = "Lemma F: Hurwitz moves and inverses (E4) are bijections of Omega_S(m;id)"
LF_HUR_EVAL = "definitions.md: Hurwitz move (.., a, b, ..) -> (.., b, c(a,b), ..) preserves eval on all of S^m"
LF_IOTA = "Lemma F: iota (INV) is a bijection of Omega_S(m;id); eval(iota(w)) = eval(w)^-1 on S^m"
LF_AUT = "Lemma F: relabeling by a library-preserving automorphism is a bijection of Omega_S(m;id)"
LF_HB = "Lemma F: exact heat-bath on a block fixes U_S(m;id) (column sums of the kernel = 1)"
LF_HB_CYC = "Reviewer's extra: heat-bath on a wrap-around (cyclic) block also fixes U_S(m;id)"


def symbol_positions(M):
    if not M.distinct:
        return None
    return {x: s for s, x in enumerate(M.ev)}


def conj_table(M, pos, wrong=False):
    """c[s][t] = symbol with element ev(t)^-1 ev(s) ev(t)  (wrong=True: ev(t) ev(s) ev(t)^-1)."""
    c = [[None] * M.nS for _ in range(M.nS)]
    for s in range(M.nS):
        for t in range(M.nS):
            x, y = M.ev[s], M.ev[t]
            z = M.mul(M.mul(y, x), M.inv[y]) if wrong else M.mul(M.mul(M.inv[y], x), y)
            if z not in pos:
                return None
            c[s][t] = pos[z]
    for t in range(M.nS):
        assert sorted(c[s][t] for s in range(M.nS)) == list(range(M.nS))   # bijective in s
    return c


def is_bijection_of(Om, Oset, f):
    img = set()
    for w in Om:
        v = f(w)
        if v not in Oset:
            return False
        img.add(v)
    return len(img) == len(Om)


def lemma_f(M, m, tally, ctrl, blocks, automorphisms=(), all_words_eval=True):
    Om = identity_words(M, m)
    Oset = set(Om)
    w0 = f"{M.name} m={m} (|Omega|={len(Om)})"
    tally.claim(LF_ROT, is_bijection_of(Om, Oset, lambda w: w[1:] + w[:1]), w0)
    pos = symbol_positions(M)
    done = ["rotation"]
    if pos is not None:
        c = conj_table(M, pos)
        if c is not None:
            cinv = [[None] * M.nS for _ in range(M.nS)]      # cinv[y][x] = a with c[a][x] = y
            for a in range(M.nS):
                for x in range(M.nS):
                    cinv[c[a][x]][x] = a
            ok = True
            for i in range(m - 1):
                fwd = lambda w, i=i: w[:i] + (w[i + 1], c[w[i]][w[i + 1]]) + w[i + 2:]
                bwd = lambda w, i=i: w[:i] + (cinv[w[i + 1]][w[i]], w[i]) + w[i + 2:]
                ok = ok and is_bijection_of(Om, Oset, fwd) and is_bijection_of(Om, Oset, bwd)
                ok = ok and all(bwd(fwd(w)) == w for w in Om)
            tally.claim(LF_HUR, ok, w0)
            done.append("Hurwitz+inverse at every position")
            if all_words_eval and M.nS ** m <= 50000:
                ok = True
                seen = set()
                for w, g in iter_words(M, m):
                    v = w[:1] + (w[2], c[w[1]][w[2]]) + w[3:] if m >= 3 else (w[1], c[w[0]][w[1]]) + w[2:]
                    seen.add(v)
                    if eval_word(M, v) != g:
                        ok = False
                        break
                tally.claim(LF_HUR_EVAL, ok and len(seen) == M.nS ** m, w0)
            cw = conj_table(M, pos, wrong=True)
            if cw is not None and not M.involutive:
                bad = lambda w: (w[1], cw[w[0]][w[1]]) + w[2:]
                ctrl.append(("wrong conjugation direction (a,b) -> (b, b a b^-1)", f"{M.name} m={m}",
                             is_bijection_of(Om, Oset, bad)))
        if all(M.inv[x] in pos for x in M.ev):
            tilde = [pos[M.inv[x]] for x in M.ev]
            iota = lambda w: tuple(tilde[s] for s in reversed(w))
            ok = is_bijection_of(Om, Oset, iota)
            if M.nS ** m <= 50000:
                ok = ok and all(eval_word(M, iota(w)) == M.inv[g] for w, g in iter_words(M, m))
            tally.claim(LF_IOTA, ok, w0)
            done.append("iota")
        for label, phi in automorphisms:
            if all(phi(x) in pos for x in M.ev):
                pi = [pos[phi(x)] for x in M.ev]
                if sorted(pi) == list(range(M.nS)):
                    tally.claim(LF_AUT, is_bijection_of(Om, Oset, lambda w: tuple(pi[s] for s in w)), f"{w0} {label}")
        if automorphisms:
            done.append(f"{len(automorphisms)} automorphisms")
        if not M.involutive:
            rev = lambda w: tuple(reversed(w))
            ctrl.append(("plain reversal of the word without inverting symbols", f"{M.name} m={m}",
                         is_bijection_of(Om, Oset, rev)))
    for (i, b) in blocks:
        fibb = fibers(M, b)
        col = {}
        idxs = [(i + t) % m for t in range(b)]
        for w in Om:
            g = M.one
            for t in idxs:
                g = M.mul(g, M.ev[w[t]])
            F = fibb[g]
            q = Fr(1, len(F))
            for blk in F:
                v = list(w)
                for t, s in zip(idxs, blk):
                    v[t] = s
                v = tuple(v)
                col[v] = col.get(v, 0) + q
        ok = set(col) == Oset and all(x == 1 for x in col.values())
        tally.claim(LF_HB_CYC if i + b > m else LF_HB, ok, f"{w0} block start {i} length {b}")
    done.append(f"heat-bath on {len(blocks)} blocks")
    # control: a canonical-form map preserves the fiber but not the uniform law
    canon = lambda w: min(fibers(M, 2)[M.mul(M.ev[w[0]], M.ev[w[1]])]) + w[2:]
    ctrl.append(("canonical refactoring of the first two symbols (perfect Forget, no Stat)", f"{M.name} m={m}",
                 is_bijection_of(Om, Oset, canon)))
    print(f"  {w0}: " + ", ".join(done))


# ---------------------------------------------------------------------------
# Proposition C2 / Remark C3
# ---------------------------------------------------------------------------

C3_AS_WRITTEN = "Remark C3 AS WRITTEN: (B, iota(B')) is exactly U_S(2r; id)"
C3_FIXED = "Remark C3 corrected: (B, iota(B')) is exactly Q_{2r,r}; TV to U_S(2r;id) = TV(U,Q_{2r,r})"
C2_EXCH = "Proposition C2: (B, B') is exchangeable"
C2_REASON = "Section 5 reason AS WRITTEN: (B, B') is uniform on pairs of words with equal product"
C2_HYB = "Proposition C2: T(F'(h)) = (F'(h), F(h)) in law for T(X) = (X, F(eval X))"
C2_FWD = "Proposition C2: e_1 <= e_0 + e_2 (all tests)"
C2_BWD = "Proposition C2: e_0 <= e_1 and e_2 <= 2 e_1 (all tests)"
C2_EQ = "Reviewer's remark: against unbounded tests e_1 = e_0 exactly"


def c3_check(M, r, tally, cnt, lines):
    pos = symbol_positions(M)
    tilde = [pos[M.inv[x]] for x in M.ev]
    fib = fibers(M, r)
    N = M.nS ** r
    law = {}
    pair = {}
    for b, h in iter_words(M, r):
        F = fib[h]
        q = Fr(1, N * len(F))
        for bp in F:
            pair[(b, bp)] = q
            w = b + tuple(tilde[s] for s in reversed(bp))
            law[w] = law.get(w, 0) + q
    idw = identity_words(M, 2 * r)
    U = {w: Fr(1, len(idw)) for w in idw}
    res = literal_case(M, 2 * r, r, keep=True)
    tvU = tv_dict(law, U)
    rhs, _ = M.tv_rhs(cnt, 2 * r, r)
    w = f"{M.name} r={r}"
    tally.claim(C3_AS_WRITTEN, tvU == 0, f"{w}: TV((B,iota(B')), U_S({2 * r};id)) = {fs(tvU)}")
    tally.claim(C3_FIXED, law == res["Q"] and res["qfail"] == 0 and tvU == rhs, w)
    exch = all(pair.get((bp, b)) == q for (b, bp), q in pair.items())
    tally.claim(C2_EXCH, exch, w)
    vals = set(pair.values())
    tally.claim(C2_REASON, len(vals) == 1, f"{w}: pair masses range over {sorted(fs(v) for v in vals)}")
    lines.append(f"  {w}: TV((B,iota(B')), U_S({2 * r};id)) = {fs(tvU)};  equals Q_(2r,r) exactly: {law == res['Q']};  "
                 f"(B,B') exchangeable: {exch};  distinct pair masses: {sorted(fs(v) for v in vals)}")


def c2_numeric(M, r, tally, lines):
    """Proposition C2 for the class of ALL tests (advantage = total variation), several F."""
    fib = fibers(M, r)
    N = M.nS ** r
    h_of = {w: g for w, g in iter_words(M, r)}
    p_r = {h: Fr(len(v), N) for h, v in fib.items()}
    unif = {w: Fr(1, N) for w in h_of}
    ideal = {(b, bp): Fr(1, N * len(fib[h])) for h in fib for b in fib[h] for bp in fib[h]}
    gen = lcg(2026)
    variants = []
    variants.append(("canonical word (deterministic)", {h: {v[0]: Fr(1)} for h, v in fib.items()}))
    variants.append(("exact uniform completion", {h: {x: Fr(1, len(v)) for x in v} for h, v in fib.items()}))
    variants.append(("1/2 canonical + 1/2 uniform",
                     {h: {x: Fr(1, 2 * len(v)) + (Fr(1, 2) if x == v[0] else 0) for x in v} for h, v in fib.items()}))
    variants.append(("uniform on first half of each fiber",
                     {h: {x: Fr(1, (len(v) + 1) // 2) for x in v[:(len(v) + 1) // 2]} for h, v in fib.items()}))
    for t in range(3):
        F = {}
        for h, v in fib.items():
            wts = [next(gen) % 4 for _ in v]
            if sum(wts) == 0:
                wts[0] = 1
            F[h] = {x: Fr(a, sum(wts)) for x, a in zip(v, wts) if a}
        variants.append((f"arbitrary weights #{t + 1}", F))
    for name, F in variants:
        margF = {x: p_r[h] * q for h in F for x, q in F[h].items()}                       # law of F(h), h ~ p_r
        BF = {(b, y): unif[b] * q for b in h_of for y, q in F[h_of[b]].items()}            # (B, F(h))
        FF = {(x, y): p_r[h] * qx * qy for h in F for x, qx in F[h].items() for y, qy in F[h].items()}
        TF = {(x, y): px * q for x, px in margF.items() for y, q in F[h_of[x]].items()}    # T applied to F'(h)
        e0 = tv_dict(margF, unif)
        e1 = tv_dict(BF, ideal)
        e2 = tv_dict(FF, ideal)
        w = f"{M.name} r={r} F={name}"
        tally.claim(C2_HYB, TF == FF, w)
        tally.claim(C2_FWD, e1 <= e0 + e2, w)
        tally.claim(C2_BWD, e0 <= e1 and e2 <= 2 * e1, w)
        tally.claim(C2_EQ, e1 == e0, w)
        lines.append(f"  {M.name} r={r}  F = {name}:  e_0={fs(e0)}  e_1={fs(e1)}  e_2={fs(e2)}")


# ---------------------------------------------------------------------------
# Lemma H, Corollary H1, Lemma P, Theorem C
# ---------------------------------------------------------------------------

LH_FWD = "Lemma H: e_HB <= e_Stat + e_Forget"
LH_BWD = "Lemma H: e_Stat <= e_HB and e_Forget <= 2 e_HB"
LH_SPECIAL = "Lemma H (sentences after the proof): special kernels have the stated e_1, e_2"
LH1 = "Corollary H1: R = M^T o Can o eval has e_2 = 0 and e_1 = TV(M^T(Can), U)"
LP_EXIT = "Lemma P (1): Pr_mu0[exists t <= T: X_t not in A] <= C T Phi(A)"
LP_ADV = "Lemma P (1): |Pr[X_T in A] - pi(A)| >= pi(A^c) - C T Phi(A)"
LP_INV = "Lemma P (2): invariant I gives Pr[I(X_T) in Z] = mu_0(I in Z)"
TC = "Theorem C: |adv_D(Samp,U) - adv_D(Samp,Q)| <= TV(U,Q)"


def row_tv(a, b):
    return sum(abs(x - y) for x, y in zip(a, b)) / 2


def lemma_h(M, r, g, tally, lines):
    Om = fibers(M, r)[g]
    n = len(Om)
    posw = {w: i for i, w in enumerate(Om)}
    U = [Fr(1, n)] * n
    c = conj_table(M, symbol_positions(M))

    def perm_kernel(f):
        K = [[Fr(0)] * n for _ in range(n)]
        for i, w in enumerate(Om):
            K[i][posw[f(w)]] = Fr(1)
        return K
    sig = [lambda w, i=i: w[:i] + (w[i + 1], c[w[i]][w[i + 1]]) + w[i + 2:] for i in range(r - 1)]
    kernels = [("exact heat-bath", [U[:] for _ in range(n)]),
               ("Hurwitz move sigma_1 (bijection)", perm_kernel(sig[0])),
               ("constant canonical word", [[Fr(1) if j == 0 else Fr(0) for j in range(n)] for _ in range(n)])]
    lazy = [[Fr(0)] * n for _ in range(n)]
    for i, w in enumerate(Om):
        lazy[i][i] += Fr(1, 2)
        for f in sig:
            lazy[i][posw[f(w)]] += Fr(1, 2 * len(sig))
    kernels.append(("lazy random Hurwitz move", lazy))
    kernels.append(("1/2 canonical + 1/2 heat-bath",
                    [[Fr(1, 2 * n) + (Fr(1, 2) if j == 0 else 0) for j in range(n)] for _ in range(n)]))
    gen = lcg(77)
    for t in range(4):
        K = []
        for i in range(n):
            wts = [next(gen) % 4 for _ in range(n)]
            wts[i] += 1
            K.append([Fr(a, sum(wts)) for a in wts])
        kernels.append((f"arbitrary kernel #{t + 1}", K))
    for name, K in kernels:
        mix = [sum(K[i][j] for i in range(n)) / n for j in range(n)]       # law of R(B*)
        e1 = row_tv(mix, U)
        e2 = max(row_tv(K[i], K[j]) for i in range(n) for j in range(i + 1, n))
        ehb = max(row_tv(K[i], U) for i in range(n))
        tally.claim(LH_FWD, ehb <= e1 + e2, name)
        tally.claim(LH_BWD, e1 <= ehb and e2 <= 2 * ehb, name)
        if name.startswith("exact"):
            tally.claim(LH_SPECIAL, e1 == 0 and e2 == 0, name)
        if name.startswith("Hurwitz"):
            tally.claim(LH_SPECIAL, e1 == 0 and e2 == 1, name)
        if name.startswith("constant"):
            tally.claim(LH_SPECIAL, e2 == 0 and e1 == 1 - Fr(1, n), name)
        lines.append(f"  |Omega|={n}  R = {name}:  e_Stat={fs(e1)}  e_Forget={fs(e2)}  e_HB={fs(ehb)}")
    # Corollary H1 with M = lazy random Hurwitz move (doubly stochastic, so it preserves U)
    assert all(sum(lazy[i][j] for i in range(n)) == 1 for j in range(n))
    orbits = []
    seen = set()
    for i in range(n):
        if i in seen:
            continue
        comp = {i}
        stack = [i]
        while stack:
            x = stack.pop()
            for f in sig:
                y = posw[f(Om[x])]
                if y not in comp:
                    comp.add(y)
                    stack.append(y)
        seen |= comp
        orbits.append(sorted(comp))
    # R(B) = M^T(Can(eval(B))): Can(eval(B)) is the same word for every B of the fiber
    can_of = {posw[min(fibers(M, r)[eval_word(M, B)])] for B in Om}
    can = min(can_of)
    big = max(orbits, key=len)
    for label, start in (("Can = first word of the fiber", can), ("Can' = a word in a largest Hurwitz orbit", big[0])):
        row = [Fr(1) if j == start else Fr(0) for j in range(n)]
        traj = []
        for T in range(0, 41):
            if T in (0, 1, 2, 5, 10, 20, 40):
                rows_R = [row for _ in Om]                 # the kernel R: one identical row per B
                e2 = max(row_tv(rows_R[i], rows_R[j]) for i in range(n) for j in range(i + 1, n))
                mixR = [sum(rr[j] for rr in rows_R) / n for j in range(n)]
                e1 = row_tv(mixR, U)
                traj.append((T, e1))
                tally.claim(LH1, len(can_of) == 1 and e2 == 0 and e1 == row_tv(row, U), f"{label} T={T}")
            row = [sum(row[i] * lazy[i][j] for i in range(n)) for j in range(n)]
        size = len(next(o for o in orbits if start in o))
        lines.append(f"  Corollary H1, M = lazy random Hurwitz move, {label} (orbit size {size}): e_Forget = 0, e_Stat(T) = "
                     + ", ".join(f"T={T}: {float(e):.4f}" for T, e in traj) + f"  (limit 1 - {size}/{n})")
    lines.append(f"  Hurwitz orbits on this fiber have sizes {sorted(len(o) for o in orbits)}: the orbit label is an invariant "
                 f"in the sense of Lemma P (2), and pure Hurwitz moves do not pseudo-mix from any point start here")


def solve_stationary(P):
    n = len(P)
    A = [[P[i][j] - (1 if i == j else 0) for i in range(n)] + [Fr(0)] for j in range(n)]
    A[-1] = [Fr(1)] * n + [Fr(1)]
    for col in range(n):
        piv = next(rr for rr in range(col, n) if A[rr][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        f = A[col][col]
        A[col] = [x / f for x in A[col]]
        for rr in range(n):
            if rr != col and A[rr][col] != 0:
                f = A[rr][col]
                A[rr] = [x - f * y for x, y in zip(A[rr], A[col])]
    return [A[i][n] for i in range(n)]


def lemma_p(tally, lines):
    gen = lcg(4242)

    def chain(n):
        P = []
        for i in range(n):
            wts = [next(gen) % 5 for _ in range(n)]
            wts[(i + 1) % n] += 1          # a directed cycle keeps it irreducible
            P.append([Fr(a, sum(wts)) for a in wts])
        return P

    def run(P, pi, name):
        n = len(P)
        assert all(sum(pi[i] * P[i][j] for i in range(n)) == pi[j] for j in range(n)) and sum(pi) == 1
        rev = all(pi[i] * P[i][j] == pi[j] * P[j][i] for i in range(n) for j in range(n))
        ntests = 0
        for mask in range(1, (1 << n) - 1):
            A = [i for i in range(n) if (mask >> i) & 1]
            piA = sum(pi[i] for i in A)
            if piA == 0:
                continue
            inA = [((mask >> i) & 1) for i in range(n)]
            phi = sum(pi[i] * P[i][j] for i in A for j in range(n) if not inA[j]) / piA
            starts = [([pi[i] / piA if inA[i] else Fr(0) for i in range(n)], Fr(1))]
            for x in A:
                if pi[x] > 0:
                    starts.append(([Fr(1) if i == x else Fr(0) for i in range(n)], piA / pi[x]))
            for mu0, C in starts:
                mu = mu0[:]
                killed = mu0[:]
                for T in range(1, 7):
                    mu = [sum(mu[i] * P[i][j] for i in range(n)) for j in range(n)]
                    killed = [sum(killed[i] * P[i][j] for i in A) if inA[j] else Fr(0) for j in range(n)]
                    exit_prob = 1 - sum(killed)
                    out_T = sum(mu[j] for j in range(n) if not inA[j])
                    tally.claim(LP_EXIT, out_T <= exit_prob <= C * T * phi, f"{name} A={A} T={T}")
                    tally.claim(LP_ADV, abs((1 - out_T) - piA) >= (1 - piA) - C * T * phi, f"{name} A={A} T={T}")
                    ntests += 1
        lines.append(f"  {name}: {n} states, reversible={rev}, {ntests} (A, mu_0, T) triples checked")

    P1 = chain(6)
    run(P1, solve_stationary(P1), "irreducible non-reversible chain")
    Pa, Pb = chain(3), chain(3)
    P2 = [row + [Fr(0)] * 3 for row in Pa] + [[Fr(0)] * 3 + row for row in Pb]
    pa, pb = solve_stationary(Pa), solve_stationary(Pb)
    run(P2, [x / 3 for x in pa] + [2 * x / 3 for x in pb], "reducible chain (two closed classes), pi = 1/3,2/3 mixture")
    # invariant: the class label
    for x in range(6):
        mu = [Fr(1) if i == x else Fr(0) for i in range(6)]
        for T in range(1, 6):
            mu = [sum(mu[i] * P2[i][j] for i in range(6)) for j in range(6)]
            tally.claim(LP_INV, sum(mu[:3]) == (1 if x < 3 else 0), f"start {x} T={T}")


def theorem_c(M, m, r, res, tally, lines):
    """Mirror sampler Samp = (W_1, iota(W_1)) and a few arbitrary tests D."""
    k = m - r
    pos = symbol_positions(M)
    tilde = [pos[M.inv[x]] for x in M.ev]
    idw = identity_words(M, m)
    U = Fr(1, len(idw))
    Q = res["Q"]
    samp = {}
    for w1, _ in iter_words(M, k):
        samp[w1 + tuple(tilde[s] for s in reversed(w1))] = Fr(1, M.nS ** k)
    tv = res["tv"]
    gen = lcg(99)
    bits = {w: [next(gen) % 2 for _ in range(5)] for w in idw}
    tests = [("mirror test w_2 = iota(w_1)", lambda w: 1 if w in samp else 0)]
    tests += [(f"arbitrary test #{t + 1}", lambda w, t=t: bits[w][t]) for t in range(5)]
    for name, D in tests:
        pU = sum(U for w in idw if D(w))
        pQ = sum(q for w, q in Q.items() if D(w))
        pS = sum(q for w, q in samp.items() if D(w))
        tally.claim(TC, abs(abs(pS - pU) - abs(pS - pQ)) <= tv, f"{M.name} ({m},{r}) {name}")
        if name.startswith("mirror"):
            lines.append(f"  {M.name} (m,r)=({m},{r}) mirror control: adv vs U = {fs(abs(pS - pU))}, "
                         f"adv vs Q (the PF game) = {fs(abs(pS - pQ))}, TV(U,Q) = {fs(tv)}")


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def describe(M, tally):
    extra = ""
    if M.involutive:
        H = M.subgroup([M.mul(x, y) for x in M.ev for y in M.ev])
        ok = frozenset(H) == M.G0 and M.n // len(M.G0) in (1, 2)
        tally.claim(DEF_INV, ok, M.name)
        extra = f"; <ev(s)ev(t)> = G_0, index {M.n // len(M.G0)}: {ok}"
    print(f"  {M.name}: |S|={M.nS} |G|={M.n} |G_0|={len(M.G0)} period={M.period} "
          f"symmetric={M.symmetric} involutions={M.involutive}; G_0 normal checked on {M.normal_checked}{extra}")


def dense_onset(M, cnt, Kmax, p_id=None):
    """Least even m with theta_m = |G_0| p_m(id) - 1 <= eps^2, theta from p_m(id) directly."""
    G0 = len(M.G0)
    out = []
    for e2 in (Fr(1, 4), Fr(1, 100), Fr(1, 10000)):
        onset = None
        for m in range(0, Kmax + 1, 2):
            pid = p_id(m) if p_id else Fr(cnt[m][0], M.nS ** m)
            if pid > 0 and G0 * pid - 1 <= e2:
                onset = m
                break
        lower = 2 * math.log(G0 / (1 + float(e2))) / math.log(M.nS) if M.nS > 1 else 0.0
        out.append((e2, onset, lower))
    return out


def free_move_wording(M, m):
    """definitions.md, 'Free moves': '... without increasing any distinguisher's advantage'.  Lemma F itself only
    states adv_D(M(X), U) = adv_{D o M}(X, U).  Example: X = U conditioned on the last symbol being symbol 0,
    D = [first symbol is symbol 0], M = the rotation that brings the last symbol to the front."""
    Om = identity_words(M, m)
    X = [w for w in Om if w[-1] == 0]
    pU = Fr(sum(1 for w in Om if w[0] == 0), len(Om))
    pX = Fr(sum(1 for w in X if w[0] == 0), len(X))
    pMX = Fr(sum(1 for w in X if (w[-1:] + w[:-1])[0] == 0), len(X))
    return abs(pX - pU), abs(pMX - pU)


def main():
    quick = "--quick" in sys.argv
    tally = Tally()
    ctrl = []
    print(f"R1_check.py  (python {sys.version.split()[0]}; quick={quick})")
    assert pmul(cyc(3, (0, 1, 2)), cyc(3, (0, 1)))[0] == 2          # right factor acts first
    assert all(pmul(p, pinv(p)) == (0, 1, 2, 3) for p in [cyc(4, (0, 1, 2)), cyc(4, (0, 1, 2, 3))])

    # ------------------------------------------------------------------ A
    print("\n== A. models (G_0 = normal closure of {ev(s)^-1 ev(t)}, a = ev(first symbol)) ==")
    e3, e4, e5 = (0, 1, 2), (0, 1, 2, 3), (0, 1, 2, 3, 4)
    S = {n: Model(f"S_{n} all transpositions", tuple(range(n)), pmul,
                  [cyc(n, (i, j)) for i in range(n) for j in range(i + 1, n)]) for n in (2, 3, 4, 5)}
    F2 = {n: Model(f"F_2^{n} unit vectors", frozenset(), lambda a, b: a ^ b,
                   [frozenset([i]) for i in range(n)]) for n in (1, 3, 4)}
    GL = {n: Model(f"GL_{n}(F_2) transvections", tuple(1 << j for j in range(n)), gl_mul, transvections(n))
          for n in (2, 3)}
    for n in (2, 3):
        lib = GL[n].ev
        assert len(lib) == {2: 3, 3: 21}[n] and GL[n].n == {2: 6, 3: 168}[n]
        assert all(gl_mul(x, y) == gl_naive_mul(x, y) for x in lib for y in lib)
        assert all(gl_mul(x, y) == gl_naive_mul(x, y) for x in GL[n].elems[::5] for y in GL[n].elems[::7])
    three_cycles = sorted({cyc(4, c) for c in [(0, 1, 2), (0, 2, 1), (0, 1, 3), (0, 3, 1),
                                              (0, 2, 3), (0, 3, 2), (1, 2, 3), (1, 3, 2)]})
    A4all = Model("A_4 all eight 3-cycles [symmetric, not involutions]", e4, pmul, three_cycles)
    a4_class = sorted({pmul(pmul(g, cyc(4, (0, 1, 2))), pinv(g)) for g in A4all.elems})
    assert len(a4_class) == 4 and all(pinv(x) not in a4_class for x in a4_class)
    S3ns = Model("S_3 {(0 1 2),(0 1)} [not symmetric]", e3, pmul, [cyc(3, (0, 1, 2)), cyc(3, (0, 1))])
    A4three = Model("A_4 three 3-cycles of one class [not symmetric]", e4, pmul, a4_class[:3])
    Z9 = Model("Z_9 {1,4} [not symmetric]", 0, lambda a, b: (a + b) % 9, [1, 4])
    Z12 = Model("Z_12 {1,5} [not symmetric]", 0, lambda a, b: (a + b) % 12, [1, 5])
    Z11 = Model("Z_11 {1,2} [not symmetric]", 0, lambda a, b: (a + b) % 11, [1, 2])
    S3rep = Model("S_3 symbols [(0 1),(0 1),(0 2),(1 2)] [repeated symbol]", e3, pmul,
                  [cyc(3, (0, 1)), cyc(3, (0, 1)), cyc(3, (0, 2)), cyc(3, (1, 2))])
    S3lazy = Model("S_3 {id,(0 1),(0 1 2)} [identity symbol, not symmetric]", e3, pmul,
                   [e3, cyc(3, (0, 1)), cyc(3, (0, 1, 2))])
    S4ns = Model("S_4 {(0 1 2 3),(0 1)} [not symmetric]", e4, pmul, [cyc(4, (0, 1, 2, 3)), cyc(4, (0, 1))])
    A5ns = Model("A_5 {(0 1 2 3 4),(0 1 2)} [not symmetric]", e5, pmul, [cyc(5, (0, 1, 2, 3, 4)), cyc(5, (0, 1, 2))])
    A4cls = Model("A_4 full class of (0 1 2) [conjugation-closed, not symmetric]", e4, pmul, a4_class)
    # (model, literal cases printed, every (m, r) with m <= mmax run silently)
    NS = [(S3ns, [(5, 2), (6, 3)], 9), (A4three, [(3, 1), (6, 3)], 9), (Z9, [(3, 1), (6, 3), (9, 4)], 12),
          (Z12, [(4, 2), (8, 3), (8, 4)], 12), (Z11, [(6, 3), (11, 5)], 12), (S4ns, [(6, 3), (8, 4)], 10),
          (A5ns, [(6, 3), (8, 4), (10, 5)], 10), (S3lazy, [(4, 2)], 7), (A4cls, [(6, 3)], 6),
          (A4all, [(4, 2), (5, 2)], 5), (S3rep, [(4, 2)], 6)]
    core = [S[2], S[3], S[4], S[5], F2[1], F2[3], F2[4], GL[2], GL[3]]
    for M in core + [x[0] for x in NS]:
        describe(M, tally)

    # ------------------------------------------------------------------ formula grid (run first: B uses its tables)
    plan = {S[2].name: (12, 8), S[3].name: (12, 8), S[4].name: (14, 8), S[5].name: (12, 5),
            F2[1].name: (8, 8), F2[3].name: (14, 8), F2[4].name: (14, 8), GL[2].name: (10, 8), GL[3].name: (10, 4)}
    info = {}
    for M in core:
        K, J3 = plan[M.name]
        info[M.name] = formula_battery(M, K, J3, tally)
    for M, _, _ in NS:
        info[M.name] = formula_battery(M, 12, 8, tally)

    # ------------------------------------------------------------------ B
    print("\n== B. literal enumeration of U_S(m;id) and Q_(m,r) against the formula ==")
    print("  -- the cases requested in the review brief (none is in the author's literal list) --")
    req = [(S[4], [(6, 1), (6, 5)]), (S[5], [(4, 2)]), (F2[4], [(6, 2)]), (GL[3], [(3, 1), (3, 2)])]
    for M, cases in req:
        literal_battery(M, info[M.name]["cnt"], info[M.name]["st"], cases, tally)
    print("  -- further literal cases, symmetric involution libraries (the author's 'selected exact values') --")
    more = [(S[3], [(4, 2)]), (S[4], [(4, 1), (4, 2), (6, 3)]), (F2[3], [(6, 3)]), (GL[3], [(4, 2)])]
    if not quick:
        more.append((S[5], [(6, 3)]))
    kept = {}
    for M, cases in more:
        kept[M.name] = literal_battery(M, info[M.name]["cnt"], info[M.name]["st"], cases, tally, keep=True)
    silent = [(S[2], 8), (S[3], 7), (S[4], 6), (S[5], 4), (F2[1], 8), (F2[3], 8), (F2[4], 6), (GL[2], 7), (GL[3], 3)]
    nsil = 0
    for M, mmax in silent:
        cases = [(m, r) for m in range(1, mmax + 1) for r in range(0, m + 1)]
        literal_battery(M, info[M.name]["cnt"], info[M.name]["st"], cases, tally, verbose=False)
        nsil += len(cases)
    print(f"  -- plus every (m, r), m <= mmax, 0 <= r <= m, on the nine core models, not printed: {nsil} pairs --")
    print("  -- libraries that are not symmetric and/or not made of involutions --")
    nsil = 0
    for M, cases, mmax in NS:
        literal_battery(M, info[M.name]["cnt"], info[M.name]["st"], cases, tally)
        cases = [(m, r) for m in range(1, mmax + 1) for r in range(0, m + 1)]
        literal_battery(M, info[M.name]["cnt"], info[M.name]["st"], cases, tally, verbose=False)
        nsil += len(cases)
    print(f"  -- plus every (m, r), m <= mmax (5 to 12), on these eleven libraries, not printed: {nsil} pairs --")

    print("\n  Lemma 3 return identity |G_0| p_2j(id) - 1 = chi_j^2 for j = 1, 2 (p_2j(id) is also the literal count")
    print("  of identity words wherever m = 2j was enumerated above):")
    for M in [S[4], S[5], F2[4], GL[3]] + [x[0] for x in NS]:
        cnt, st = info[M.name]["cnt"], info[M.name]["st"]
        parts = []
        for j in (1, 2):
            if M.one in M.coset(2 * j):
                lhs = Fr(len(M.G0) * cnt[2 * j][0], M.nS ** (2 * j)) - 1
                parts.append(f"j={j}: {fs(lhs)} vs chi_j^2 = {fs(st[j]['chi2'])} ({'equal' if lhs == st[j]['chi2'] else 'DIFFERENT'})")
            else:
                parts.append(f"j={j}: id not in C_{2 * j}, chi_j^2 = {fs(st[j]['chi2'])}")
        print(f"    {M.name}, nu symmetric: {M.symmetric}:  " + ";  ".join(parts))

    # ------------------------------------------------------------------ C
    print("\n== C. formula-level grid: every m <= K with p_m(id) > 0, every 0 <= r <= m; Lemma 3 for all splits j1 + j2 <= J ==")
    for M in core + [x[0] for x in NS]:
        K = len(info[M.name]["cnt"]) - 1
        print(f"  {M.name}: K={K}; max of TV/bound(ii) at r = m/2, m >= 4: {info[M.name]['tight']:.4f}")
    perms = sorted(S[4].elems)
    libs = [[x] for x in perms] + [[perms[i], perms[j]] for i in range(24) for j in range(i + 1, 24)]
    triples = [[perms[i], perms[j], perms[t]] for i in range(24) for j in range(i + 1, 24) for t in range(j + 1, 24)]
    libs += triples[::11]
    libs += [[perms[i], perms[i], perms[j]] for i in range(1, 24, 3) for j in range(2, 24, 5) if i != j]
    props = Counter()
    sweep = Tally()
    ns_theta = [0, 0]
    for n_lib, lib in enumerate(libs):
        M = Model(f"sweep#{n_lib}", e4, pmul, lib)
        props[(M.symmetric, M.involutive, M.period)] += 1
        inf = formula_battery(M, 6, 4, sweep)
        cases = [(m, r) for m in range(1, 5) for r in range(0, m + 1)]
        literal_battery(M, inf["cnt"], inf["st"], cases, sweep, verbose=False)
        if not M.symmetric:
            for m in (2, 4, 6):
                if inf["cnt"][m][0] > 0:
                    ns_theta[0] += 1
                    theta = Fr(len(M.G0) * inf["cnt"][m][0], M.nS ** m) - 1
                    if M.nS ** (m // 2) * (1 + theta) < len(M.G0):
                        ns_theta[1] += 1
        for key in [x for x in _FIB if x[0] == M.name]:
            del _FIB[key]
        for key in [x for x in _IDW if x[0] == M.name]:
            del _IDW[key]
    nfail = sum(f for _, f in sweep.stat.values())
    npass = sum(p for p, _ in sweep.stat.values())
    print(f"  sweep over {len(libs)} libraries of 1-3 permutations of 4 points (identity symbol and repeated symbols allowed),")
    print(f"    formula grid m <= 6 and literal enumeration m <= 4: {npass} checks passed, {nfail} failed")
    print("    libraries by (nu symmetric, involutions, period): " + ", ".join(f"{k}: {v}" for k, v in sorted(props.items())))
    for label in sweep.order:
        p, f = sweep.stat[label]
        if label not in tally.stat:
            tally.stat[label] = [0, 0]
            tally.order.append(label)
        tally.stat[label][0] += p
        tally.stat[label][1] += f
    tally.failures += sweep.failures
    print("  where symmetry is needed (controls, not claims of the file):")
    print(f"    Proposition N's second display with theta_m in place of chi_(m/2)^2, non-symmetric sweep libraries: "
          f"|S|^(m/2)(1+theta_m) >= |G_0| fails in {ns_theta[1]} of {ns_theta[0]} (library, even m) pairs")
    c11, s11 = info[Z11.name]["cnt"], info[Z11.name]["st"]
    th6 = Fr(11 * c11[6][0], 2 ** 6) - 1
    print(f"    Z_11 {{1,2}}, m = 6: theta_6 = {fs(th6)} <= 1/4 although chi_3^2 = {fs(s11[3]['chi2'])}; "
          f"|S|^3 (1 + theta_6) = {fs(8 * (1 + th6))} < |G_0| = 11, and 6 < 2 ln(11/1.25)/ln 2 = {2 * math.log(11 / 1.25) / math.log(2):.3f}")

    # ------------------------------------------------------------------ D
    print("\n== D. Lemma F: maps claimed to preserve U_S(m;id), checked on the literal set of identity words ==")
    inner = lambda M: [(f"conj by element #{i}", (lambda x, g=g, M=M: M.mul(M.mul(g, x), M.inv[g])))
                       for i, g in enumerate(M.elems)]
    lemma_f(S[4], 4, tally, ctrl, [(i, b) for b in (1, 2, 3) for i in range(4)], inner(S[4]))
    lemma_f(S[4], 6, tally, ctrl, [(i, b) for b in (2, 3) for i in range(6)], inner(S[4])[:8])
    lemma_f(F2[3], 6, tally, ctrl, [(i, b) for b in (2, 3, 4) for i in range(6)],
            [("coordinate 3-cycle", lambda v: frozenset((i + 1) % 3 for i in v)),
             ("coordinate swap", lambda v: frozenset({0: 1, 1: 0, 2: 2}[i] for i in v))])
    lemma_f(GL[3], 3, tally, ctrl, [(i, 2) for i in range(3)],
            [("inverse transpose", lambda x: gl_transpose(GL[3].inv[x]))] + inner(GL[3])[:6])
    lemma_f(A4cls, 6, tally, ctrl, [(i, b) for b in (2, 3) for i in range(6)], inner(A4cls))
    lemma_f(A4all, 4, tally, ctrl, [(i, b) for b in (2, 3) for i in range(4)], inner(A4all))
    lemma_f(A5ns, 8, tally, ctrl, [(i, b) for b in (2, 3) for i in range(8)])
    lemma_f(A4three, 6, tally, ctrl, [(i, b) for b in (2, 3) for i in range(6)])
    lemma_f(S3rep, 4, tally, ctrl, [(i, b) for b in (1, 2) for i in range(4)])
    print("  negative controls (maps that are NOT in the list of Lemma F):")
    for kind in dict.fromkeys(k for k, _, _ in ctrl):
        bad = [mod for k, mod, okk in ctrl if k == kind and not okk]
        good = [mod for k, mod, okk in ctrl if k == kind and okk]
        print(f"    {kind}: fails to be a bijection of Omega on {len(bad)} of {len(bad) + len(good)} cases"
              + (f" (it is one on: {'; '.join(good)})" if good else ""))
    a0, a1 = free_move_wording(S[4], 4)
    print(f"  wording of definitions.md ('without increasing any distinguisher's advantage'): S_4, m=4, X = U given last "
          f"symbol (0 1),\n    D = [first symbol is (0 1)], M = rotation: adv_D(X,U) = {fs(a0)} but adv_D(M(X),U) = {fs(a1)}; "
          f"Lemma F as stated (adv_D(M(X),U) = adv_(D o M)(X,U)) is unaffected")

    # ------------------------------------------------------------------ E
    print("\n== E. Proposition C2 and Remark C3 (literal joint laws) ==")
    lines = []
    for M, r in [(S[3], 2), (S[4], 2), (S[4], 3), (F2[3], 3), (GL[3], 2), (A4all, 2)]:
        c3_check(M, r, tally, info[M.name]["cnt"], lines)
    for M, r in [(S[4], 2), (S[4], 3), (A4all, 2)]:
        c2_numeric(M, r, tally, lines)
    print("\n".join(lines))

    # ------------------------------------------------------------------ F
    print("\n== F. Theorem C, Lemma H, Corollary H1, Lemma P (exact, small) ==")
    lines = []
    theorem_c(S[4], 4, 2, kept[S[4].name][(4, 2)], tally, lines)
    theorem_c(S[4], 6, 3, kept[S[4].name][(6, 3)], tally, lines)
    lemma_h(S[4], 3, cyc(4, (0, 1)), tally, lines)
    lemma_p(tally, lines)
    print("\n".join(lines))

    # ------------------------------------------------------------------ G
    print("\n== G. numbers of sections 5-6 of c-dense.md recomputed ==")
    sel = [(S[3], 4, 2), (S[4], 4, 2), (S[4], 4, 1), (S[4], 6, 3), (F2[3], 6, 3), (GL[3], 4, 2)]
    print("  selected exact values (formula; each also confirmed literally in B): "
          + "; ".join(f"{M.name.split()[0]} ({m},{r}): {fs(M.tv_rhs(info[M.name]['cnt'], m, r)[0])}" for M, m, r in sel))
    print("  mandatory counts |Omega_S(m;id)| (literal): "
          + ", ".join(f"{M.name.split()[0]} m={m}: {len(identity_words(M, m))}" for M, m in [(S[3], 4), (S[4], 4), (S[4], 6)]))
    side = []
    S6 = Model("S_6 all transpositions", tuple(range(6)), pmul, [cyc(6, (i, j)) for i in range(6) for j in range(i + 1, 6)])
    F6 = Model("F_2^6 unit vectors", frozenset(), lambda a, b: a ^ b, [frozenset([i]) for i in range(6)])
    F10 = Model("F_2^10 unit vectors", frozenset(), lambda a, b: a ^ b, [frozenset([i]) for i in range(10)])
    for M in (S6, F6, F10):
        describe(M, tally)
    table = [(S[4], 14), (S[5], 20), (S6, 28), (F6, 30), (F10, 54), (GL[3], 16)]
    for M, K in table:
        cnt = M.word_counts(K)
        st = [M.stats(cnt, j) for j in range(K // 2 + 1)]
        if M in (S6, F6, F10):
            for j in range(K // 2 + 1):
                tally.claim(L3_RET, Fr(len(M.G0) * cnt[2 * j][0], M.nS ** (2 * j)) - 1 == st[j]["chi2"], f"{M.name} j={j}")
                tally.claim(PROPN, M.nS ** j >= st[j]["supp"] and st[j]["supp"] * (1 + st[j]["chi2"]) >= len(M.G0), M.name)
                if j:
                    tally.claim(L4, st[j]["chi2"] <= st[j - 1]["chi2"], M.name)
            for m in range(2, K + 1, 2):
                r = m // 2
                tv, conv = M.tv_rhs(cnt, m, r)
                tally.claim(L1_CONV, conv, M.name)
                if st[r]["eps"] < 1:
                    tally.claim(T1_TV, tv <= st[r]["eps"] / (1 - st[r]["eps"]), f"{M.name} m={m}")
                l2_bounds(tally, tv, st[r], st[r], f"{M.name} m={m} r={r}")
        on = dense_onset(M, cnt, K)
        print(f"  dense onset {M.name}: " + "; ".join(f"eps^2={fs(e2)}: m={o}" for e2, o, _ in on)
              + f"; counting bound at 1/4 (float): {on[0][2]:.4f}")
        if M.name.startswith("S_"):
            # side remark: chi_j^2 >= (N-1)^2 ((N-3)/(N-1))^(2j) for all transpositions of S_N (checked exactly here)
            N = len(M.one)
            okb = all(st[j]["chi2"] >= (N - 1) ** 2 * Fr(N - 3, N - 1) ** (2 * j) for j in range(1, K // 2 + 1))
            need = next(m for m in range(2, 400, 2) if (N - 1) ** 2 * Fr(N - 3, N - 1) ** m <= Fr(1, 4))
            side.append(f"{M.name}: chi_j^2 >= (N-1)^2 ((N-3)/(N-1))^(2j) for all j <= {K // 2}: {okb}; "
                        f"this alone forces theta_m <= 1/4 only for m >= {need}")
    if not quick:
        G4 = Model("GL_4(F_2) transvections", tuple(1 << j for j in range(4)), gl_mul, transvections(4))
        assert G4.nS == 105 and G4.n == 20160
        assert all(gl_mul(x, y) == gl_naive_mul(x, y) for x in G4.ev[::3] for y in G4.ev[::4])
        describe(G4, tally)
        K = 10
        cnt = G4.word_counts(K)
        st = [G4.stats(cnt, j) for j in range(K + 1)]
        conv_id = lambda m: Fr(sum(cnt[m // 2][i] * cnt[m // 2][G4.inv_i[i]] for i in range(G4.n)), G4.nS ** m)
        for j in range(K + 1):
            tally.claim(L3_RET, len(G4.G0) * conv_id(2 * j) - 1 == st[j]["chi2"], f"GL_4 j={j}")
            tally.claim(PROPN, G4.nS ** j >= st[j]["supp"] and st[j]["supp"] * (1 + st[j]["chi2"]) >= len(G4.G0), "GL_4")
            if j:
                tally.claim(L4, st[j]["chi2"] <= st[j - 1]["chi2"], "GL_4")
        on = dense_onset(G4, cnt, 2 * K, p_id=conv_id)
        print(f"  dense onset {G4.name} (p_m(id) from p_(m/2) by the convolution identity): "
              + "; ".join(f"eps^2={fs(e2)}: m={o}" for e2, o, _ in on) + f"; counting bound at 1/4 (float): {on[0][2]:.4f}")
        p20 = conv_id(20)
        tv = sum(Fr(cnt[10][i], G4.nS ** 10) * abs(Fr(cnt[10][G4.inv_i[i]], G4.nS ** 10) / p20 - 1) for i in range(G4.n)) / 2
        b = l2_bounds(tally, tv, st[10], st[10], "GL_4 m=20 r=10")
        if st[10]["eps"] < 1:
            tally.claim(T1_TV, tv <= st[10]["eps"] / (1 - st[10]["eps"]), "GL_4 m=20 r=10")
        print(f"  GL_4(F_2), m=20, r=10: TV = {float(tv):.6e}, bound (ii) = {float(b[0]):.6e}, sharpened = {float(b[1]):.6e}")
        print("  GL_4(F_2) chi_(k+1)^2 / chi_k^2: "
              + "; ".join(f"k={j}: {float(st[j + 1]['chi2'] / st[j]['chi2']):.4f}" for j in range(0, K)) + "  (9/49 = 0.1837)")
        rank_ok = all(rank_g_minus_1(g) == L for g, L in zip(G4.elems, G4.length))
        print(f"  GL_4(F_2): word length = rank(g - 1) for all {G4.n} elements: {rank_ok}; diameter {max(G4.length)}")
    cnt3 = GL[3].word_counts(10)
    st3 = [GL[3].stats(cnt3, j) for j in range(11)]
    for n in (2, 3):
        ok = all(rank_g_minus_1(g) == L for g, L in zip(GL[n].elems, GL[n].length))
        print(f"  GL_{n}(F_2): word length = rank(g - 1) for all {GL[n].n} elements: {ok}; diameter {max(GL[n].length)}")
    print("  GL_3(F_2) chi_(k+1)^2 / chi_k^2: "
          + "; ".join(f"k={j}: {float(st3[j + 1]['chi2'] / st3[j]['chi2']):.4f}" for j in range(0, 10)) + "  (1/9 = 0.1111)")
    for line in side:
        print("  side remark, " + line)
    e = Fr(1, 2)
    print(f"  Corollary D at eps = 1/2: (eps/2 + 2 eps^2)/(1 - eps^2) = {fs((e / 2 + 2 * e * e) / (1 - e * e))} (vacuous); "
          f"sharpened form (eps/2 + eps^2)/(1 - eps^2) = {fs((e / 2 + e * e) / (1 - e * e))}")

    print("\n  Corollary N1 (FLOAT arithmetic; ln N! from the exact factorial for N <= 10^4, Stirling beyond):")

    def ln_fact(N):
        if N <= 10 ** 4:
            return math.log(math.factorial(N))
        return N * math.log(N) - N + 0.5 * math.log(2 * math.pi * N) + 1 / (12 * N)
    for N in (10, 100, 10 ** 3, 10 ** 4, 10 ** 6, 10 ** 9, 10 ** 12, 10 ** 24, 10 ** 100):
        b = 2 * (ln_fact(N) - math.log(2.5)) / math.log(N * (N - 1) / 2)
        approx = 1 - (1 - math.log(2) / 2) / math.log(N)
        cross = (f", lgamma cross-check {2 * (math.lgamma(N + 1) - math.log(2.5)) / math.log(N * (N - 1) / 2) / N:.6f}"
                 if N <= 10 ** 6 else "")
        print(f"    N=10^{len(str(N)) - 1}: m >= {b / N:.6f} N   [1 - (1 - ln2/2)/ln N = {approx:.6f}]{cross}")
    for c in (1, 2, 3):
        N = 10 ** 6
        print(f"    library of N^{c} symbols, |G_0| = N!/2, N = 10^6: m >= "
              f"{2 * (ln_fact(N) - math.log(2.5)) / (c * math.log(N)) / N:.4f} N  (limit 2/c = {2 / c:.4f})")
    for N in (4, 5, 6, 10):
        j = 0
        while 5 * (N * (N - 1) // 2) ** j < 2 * math.factorial(N):
            j += 1
        print(f"    exact integer form, N={N}: least j with C(N,2)^j >= N!/2.5 is j={j}, i.e. m >= {2 * j}")

    # ------------------------------------------------------------------ summary
    print("\n== SUMMARY (label: checks passed, checks failed) ==")
    tally.report()
    nfail = sum(f for _, f in tally.stat.values())
    npass = sum(p for p, _ in tally.stat.values())
    print(f"\n  total: {npass} checks passed, {nfail} failed")
    if tally.failures:
        print("  failed checks:")
        for label, detail in tally.failures[:12]:
            print(f"    - {label}  <<  {detail}")
    print(f"  elapsed: {time.time() - T_START:.1f} s")


if __name__ == "__main__":
    main()
