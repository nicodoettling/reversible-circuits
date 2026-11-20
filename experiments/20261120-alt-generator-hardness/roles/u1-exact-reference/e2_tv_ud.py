"""E2: exact TV(U(N,m), D(N,m)) for even m <= MMAX and N from m to 10^9.

D is uniform on A(N,m), a subset of Omega(N,m) (checked below), so
    TV(U, D) = 1 - |A(N,m)| / |Omega(N,m)|.

|Omega(N,m)| is a polynomial in N of degree m.  It is obtained twice:
  route 1 (CLASSDP): values at N = 0..m+4 from the cycle-type DP; the forward
      differences Delta^V y(0) are the binomial-basis coefficients; those of
      order > m must vanish (checked);
  route 2 (COMP<-CHAR): support-component recursion seeded by the character
      formula on S_v for v <= MMAX/2+1, which directly yields the
      binomial-basis coefficients S[V][m] (identity words on [V] using every
      point).
The two coefficient vectors must be identical integers (checked).  In
addition every tabulated |Omega(N,m)| is recomputed directly by CLASSDP at
that N (third check, numerical evaluation of route 1 vs route 2).

|A(N,m)| = (m-1)!! N! / ((N-m)! 2^(m/2)) and, independently,
(m-1)!! * prod_{j < m/2} C(N-2j, 2); both are compared, and a brute-force
enumeration over all words checks the count and A subset Omega for tiny N.

The exact limit lim_{N->oo} N*TV and the next two terms of the expansion of
N*TV in powers of 1/N are computed from the monomial coefficients.

Usage: python3 -B e2_tv_ud.py [MMAX]
"""

import itertools
import sys
import time
from fractions import Fraction
from math import comb, factorial

from components import connected_from_surjective, surjective, surjective_from_connected
from meta import Run
from omega_char import omega_char_table
from omega_classdp import omega_classdp_mitm


def dfact(k):
    r = 1
    while k > 1:
        r *= k
        k -= 2
    return r


def A_formula(n, m):
    # (m-1)!! * N!/(N-m)! / 2^(m/2), with N!/(N-m)! computed as the falling factorial
    if n < m:
        return 0
    ff = 1
    for i in range(m):
        ff *= n - i
    num = dfact(m - 1) * ff
    assert num % 2 ** (m // 2) == 0
    return num // 2 ** (m // 2)


def A_product(n, m):
    r = dfact(m - 1)
    for j in range(m // 2):
        r *= comb(n - 2 * j, 2)
    return r


def forward_differences(vals):
    out = []
    cur = list(vals)
    while cur:
        out.append(cur[0])
        cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
    return out


def stirling1_signed(nmax):
    # s[n][k]: (x)_n = sum_k s[n][k] x^k
    s = [[0] * (nmax + 1) for _ in range(nmax + 1)]
    s[0][0] = 1
    for n in range(1, nmax + 1):
        for k in range(1, n + 1):
            s[n][k] = s[n - 1][k - 1] - (n - 1) * s[n - 1][k]
    return s


def binom_to_monomial(coeffs, s1):
    # sum_V c_V C(N,V) -> list p_j of N^j
    deg = len(coeffs) - 1
    p = [Fraction(0)] * (deg + 1)
    for V, c in enumerate(coeffs):
        if c == 0:
            continue
        for j in range(V + 1):
            p[j] += Fraction(c * s1[V][j], factorial(V))
    return p


def series_div(num, den, terms):
    # num, den: coefficient lists in x (x = 1/N); returns first `terms` coeffs of num/den
    out = []
    num = list(num) + [Fraction(0)] * terms
    for k in range(terms):
        c = num[k] / den[0]
        out.append(c)
        for j in range(len(den)):
            if k + j < len(num):
                num[k + j] -= c * den[j]
    return out


def brute_A_check(n, m):
    ts = [(a, b) for a in range(n) for b in range(a + 1, n)]
    ident = tuple(range(n))
    count_A = 0
    A_not_identity = 0
    for word in itertools.product(range(len(ts)), repeat=m):
        mult = {}
        for x in word:
            mult[x] = mult.get(x, 0) + 1
        if len(mult) != m // 2 or any(c != 2 for c in mult.values()):
            continue
        pts = [p for x in mult for p in ts[x]]
        if len(set(pts)) != m:
            continue
        count_A += 1
        perm = list(ident)
        for x in word:
            a, b = ts[x]
            perm[a], perm[b] = perm[b], perm[a]
        if tuple(perm) != ident:
            A_not_identity += 1
    return count_A, A_not_identity


def main():
    run = Run()
    MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    ms = list(range(2, MMAX + 1, 2))
    timings = {}

    # ---- route 2: COMP seeded by CHAR
    t = time.time()
    vseed = MMAX // 2 + 1
    W = [[0] * (MMAX + 1) for _ in range(vseed + 1)]
    for v in range(vseed + 1):
        tab = omega_char_table(v, list(range(MMAX + 1))) if v >= 2 else None
        for k in range(MMAX + 1):
            W[v][k] = (1 if k == 0 else 0) if v <= 1 else tab[k]
    C = connected_from_surjective(surjective(W))
    Ctr = [[C[v][k] if 2 * (v - 1) <= k else 0 for k in range(MMAX + 1)] for v in range(vseed + 1)]
    Sfull = surjective_from_connected(Ctr, MMAX, MMAX)
    timings["COMP_CHAR"] = time.time() - t

    s1 = stirling1_signed(MMAX + 5)
    Nlist_extra = [128, 150, 200, 256, 300, 400, 500, 512, 750, 1000, 1024, 1500, 2000, 2048,
                   3000, 4096, 5000, 8192, 10**4, 2**14, 2 * 10**4, 5 * 10**4, 10**5, 10**6,
                   10**7, 10**8, 10**9]
    results = {}
    poly_ok_all = True
    direct_ok_all = True
    t = time.time()
    for m in ms:
        # route 1: CLASSDP values at N = 0..m+4
        ys = [omega_classdp_mitm(n, m) for n in range(m + 5)]
        fd = forward_differences(ys)
        deg_ok = all(x == 0 for x in fd[m + 1:])
        route2 = [Sfull[V][m] for V in range(m + 1)]
        poly_ok = deg_ok and fd[: m + 1] == route2
        poly_ok_all &= poly_ok
        coeffs = route2  # binomial basis, identical in both routes when poly_ok
        p = binom_to_monomial(coeffs, s1)
        # |A| as polynomial: (m-1)!!/2^(m/2) * (N)_m
        a_lead = Fraction(dfact(m - 1), 2 ** (m // 2))
        a = [a_lead * s1[m][j] for j in range(m + 1)]
        assert p[m] == a[m], (m, p[m], a[m])
        # expansion of N*TV in x = 1/N
        num = [p[m - 1 - i] - a[m - 1 - i] for i in range(m)]
        den = [p[m - i] for i in range(m + 1)]
        expansion = series_div(num, den, 3)
        L = expansion[0]

        def omega_poly(n):
            return sum(c * comb(n, V) for V, c in enumerate(coeffs))

        Ns = sorted(set(list(range(m, 101)) + Nlist_extra + [m * m, 2 * m * m, 4 * m * m, 8 * m * m, 16 * m * m, m**4]))
        rows = []
        for n in Ns:
            om = omega_poly(n)
            om_direct = omega_classdp_mitm(n, m)
            if om != om_direct:
                direct_ok_all = False
            aa = A_formula(n, m)
            assert aa == A_product(n, m)
            tv = Fraction(om - aa, om)
            rows.append({
                "N": n,
                "Omega": om,
                "A": aa,
                "TV": tv,
                "N_TV": n * tv,
                "N_TV_float": float(n * tv),
                "N_TV_over_m2_float": float(n * tv / (m * m)),
                "methods": "COMP<-CHAR polynomial == CLASSDP direct" if om == om_direct else "MISMATCH",
            })
        results[str(m)] = {
            "m": m,
            "omega_binomial_basis_coeffs": coeffs,
            "omega_monomial_coeffs": p,
            "routes_identical": poly_ok,
            "limit_N_TV": L,
            "limit_N_TV_float": float(L),
            "expansion_N_TV_in_1_over_N": expansion,
            "expansion_float": [float(x) for x in expansion],
            "conjecture_check_2m(m-2)/3": Fraction(2 * m * (m - 2), 3),
            "rows": rows,
        }
        print("m=%2d routes_identical=%s  lim N*TV = %s = %.6f  next terms %s" % (
            m, poly_ok, L, float(L), [float(x) for x in expansion[1:]]))
    timings["ROUTES_AND_TABLES"] = time.time() - t

    # brute-force A checks
    t = time.time()
    brute = {}
    for n, m in [(2, 2), (3, 2), (4, 2), (4, 4), (5, 2), (5, 4), (6, 4), (6, 6), (5, 6), (7, 4)]:
        cA, bad = brute_A_check(n, m)
        brute["%d,%d" % (n, m)] = {"count_A_brute": cA, "formula": A_formula(n, m),
                                    "A_words_not_identity": bad, "ok": cA == A_formula(n, m) and bad == 0}
    timings["BRUTE_A"] = time.time() - t
    print("brute A checks:", {k: v["ok"] for k, v in brute.items()})

    payload = {
        "task": "E2 exact TV(U(N,m), D(N,m))",
        "formula": "TV = 1 - |A|/|Omega| because D is uniform on A subset Omega",
        "convention": "rightmost-first products; words over T_N",
        "A_count": "(m-1)!! N!/((N-m)! 2^(m/2)), cross-checked by product formula and brute force",
        "routes_identical_all_m": poly_ok_all,
        "direct_classdp_matches_polynomial_all_rows": direct_ok_all,
        "cross_validation": (
            "every |Omega(N,m)| in the tables: COMP<-CHAR polynomial and direct CLASSDP at that N "
            "(independent code paths); polynomial coefficient vectors identical between routes"
        ),
        "brute_A_checks": brute,
        "timings_seconds": {k: round(v, 3) for k, v in timings.items()},
        "by_m": results,
    }
    out = run.write("e2_tv_ud.json", payload)
    print("wrote", out, "routes_identical_all", poly_ok_all, "direct_ok_all", direct_ok_all)


if __name__ == "__main__":
    main()
