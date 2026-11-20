#!/usr/bin/env python3
"""Statement A: exact structure counts, E2 tables, and the A2/A4 constants.

Definitions (all exact integers):
  a(m,V)  = # identity words of length m in transpositions of S_V that touch
            every point of [V].   |Omega(N,m)| = sum_V C(N,V) a(m,V).
  h(k,v)  = # such words whose support multigraph is connected (k letters, v points).
  b0(K,W) = # spanning identity words on [W] of length K all of whose
            components are non-trivial (not a single doubled transposition).
Proof ingredients checked here:
  (i)  a(m,m) = m!(m-1)!!/2^(m/2) = |A(N,m)|/C(N,m)
  (ii) a(m,V) = sum_K C(m,K) C(V,m-K) a(m-K,m-K) b0(K,V-m+K)
  (iii) exact identity R := |Omega\\A|/|A| =
        sum_{K,W} b0(K,W)/(K!W!) * 2^K (m/2)_(K/2) / (N-m+K-W)_(K-W)
  (iv) TV(U,D) = R/(1+R) <= exp(Phi)-1,
        Phi = sum_{4<=k<=m} sum_v h(k,v)/(v!k!) (2m)^(k/2) n^(v-k),  n=N-m+1
  (v)  Gamma(c) = sum_{k>=4} sum_v 2^(k/2) c^(k-v-1) k^(2v-3k/2) h(k,v)/(v!k!)
        with Phi <= Gamma(c'') m^2/n whenever n >= m^2/c''.
Run: python3 -B a2_structure.py  -> a2_structure.json
"""
import json
import math
import sys
import time
from fractions import Fraction
from math import comb, factorial

from common import omega_char, dfact, falling, A_count

KMAX = 60          # exact h(k,v) for k <= KMAX


def build_tables(kmax):
    """a_small from the character formula for v <= VH, h from a_small,
    then a(k,v) for all v <= k from h by the exponential formula (checked
    against a_small on the overlap)."""
    VH = kmax // 2 + 2
    om = {}
    for u in range(0, VH + 1):
        for k in range(0, kmax + 1, 2):
            om[(u, k)] = omega_char(u, k)
    a_small = {}
    for k in range(0, kmax + 1, 2):
        for v in range(0, min(k, VH) + 1):
            a_small[(k, v)] = sum((-1) ** (v - u) * comb(v, u) * om[(u, k)] for u in range(0, v + 1))
            assert a_small[(k, v)] >= 0
    a_small[(0, 0)] = 1
    # connected counts, all (k,v) with v <= min(k,VH); remainders have v-v1 <= VH
    h = {}
    for k in range(2, kmax + 1, 2):
        for v in range(2, min(k, VH) + 1):
            tot = a_small[(k, v)]
            for k1 in range(2, k + 1, 2):
                for v1 in range(2, v + 1):
                    if (k1, v1) == (k, v):
                        continue
                    hv = h.get((k1, v1), 0)
                    if hv == 0:
                        continue
                    rest = a_small.get((k - k1, v - v1), 0)
                    if rest == 0:
                        continue
                    tot -= comb(v - 1, v1 - 1) * comb(k, k1) * hv * rest
            assert tot >= 0, (k, v, tot)
            if tot:
                h[(k, v)] = tot
    # every h(k,v) with v>k/2+1 must vanish (connected-support lemma); then
    # rebuild a(k,v) for all v<=k from h (h=0 beyond v=k/2+1 by the lemma)
    a = {(0, 0): 1}
    for k in range(2, kmax + 1, 2):
        for v in range(1, k + 1):
            tot = 0
            for (k1, v1), hv in h.items():
                if k1 > k or v1 > v:
                    continue
                rest = a.get((k - k1, v - v1), 0)
                if rest:
                    tot += comb(v - 1, v1 - 1) * comb(k, k1) * hv * rest
            if tot:
                a[(k, v)] = tot
    for key, val in a_small.items():
        assert a.get(key, 0) == val, key
    for k in range(0, kmax + 1, 2):
        for v in range(0, k + 1):
            a.setdefault((k, v), 0)
    return om, a, h


def build_b0(h, kmax):
    """b0(K,W): spanning words, all components non-trivial (exclude (2,2))."""
    b0 = {(0, 0): 1}
    for K in range(2, kmax + 1, 2):
        for W in range(2, K + 1):
            tot = 0
            for (k1, v1), hv in h.items():
                if (k1, v1) == (2, 2) or k1 > K or v1 > W:
                    continue
                rest = b0.get((K - k1, W - v1), 0)
                if rest:
                    tot += comb(W - 1, v1 - 1) * comb(K, k1) * hv * rest
            if tot:
                b0[(K, W)] = tot
    return b0


def omega_poly_eval(a, m, N):
    return sum(comb(N, V) * a[(m, V)] for V in range(0, m + 1))


def tv_UD(a, m, N):
    Om = omega_poly_eval(a, m, N)
    A = A_count(N, m)
    return Fraction(Om - A, Om)


def R_formula(b0, m, N):
    tot = Fraction(0)
    for (K, W), bv in b0.items():
        if K == 0 or K > m:
            continue
        d = K - W
        tot += Fraction(bv, factorial(K) * factorial(W)) * 2 ** K * falling(Fraction(m, 2), K // 2) \
            / falling(N - m + d, d)
    return tot


def Phi(h, m, N):
    n = N - m + 1
    tot = Fraction(0)
    for (k, v), hv in h.items():
        if k < 4 or k > m:
            continue
        tot += Fraction(hv, factorial(v) * factorial(k)) * Fraction(2 * m) ** (k // 2) * Fraction(n) ** (v - k)
    return tot


def gamma_partial(h, c, kmax):
    tot = Fraction(0)
    for (k, v), hv in h.items():
        if k < 4 or k > kmax:
            continue
        tot += Fraction(2) ** (k // 2) * c ** (k - v - 1) * Fraction(k) ** (2 * v - 3 * k // 2) \
            * Fraction(hv, factorial(v) * factorial(k))
    return tot


def tau_top_crude(j, c):
    """crude bound h(k,v) <= (v(v-1)/2)^(k-1) at k=2j, v=j+1."""
    k = 2 * j
    v = j + 1
    return Fraction(2) ** j * c ** (j - 2) * Fraction(k) ** (2 - j) * Fraction(v * (v - 1), 2) ** (k - 1) \
        / (factorial(v) * factorial(k))


def gamma_tail_bound(c, kmax):
    """Rigorous upper bound on sum_{k>kmax} sum_v tau(k,v;c), valid for c <= 1/3.
    For each k: sum_v tau <= (16/15) tau_top_crude (ratio >= 16 between consecutive v).
    Ratio r(j)=tau_top(j+1)/tau_top(j) <= (c e^3/16) e^(3/(2j)) (1+3/j+2/j^2)."""
    assert c <= Fraction(1, 3)
    J = kmax // 2 + 1
    e_up = 2.718281828459046 * (1 + 1e-15)
    rho = float(c) * e_up ** 3 / 16 * math.exp(1.5 / J) * (1 + 3 / J + 2 / J ** 2)
    assert rho < 1
    first = float(tau_top_crude(J, c)) * (1 + 1e-12)
    return (16 / 15) * first / (1 - rho), rho


def series_NTV(a, m, terms=3):
    """Expansion N*TV(U(N,m),D(N,m)) = L0 + L1/N + L2/N^2 + ... as N->inf (exact)."""
    # polynomials in N: C(N,V) = sum coeffs
    def binom_poly(V):
        # coefficients of N^i in C(N,V)
        poly = [Fraction(1)]
        for i in range(V):
            # multiply by (N - i)
            new = [Fraction(0)] * (len(poly) + 1)
            for d, cf in enumerate(poly):
                new[d + 1] += cf
                new[d] -= i * cf
            poly = new
        return [cf / factorial(V) for cf in poly]
    P = [Fraction(0)] * (m + 1)
    for V in range(0, m + 1):
        bp = binom_poly(V)
        for d, cf in enumerate(bp):
            P[d] += a[(m, V)] * cf
    Q = list(P)
    bp = binom_poly(m)
    for d, cf in enumerate(bp):
        Q[d] -= a[(m, m)] * cf
    # N*Q/P with deg P = m, deg Q = m-1:  x = 1/N
    p = [P[m - i] for i in range(m + 1)]      # p_0 = leading
    q = [Q[m - 1 - i] for i in range(m)]      # q_0 = leading of Q
    q += [Fraction(0)] * terms
    p += [Fraction(0)] * terms
    s = []
    for i in range(terms):
        val = q[i] - sum(s[j] * p[i - j] for j in range(i))
        s.append(val / p[0])
    return s


def main():
    t0 = time.time()
    out = {"python": sys.version, "KMAX": KMAX, "checks": []}
    om, a, h = build_tables(KMAX)
    out["seconds_tables"] = time.time() - t0
    # (i) a(m,m)
    for m in range(0, KMAX + 1, 2):
        assert a[(m, m)] == factorial(m) * dfact(m - 1) // 2 ** (m // 2)
    out["checks"].append("a(m,m) = m!(m-1)!!/2^(m/2) for even m <= %d" % KMAX)
    # V <= m: a(m,V)=0 for V>m is built in; also check |Omega(N,m)| = sum C(N,V)a(m,V) vs char
    for N in range(2, 25):
        for m in range(0, 25, 2):
            assert omega_poly_eval(a, m, N) == omega_char(N, m)
    out["checks"].append("|Omega(N,m)| = sum_V C(N,V) a(m,V) for N<=24, m<=24")
    # a(m,m-1) formula
    for m in range(4, KMAX + 1, 2):
        pred = comb(m - 1, 3) * comb(m, 4) * 24 * a[(m - 4, m - 4)]
        assert a[(m, m - 1)] == pred, m
    out["checks"].append("a(m,m-1) = C(m-1,3)C(m,4)*24*a(m-4,m-4)")
    # connected-support lemma: h(k,v)=0 unless k even and k >= 2(v-1)
    for (k, v), hv in h.items():
        assert k % 2 == 0 and k >= 2 * (v - 1), (k, v)
    out["checks"].append("h(k,v) > 0 only if k >= 2(v-1) (k<=%d)" % KMAX)
    # genus-0 values vs Hurwitz formula (informational only, not used in proofs)
    g0 = all(h.get((2 * v - 2, v), 0) == factorial(2 * v - 2) * Fraction(v) ** (v - 3)
             for v in range(2, KMAX // 2 + 2))
    out["genus0_matches_(2v-2)!v^(v-3)"] = g0
    # crude bound check
    for (k, v), hv in h.items():
        assert hv <= (v * (v - 1) // 2) ** (k - 1)
    out["checks"].append("h(k,v) <= (v(v-1)/2)^(k-1) for all computed (k,v)")
    out["h_small"] = {f"{k},{v}": hv for (k, v), hv in sorted(h.items()) if k <= 12}
    # b0 and identity (ii)
    b0 = build_b0(h, 30)
    for m in range(2, 31, 2):
        for V in range(2, m + 1):
            s = 0
            for K in range(0, m + 1, 2):
                W = V - m + K
                if W < 0:
                    continue
                s += comb(m, K) * comb(V, m - K) * a[(m - K, m - K)] * b0.get((K, W), 0)
            assert s == a[(m, V)], (m, V)
    out["checks"].append("decomposition a(m,V) = sum_K C(m,K)C(V,m-K)a(m-K,m-K)b0(K,V-m+K), m<=30")
    # (iii) exact R identity and (iv) bound, on a grid
    worst_ratio = 0
    for m in range(2, 31, 2):
        for N in list(range(m, m + 40)) + [2 * m * m, 4 * m * m, 10 ** 4, 10 ** 6]:
            if N < m:
                continue
            Om = omega_poly_eval(a, m, N)
            A = A_count(N, m)
            R = Fraction(Om - A, A)
            assert R == R_formula(b0, m, N), (m, N)
            if N >= 4 * m * m:
                ph = Phi(h, m, N)
                tv = R / (1 + R)
                assert tv <= math.exp(float(ph)) - 1 + 1e-15
                worst_ratio = max(worst_ratio, float(tv) / (math.exp(float(ph)) - 1) if ph > 0 else 0)
    out["checks"].append("exact identity for R verified for m<=30 on N grids; TV <= exp(Phi)-1 on N>=4m^2")
    out["max_TV_over_exp(Phi)-1"] = worst_ratio
    # (v) Gamma(c) and A2 constants
    consts = []
    for c in [Fraction(1, 4), Fraction(1, 8), Fraction(1, 16), Fraction(1, 64), Fraction(1, 1024)]:
        c2 = c / (1 - c / 2)            # m^2/n <= c2 when m^2 <= cN, m>=2
        gp = gamma_partial(h, c2, KMAX)
        tail, rho = gamma_tail_bound(c2, KMAX)
        G = float(gp) + tail
        C = G * math.exp(G * float(c2)) / (1 - float(c) / 2)
        cprime = math.exp(-G * float(c2)) / 3
        consts.append({"c": str(c), "c''": str(c2), "Gamma_partial_k<=60": float(gp),
                       "tail_bound": tail, "rho": rho, "Gamma_upper": G,
                       "C_upper": C, "cprime_lower": cprime})
    out["A2_constants"] = consts
    # (4,3) term alone: 2/3
    out["Gamma_(4,3)_term"] = str(Fraction(2) ** 2 * Fraction(h[(4, 3)], factorial(3) * factorial(4)))
    # E2 grid: exact TV(U,D) for 2<=N<=12 (N>=m), even m<=12
    grid = {}
    for m in range(2, 13, 2):
        for N in range(m, 13):
            tv = tv_UD(a, m, N)
            grid[f"{N},{m}"] = {"TV": str(tv), "TV_float": float(tv), "N*TV": float(N * tv)}
    out["E2_grid"] = grid
    # N*TV against N for fixed m, larger N, and the limit 2m(m-2)/3
    ntv = {}
    for m in range(2, 31, 2):
        row = {}
        Ns = sorted(set([m, m + 1, m + 2, 2 * m, 4 * m, m * m, 4 * m * m] + [2 ** j for j in range(4, 31)] + [10 ** 6, 10 ** 9]))
        for N in Ns:
            if N < m:
                continue
            row[str(N)] = float(N * tv_UD(a, m, N))
        lim = Fraction(2 * m * (m - 2), 3)
        ser = series_NTV(a, m, 3)
        assert ser[0] == lim, (m, ser[0], lim)
        ntv[str(m)] = {"N*TV": row, "limit_2m(m-2)/3": str(lim), "series_L0_L1_L2": [str(x) for x in ser]}
    out["checks"].append("N*TV(U,D) -> 2m(m-2)/3 confirmed by exact series at N=inf for m<=30")
    out["E2_NTV"] = ntv
    # empirical sup of TV*N/m^2 on range m^2 <= N/4, and min for m>=4
    sup_ratio, inf_ratio = 0.0, 1e9
    for m in range(2, 61, 2):
        for N in [4 * m * m + i for i in range(0, 50)] + [8 * m * m, 16 * m * m, 10 ** 5, 10 ** 7, 10 ** 9]:
            if m * m * 4 > N:
                continue
            tv = float(tv_UD(a, m, N))
            r = tv * N / (m * m)
            sup_ratio = max(sup_ratio, r)
            if m >= 4:
                inf_ratio = min(inf_ratio, r)
    out["empirical_sup_TV*N/m^2_on_m^2<=N/4_m<=60"] = sup_ratio
    out["empirical_inf_TV*N/m^2_on_m^2<=N/4_4<=m<=60"] = inf_ratio
    out["seconds"] = time.time() - t0
    with open("a2_structure.json", "w") as f:
        json.dump(out, f, indent=1)
    for k in out["checks"]:
        print("ok:", k)
    print("genus0 matches:", g0)
    for cst in consts:
        print(cst)
    print("Gamma (4,3) term:", out["Gamma_(4,3)_term"])
    print("sup TV*N/m^2:", sup_ratio, " inf (m>=4):", inf_ratio)
    for m in (4, 6, 8, 10, 12):
        print(m, ntv[str(m)]["limit_2m(m-2)/3"], ntv[str(m)]["series_L0_L1_L2"])
    print("seconds", round(out["seconds"], 1))


if __name__ == "__main__":
    main()
