#!/usr/bin/env python3
"""Exact checks for Statement C5(ii), role u1-author-bc.

Transposition library on [N]; T = words reducible to the empty word by
deleting two adjacent equal letters and swapping adjacent disjoint letters.
delta(N,m) = 1 - |T(N,m)| / |Omega(N,m)|.

Run:  python3 -B check_c_transp.py --out check_c_transp.json

Methods (all exact, standard library only)
  A. brute-force enumeration (small N, m): identity by permutation product;
     membership in T by four independent procedures.
  B. |Omega(N,m)| by a cycle-type walk and, independently, by the character
     (content) formula.
  C. |T(N,m)| for N <= 7 (8, 9 as cross-checks) by counting closed walks in
     the right-angled Coxeter group W_N with the point-stack normal form.
  D. component decomposition: connected counts c(v,k), c_T(v,k) by a
     bivariate exponential-formula logarithm; polynomial formulas in N.
  E. tables of delta, and numerical checks of the inequalities proved in
     proof-c.md (Lemmas T6-T8, Theorem T10).
  F. the tail estimate of Lemma T9 with its crude majorant, m <= 60.
Nothing here proves a universal statement.
"""
import argparse
import itertools
import json
import math
import sys
import time
from fractions import Fraction
from math import comb, factorial


def pairs(n):
    return [(a, b) for a in range(n) for b in range(a + 1, n)]


def dfact(k):
    """(k)!! for odd k >= -1, with (-1)!! = 1."""
    r = 1
    while k > 1:
        r *= k
        k -= 2
    return r


# ----------------------------------------------------------------------------
# A. brute force
# ----------------------------------------------------------------------------

def in_T_stacks(word, P, n):
    """Point-stack normal form (Lemma T3)."""
    st = [[] for _ in range(n)]
    for i in word:
        a, b = P[i]
        if st[a] and st[b] and st[a][-1] == b and st[b][-1] == a:
            st[a].pop()
            st[b].pop()
        else:
            st[a].append(b)
            st[b].append(a)
    return not any(st)


def in_T_irreducible(word, P, dis):
    """Algorithm of Lemma T2: maintain an irreducible word."""
    x = []
    for t in word:
        j = len(x) - 1
        while j >= 0:
            if x[j] == t:
                del x[j]
                break
            if not dis[x[j]][t]:
                x.append(t)
                break
            j -= 1
        else:
            x.append(t)
    return not x


def in_T_matching(word, dis):
    """Matching criterion (Lemma T1): a perfect matching of positions with
    equal letters on matched pairs and commuting letters on crossing pairs."""
    m = len(word)
    if m % 2:
        return False
    partner = [-1] * m

    def ok_pair(i, j):
        # new pair {i<j} against all existing pairs {c<d}
        for c in range(m):
            d = partner[c]
            if d > c:
                inside = (i < c < j) + (i < d < j)
                if inside == 1 and not dis[word[i]][word[c]]:
                    return False
        return True

    def rec():
        try:
            i = partner.index(-1)
        except ValueError:
            return True
        for j in range(i + 1, m):
            if partner[j] == -1 and word[j] == word[i] and ok_pair(i, j):
                partner[i], partner[j] = j, i
                if rec():
                    return True
                partner[i], partner[j] = -1, -1
        return False

    return rec()


def in_T_bfs(word, dis):
    """Literal definition: breadth-first search over all words reachable by
    deleting adjacent equal letters and swapping adjacent commuting letters."""
    start = tuple(word)
    seen = {start}
    stack = [start]
    while stack:
        w = stack.pop()
        if not w:
            return True
        for i in range(len(w) - 1):
            if w[i] == w[i + 1]:
                v = w[:i] + w[i + 2:]
            elif dis[w[i]][w[i + 1]]:
                v = w[:i] + (w[i + 1], w[i]) + w[i + 2:]
            else:
                continue
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return False


def brute(n, m, with_bfs):
    P = pairs(n)
    k = len(P)
    dis = [[len({*P[i], *P[j]}) == 4 for j in range(k)] for i in range(k)]
    cnt = {"omega": 0, "T": 0, "T_not_identity": 0, "odd_letter_identity": 0,
           "methods_disagree": 0}
    word = [0] * m
    ident = tuple(range(n))

    def rec(depth, prod):
        if depth == m:
            a = in_T_stacks(word, P, n)
            b = in_T_irreducible(word, P, dis)
            if a != b:
                cnt["methods_disagree"] += 1
            is_id = prod == ident
            if is_id:
                cnt["omega"] += 1
                counts = [0] * k
                for t in word:
                    counts[t] += 1
                even = all(c % 2 == 0 for c in counts)
                c3 = in_T_matching(word, dis) if even else False
                if c3 != a:
                    cnt["methods_disagree"] += 1
                if with_bfs and in_T_bfs(word, dis) != a:
                    cnt["methods_disagree"] += 1
                if not even:
                    cnt["odd_letter_identity"] += 1
            if a:
                cnt["T"] += 1
                if not is_id:
                    cnt["T_not_identity"] += 1
            return
        for i in range(k):
            a, b = P[i]
            q = list(prod)
            q[a], q[b] = prod[b], prod[a]      # prod * (a b), rightmost first
            word[depth] = i
            rec(depth + 1, tuple(q))

    rec(0, ident)
    return cnt


# ----------------------------------------------------------------------------
# B. |Omega(N,m)|
# ----------------------------------------------------------------------------

def omega_counts_cycle_type(n, mmax):
    """F_r(mu) = number of words of length r whose product has cycle type mu.
    Returns [|Omega(n,m)| for m = 0..mmax]."""
    start = tuple([1] * n)
    F = {start: 1}
    out = [1]
    for _ in range(mmax):
        G = {}
        for mu, c in F.items():
            L = len(mu)
            for i in range(L):
                for j in range(i + 1, L):          # merge two cycles
                    nu = list(mu)
                    w = nu[i] * nu[j]
                    x = nu[i] + nu[j]
                    del nu[j]
                    del nu[i]
                    nu.append(x)
                    nu = tuple(sorted(nu))
                    G[nu] = G.get(nu, 0) + c * w
                ci = mu[i]
                for d in range(1, ci // 2 + 1):     # split one cycle
                    w = ci if 2 * d != ci else ci // 2
                    nu = list(mu)
                    del nu[i]
                    nu += [d, ci - d]
                    nu = tuple(sorted(nu))
                    G[nu] = G.get(nu, 0) + c * w
        F = G
        out.append(F.get(start, 0))
    return out


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for p in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - p, p):
            yield (p,) + rest


def omega_counts_characters(n, mmax):
    """sum over partitions lambda of n of (f^lambda)^2 content(lambda)^m / n!"""
    out = [0] * (mmax + 1)
    nf = factorial(n)
    for lam in partitions(n):
        conj = [sum(1 for p in lam if p > j) for j in range(lam[0])] if lam else []
        hooks = 1
        content = 0
        for i, row in enumerate(lam):
            for j in range(row):
                hooks *= (row - j - 1) + (conj[j] - i - 1) + 1
                content += j - i
        f = nf // hooks
        for m in range(mmax + 1):
            out[m] += f * f * content ** m
    assert all(x % nf == 0 for x in out)
    return [x // nf for x in out]


# ----------------------------------------------------------------------------
# C. |T(N,m)| by closed walks in W_N
# ----------------------------------------------------------------------------

def racg_closed_walks(n, rmax):
    """Number of words of length 2r, r <= rmax, over the transposition symbols
    of [n] that are trivial in W_n.  a_r(g) = number of words of length r
    representing g; closed walks of length 2r = sum_g a_r(g)^2 (generators are
    involutions).  State = n point stacks packed into one integer."""
    d = max(1, n.bit_length())
    Fw = d * rmax
    dm = (1 << d) - 1
    mF = (1 << Fw) - 1
    gens = [(Fw * a, Fw * b, b + 1, a + 1) for a, b in pairs(n)]
    level = {0: 1}
    res = {0: 1}
    sizes = [1]
    for r in range(1, rmax + 1):
        new = {}
        get = new.get
        for state, cnt in level.items():
            for sa, sb, da, db in gens:
                fa = (state >> sa) & mF
                fb = (state >> sb) & mF
                if (fa & dm) == da and (fb & dm) == db:
                    ns = state - ((fa - (fa >> d)) << sa) - ((fb - (fb >> d)) << sb)
                else:
                    ns = (state + ((((fa << d) | da) - fa) << sa)
                          + ((((fb << d) | db) - fb) << sb))
                new[ns] = get(ns, 0) + cnt
        level = new
        sizes.append(len(level))
        res[2 * r] = sum(c * c for c in level.values())
    return res, sizes


# ----------------------------------------------------------------------------
# D. component decomposition
# ----------------------------------------------------------------------------

def pmul(a, b, deg):
    out = [Fraction(0)] * (deg + 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if i + j > deg:
                    break
                if y:
                    out[i + j] += x * y
    return out


def support_exact(counts, vmax, mmax):
    """counts[N][m] = |X(N,m)| for N = 0..vmax.  s(V,m) = number of X-words of
    length m in which every point of [V] is moved by some letter."""
    s = [[0] * (mmax + 1) for _ in range(vmax + 1)]
    for V in range(vmax + 1):
        for m in range(mmax + 1):
            s[V][m] = sum((-1) ** (V - j) * comb(V, j) * counts[j][m] for j in range(V + 1))
            assert s[V][m] >= 0
    return s


def connected_counts(s, vmax, mmax):
    """C = log E, E_V(z) = sum_m s(V,m) z^m / (V! m!).  Returns c[v][k]."""
    E = [[Fraction(s[V][m], factorial(V) * factorial(m)) for m in range(mmax + 1)]
         for V in range(vmax + 1)]
    assert E[0] == [Fraction(1)] + [Fraction(0)] * mmax
    C = [[Fraction(0)] * (mmax + 1) for _ in range(vmax + 1)]
    for V in range(1, vmax + 1):
        acc = [Fraction(0)] * (mmax + 1)
        for v in range(1, V):
            prod = pmul(C[v], E[V - v], mmax)
            for m in range(mmax + 1):
                acc[m] += v * prod[m]
        C[V] = [E[V][m] - acc[m] / V for m in range(mmax + 1)]
    c = [[C[v][k] * factorial(v) * factorial(k) for k in range(mmax + 1)]
         for v in range(vmax + 1)]
    for v in range(vmax + 1):
        for k in range(mmax + 1):
            assert c[v][k].denominator == 1 and c[v][k] >= 0, (v, k, c[v][k])
            c[v][k] = int(c[v][k])
    return c


def support_exact_from_connected(c, vmax, vfull, mmax):
    """E = exp C; returns s(V,m) for V = 0..vfull."""
    C = [[Fraction(c[v][k], factorial(v) * factorial(k)) for k in range(mmax + 1)]
         for v in range(vmax + 1)]
    E = [[Fraction(1)] + [Fraction(0)] * mmax]
    for V in range(1, vfull + 1):
        acc = [Fraction(0)] * (mmax + 1)
        for v in range(1, min(V, vmax) + 1):
            prod = pmul(C[v], E[V - v], mmax)
            for m in range(mmax + 1):
                acc[m] += v * prod[m]
        E.append([x / V for x in acc])
    s = [[E[V][m] * factorial(V) * factorial(m) for m in range(mmax + 1)]
         for V in range(vfull + 1)]
    for V in range(vfull + 1):
        for m in range(mmax + 1):
            assert s[V][m].denominator == 1
            s[V][m] = int(s[V][m])
    return s


def count_from_support(s, N, m):
    return sum(comb(N, V) * s[V][m] for V in range(min(N, len(s) - 1) + 1))


# ----------------------------------------------------------------------------
# E. inequalities of proof-c.md
# ----------------------------------------------------------------------------

def series_exp(G, deg):
    """exp of a power series with G[0] = 0, truncated."""
    E = [Fraction(1)] + [Fraction(0)] * deg
    for k in range(1, deg + 1):
        E[k] = sum(j * G[j] * E[k - j] for j in range(1, k + 1)) / k
    return E


def check_bounds(N, m, c, cT, omega, tcount):
    """Exact checks of the counting inequalities for one (N, m), m even >= 2."""
    M = comb(N, 2)
    g = [0] * (m + 1)
    bad = [0] * (m + 1)
    for k in range(2, m + 1, 2):
        for v in range(2, k // 2 + 2):
            g[k] += comb(N, v) * c[v][k]
            bad[k] += comb(N, v) * (c[v][k] - cT[v][k])
    assert g[2] == M and bad[2] == 0
    # A_j = j! [z^j] exp(sum_k g(k) z^k / k!)  (all set partitions, no disjointness)
    Gfull = [Fraction(0)] * (m + 1)
    for k in range(2, m + 1, 2):
        Gfull[k] = Fraction(g[k], factorial(k))
    Efull = series_exp(Gfull, m)
    A = [Efull[j] * factorial(j) for j in range(m + 1)]
    res = {}
    # Lemma T6 (first form): |Omega| <= A_m
    res["T6_first_form"] = omega <= A[m]
    # Lemma T6 (second form): |Omega| <= (m-1)!! M^(m/2) exp(G), G = sum_{k>=4} (m/M)^(k/2) g(k)/k!
    main = dfact(m - 1) * M ** (m // 2)
    Gval = sum(Fraction(m, M) ** (k // 2) * Fraction(g[k], factorial(k))
               for k in range(4, m + 1, 2))
    res["G"] = float(Gval)
    res["log_ratio_omega_main"] = math.log(omega) - math.log(main)
    res["T6_second_form"] = res["log_ratio_omega_main"] <= float(Gval) + 1e-12
    res["A_m_le_main_expG"] = (math.log(A[m].numerator) - math.log(A[m].denominator)
                               - math.log(main)) <= float(Gval) + 1e-12
    # Lemma T7: |Omega \ T| <= sum_{k0} C(m,k0) bad(k0) A_{m-k0}
    badcount = omega - tcount
    ub = sum(comb(m, k0) * bad[k0] * A[m - k0] for k0 in range(4, m + 1, 2))
    res["T7_upper"] = badcount <= ub
    # Lemma T8: |Omega \ T| >= 8 C(m,4) (m-5)!! N! / ((N-m+1)! 2^(m/2))
    if m >= 4 and N >= m - 1:
        lb = Fraction(8 * comb(m, 4) * dfact(m - 5) * factorial(N),
                      factorial(N - m + 1) * 2 ** (m // 2))
        assert lb.denominator == 1
        res["T8_lower"] = badcount >= lb
        res["T8_lower_over_actual"] = float(Fraction(lb, badcount)) if badcount else None
    # A1: |A(N,m)| <= |T| and T subset Omega
    if N >= m:
        Acount = Fraction(dfact(m - 1) * factorial(N), factorial(N - m) * 2 ** (m // 2))
        res["A_le_T_le_Omega"] = Acount <= tcount <= omega
        res["TV_U_D"] = str(1 - Fraction(Acount, omega))
    return res


def crude_tail(N, m):
    """sum_{k=6, even}^{m} (m/M)^(k/2)/k! * sum_{v=3}^{k/2+1} C(N,v) C(v,2)^(k-1), exactly.
    This is the majorant E6c of Lemma T9 (it replaces c(v,k) by
    the crude bound C(v,2)^(k-1) and needs no enumeration)."""
    M = comb(N, 2)
    tot = Fraction(0)
    for k in range(6, m + 1, 2):
        inner = sum(comb(N, v) * comb(v, 2) ** (k - 1) for v in range(3, k // 2 + 2))
        tot += Fraction(m, M) ** (k // 2) * Fraction(inner, factorial(k))
    return tot


def check_tail_lemma(mmax_tail=60):
    """Lemma T9 for even 4 <= m <= mmax_tail and several N >= 16 m^2:
       crude_tail <= 14.4 m^3 N/(N-1)^3   and
       (5/58) m^2/(N(N-1)) + 2 m^2 (N-2)/(3N(N-1)) + crude_tail <= m^2/N."""
    worst_tail = Fraction(0)
    worst_G = Fraction(0)
    rows = 0
    for m in range(4, mmax_tail + 1, 2):
        for N in (16 * m * m, 16 * m * m + 1, 20 * m * m, 100 * m * m, 10 ** 7):
            if N < 16 * m * m:
                continue
            ct = crude_tail(N, m)
            cap = Fraction(144, 10) * m ** 3 * N / (N - 1) ** 3
            assert ct <= cap, (N, m)
            Gbar = (Fraction(5, 58) * m * m / (N * (N - 1))
                    + Fraction(2 * m * m * (N - 2), 3 * N * (N - 1)) + ct)
            assert Gbar <= Fraction(m * m, N), (N, m)
            if ct:
                worst_tail = max(worst_tail, ct / cap)
            worst_G = max(worst_G, Gbar / Fraction(m * m, N))
            rows += 1
    return {"m_range": [4, mmax_tail], "cases": rows,
            "max_crude_tail_over_cap": float(worst_tail),
            "max_Gbar_over_m2/N": float(worst_G)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="check_c_transp.json")
    ap.add_argument("--mmax", type=int, default=12)
    ap.add_argument("--vmax", type=int, default=7)
    args = ap.parse_args()
    mmax, vmax = args.mmax, args.vmax
    assert vmax >= mmax // 2 + 1
    t0 = time.time()
    out = {"python": sys.version, "argv": sys.argv}

    # ---- A ------------------------------------------------------------------
    bf = {}
    for (n, m, bfs) in ((2, 2, True), (2, 4, True), (2, 6, True), (3, 2, True), (3, 3, True),
                        (3, 4, True), (3, 5, True), (3, 6, True), (3, 8, False),
                        (4, 2, True), (4, 4, True), (4, 5, False), (4, 6, False),
                        (5, 4, True), (5, 6, False), (6, 4, False)):
        r = brute(n, m, bfs)
        assert r["methods_disagree"] == 0 and r["T_not_identity"] == 0, (n, m, r)
        r["bfs_used"] = bfs
        r["delta"] = str(Fraction(r["omega"] - r["T"], r["omega"])) if r["omega"] else None
        bf["N=%d,m=%d" % (n, m)] = r
    out["A_brute_force"] = bf
    assert bf["N=3,m=4"]["omega"] == 27 and bf["N=4,m=4"]["omega"] == 120
    assert bf["N=4,m=6"]["omega"] == 3936
    print("A done %.1fs" % (time.time() - t0), flush=True)

    # ---- B ------------------------------------------------------------------
    NB = 12
    omega_dp = {n: omega_counts_cycle_type(n, mmax) for n in range(0, NB + 1)}
    omega_ch = {n: omega_counts_characters(n, mmax) for n in range(1, NB + 1)}
    for n in range(1, NB + 1):
        assert omega_dp[n] == omega_ch[n], n
    for key, r in bf.items():
        n, m = [int(x.split("=")[1]) for x in key.split(",")]
        assert omega_dp[n][m] == r["omega"], key
    print("B done %.1fs" % (time.time() - t0), flush=True)

    # ---- C ------------------------------------------------------------------
    T_dp = {}
    sizes = {}
    for n in range(0, vmax + 1):
        res, sz = racg_closed_walks(n, mmax // 2)
        T_dp[n] = [res.get(m, 0) for m in range(mmax + 1)]
        sizes[n] = sz
        print("C n=%d level sizes %s  %.1fs" % (n, sz, time.time() - t0), flush=True)
    for key, r in bf.items():
        n, m = [int(x.split("=")[1]) for x in key.split(",")]
        if n <= vmax:
            assert T_dp[n][m] == r["T"], key
    out["C_level_sizes"] = sizes

    # ---- D ------------------------------------------------------------------
    sO = support_exact([omega_dp[n] for n in range(vmax + 1)], vmax, mmax)
    sT = support_exact([T_dp[n] for n in range(vmax + 1)], vmax, mmax)
    c = connected_counts(sO, vmax, mmax)
    cT = connected_counts(sT, vmax, mmax)
    for v in range(2, vmax + 1):
        for k in range(mmax + 1):
            assert cT[v][k] <= c[v][k]
            if k % 2 or k < 2 * (v - 1):
                assert c[v][k] == 0, (v, k)
    for k in range(2, mmax + 1, 2):
        assert c[2][k] == 1 and cT[2][k] == 1
    assert c[3][4] == 24 and cT[3][4] == 12
    hurwitz = {v: factorial(2 * v - 2) * v ** (v - 3) if v >= 3 else 1
               for v in range(2, vmax + 1)}
    for v in range(2, vmax + 1):
        if 2 * v - 2 <= mmax:
            assert c[v][2 * v - 2] == hurwitz[v], (v, c[v][2 * v - 2], hurwitz[v])
    out["D_connected_counts"] = {
        "c": {"v=%d" % v: {"k=%d" % k: c[v][k] for k in range(2, mmax + 1, 2) if c[v][k]}
              for v in range(2, vmax + 1)},
        "c_T": {"v=%d" % v: {"k=%d" % k: cT[v][k] for k in range(2, mmax + 1, 2) if c[v][k]}
                for v in range(2, vmax + 1)},
        "genus0_matches_(2v-2)!v^(v-3)": True}
    VF = mmax
    sOf = support_exact_from_connected(c, vmax, VF, mmax)
    sTf = support_exact_from_connected(cT, vmax, VF, mmax)
    for n in range(0, NB + 1):
        for m in range(mmax + 1):
            assert count_from_support(sOf, n, m) == omega_dp[n][m], (n, m)
    # independent cross-checks of the T polynomial at N = 8, 9
    cross = {}
    for (n, r) in ((8, 5), (9, 4)):
        res, sz = racg_closed_walks(n, r)
        for m in range(0, 2 * r + 1, 2):
            assert res[m] == count_from_support(sTf, n, m), (n, m)
        cross["N=%d" % n] = {"m_max": 2 * r, "level_sizes": sz, "agree": True}
        print("D cross-check n=%d ok %.1fs" % (n, time.time() - t0), flush=True)
    out["D_cross_checks_T_polynomial"] = cross

    # m = 4 closed forms
    for N in range(2, 60):
        M = comb(N, 2)
        assert count_from_support(sTf, N, 4) == 2 * M * M - M + M * comb(N - 2, 2)
        assert (count_from_support(sOf, N, 4) - count_from_support(sTf, N, 4)
                == 2 * N * (N - 1) * (N - 2))

    # ---- E ------------------------------------------------------------------
    grid = {}
    for N in range(2, NB + 1):
        for m in range(2, mmax + 1, 2):
            om = omega_dp[N][m]
            tc = count_from_support(sTf, N, m)
            assert 0 < tc <= om
            dl = Fraction(om - tc, om)
            row = {"omega": om, "T": tc, "delta": str(dl), "delta_float": float(dl),
                   "N_delta": float(N * dl), "m(m-2)/3": m * (m - 2) / 3}
            row["bounds"] = check_bounds(N, m, c, cT, om, tc)
            for key in ("T6_first_form", "T6_second_form", "A_m_le_main_expG", "T7_upper"):
                assert row["bounds"][key], (N, m, key)
            if "T8_lower" in row["bounds"]:
                assert row["bounds"]["T8_lower"], (N, m)
            if "A_le_T_le_Omega" in row["bounds"]:
                assert row["bounds"]["A_le_T_le_Omega"], (N, m)
            grid["N=%d,m=%d" % (N, m)] = row
    out["E_grid"] = grid

    large = {}
    for m in range(4, mmax + 1, 2):
        for N in sorted({16 * m * m, 32 * m * m, 64 * m * m, 256 * m * m, 10 ** 4, 10 ** 6}):
            if N < 16 * m * m:
                continue
            om = count_from_support(sOf, N, m)
            tc = count_from_support(sTf, N, m)
            dl = Fraction(om - tc, om)
            x = Fraction(m * m, N)
            lead = Fraction(m * (m - 2), 3 * N)
            lo = lead * (1 - 2 * x)
            hi = lead * (1 + 14 * x)
            assert lo <= dl <= hi, (N, m)
            M = comb(N, 2)
            main = dfact(m - 1) * M ** (m // 2)
            b = check_bounds(N, m, c, cT, om, tc)
            for key in ("T6_first_form", "T6_second_form", "T7_upper", "T8_lower"):
                assert b[key], (N, m, key)
            assert b["G"] <= float(x), (N, m, b["G"], float(x))      # G <= m^2/N
            Acount = Fraction(dfact(m - 1) * factorial(N), factorial(N - m) * 2 ** (m // 2))
            tv = 1 - Fraction(Acount, om)
            assert dl <= tv <= Fraction(3, 2) * x
            large["m=%d,N=%d" % (m, N)] = {
                "delta_float": float(dl), "N_delta": float(N * dl),
                "m(m-2)/3": m * (m - 2) / 3,
                "delta_over_leading": float(dl / lead),
                "theorem_lower_factor": float(1 - 2 * x),
                "theorem_upper_factor": float(1 + 14 * x),
                "G": b["G"], "m^2/N": float(x),
                "omega_over_main": float(Fraction(om, main)),
                "TV_U_D_float": float(tv), "N_TV_U_D": float(N * tv),
                "2m(m-2)/3": 2 * m * (m - 2) / 3,
                "delta_over_TV_U_D": float(dl / tv)}
    out["E_large_N"] = large

    out["F_tail_lemma"] = check_tail_lemma()
    print("F done %.1fs %s" % (time.time() - t0, out["F_tail_lemma"]), flush=True)

    out["seconds"] = round(time.time() - t0, 2)
    with open(args.out, "w") as fh:
        json.dump(out, fh, indent=1)

    print("delta(N,m) on the grid (floats; exact fractions in the JSON)")
    print("  N \\ m " + "".join("%10d" % m for m in range(2, mmax + 1, 2)))
    for N in range(2, NB + 1):
        print("%7d " % N + "".join("%10.6f" % grid["N=%d,m=%d" % (N, m)]["delta_float"]
                                   for m in range(2, mmax + 1, 2)))
    for key, row in large.items():
        print("%-18s N*delta=%.5f lead=%.5f ratio=%.5f  delta/TV(U,D)=%.5f" % (
            key, row["N_delta"], row["m(m-2)/3"], row["delta_over_leading"],
            row["delta_over_TV_U_D"]))
    print("all assertions passed; %.1fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
