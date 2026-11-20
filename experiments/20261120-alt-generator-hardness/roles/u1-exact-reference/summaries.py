"""Exact summaries over every integer N in a range, from the validated polynomials.

Reads e2_tv_ud.json (|Omega| binomial coefficients, m <= 40) and
e3_tv_uq.json / e5_delta.json (even-identity and T coefficients, m <= 12).
For each even m:
  * E2: is N*TV(U,D) non-decreasing for every integer N in [m, NMAX]? is it
    below its limit 2m(m-2)/3 there?  N*TV/m^2 at N = ceil(m^2/c).
  * E3/E5: same for N*TV(U,Q), N*Q(Omega^c), N*delta on [N0, NMAX] with N0 the
    first N from which monotonicity holds throughout; Z <= |Omega| checked at
    every N used (then TV(U,Q) = U(Omega \\ Even)).
All comparisons are exact (integer cross-multiplication / Fractions).
Writes summaries.json.  Usage: python3 -B summaries.py [NMAX]
"""

import json
import sys
from fractions import Fraction
from math import comb

from meta import Run


def dfact(k):
    r = 1
    while k > 1:
        r *= k
        k -= 2
    return r


def falling(x, k):
    r = 1
    for i in range(k):
        r *= x - i
    return r


def evalb(coeffs, n):
    return sum(int(c) * comb(n, v) for v, c in enumerate(coeffs))


def monotone_from(vals):
    """vals: list of (N, Fraction).  Smallest index from which the sequence is
    non-decreasing to the end; also returns the positions of any decreases."""
    start = 0
    decreases = []
    for i in range(1, len(vals)):
        if vals[i][1] < vals[i - 1][1]:
            decreases.append(vals[i][0])
            start = i
    return vals[start][0], decreases


def main():
    run = Run()
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    e2 = json.load(open("e2_tv_ud.json"))
    e3 = json.load(open("e3_tv_uq.json"))
    e5 = json.load(open("e5_delta.json"))
    out = {"NMAX": NMAX, "E2": {}, "E3_E5": {}}
    for m_str, blob in e2["by_m"].items():
        m = int(m_str)
        co = blob["omega_binomial_basis_coeffs"]
        L = Fraction(2 * m * (m - 2), 3)
        h = m // 2
        vals = []
        below = True
        for n in range(max(m, 2), NMAX + 1):
            om = evalb(co, n)
            A = dfact(m - 1) * falling(n, m) // 2**h
            x = Fraction(n * (om - A), om)
            vals.append((n, x))
            if x > L:
                below = False
        start, dec = monotone_from(vals)
        ratios = {}
        for c in ("1/4", "1/2", "1", "2", "4"):
            cf = Fraction(c)
            n = max(int(-(-Fraction(m * m) // cf)), m)  # ceil(m^2/c)
            om = evalb(co, n)
            A = dfact(m - 1) * falling(n, m) // 2**h
            ratios[c] = {"N": n, "N_TV_over_m2": float(Fraction(n * (om - A), om) / (m * m))}
        out["E2"][m_str] = {"monotone_nondecreasing_from_N": start, "decreases_at": dec[:20],
                            "below_limit_on_range": below, "limit": L, "limit_over_m2": float(L / (m * m)),
                            "N_TV_over_m2_at_N=ceil(m^2/c)": ratios}
        print("E2 m=%2d N*TV non-decreasing on [%d,%d] from N=%d (decreases at %s); below limit: %s; N*TV/m^2 at N=m^2: %.4f" % (
            m, max(m, 2), NMAX, start, dec[:5], below, ratios["1"]["N_TV_over_m2"]))
    for m_str in e3["by_m"]:
        m = int(m_str)
        co = e2["by_m"][m_str]["omega_binomial_basis_coeffs"]
        ID = e3["by_m"][m_str]["even_identity_by_profile_binomial_coeffs"]
        cprof = e3["by_m"][m_str]["c_by_profile"]
        Ft = e5["by_m"][m_str]["T_binomial_coeffs"]
        h = m // 2
        tvq, qoc, dl = [], [], []
        z_ok_from = None
        for n in range(2, NMAX + 1):
            om = evalb(co, n)
            M = n * (n - 1) // 2
            Z = dfact(m - 1) * M**h
            Iby = {p: evalb(F, n) for p, F in ID.items()}
            ev = sum(Iby.values())
            qid = sum(int(cprof[p]) * x for p, x in Iby.items())
            pos = sum(x * max(Fraction(0), Fraction(int(cprof[p]), Z) - Fraction(1, om)) for p, x in Iby.items())
            q_c = 1 - Fraction(qid, Z)
            tv = q_c + pos
            if Z <= om:
                assert tv == 1 - Fraction(ev, om)
                if z_ok_from is None:
                    z_ok_from = n
            else:
                z_ok_from = None
            T = evalb(Ft, n)
            tvq.append((n, n * tv))
            qoc.append((n, n * q_c))
            dl.append((n, n * (1 - Fraction(T, om))))
        rec = {"Z_le_Omega_for_all_N_from": z_ok_from}
        for name, vals, lim in (("N_TV_U_Q", tvq, Fraction(m * (m - 2), 3)),
                                ("N_Q_Omega_complement", qoc, Fraction(m * (m - 2), 6)),
                                ("N_delta", dl, Fraction(m * (m - 2), 3))):
            start, dec = monotone_from(vals)
            below = all(x <= lim for n, x in vals if n >= start)
            rec[name] = {"monotone_nondecreasing_from_N": start, "decreases_at": dec[:20],
                         "below_limit_from_monotone_start": below, "limit": lim,
                         "value_over_m2_at_N=m^2": float(dict(vals)[max(m * m, 2)] / (m * m)) if m * m <= NMAX else None}
        out["E3_E5"][m_str] = rec
        print("E3/E5 m=%2d Z<=Omega from N=%s; N*TV(U,Q) monotone from %s; N*Q(Om^c) monotone from %s; N*delta monotone from %s" % (
            m, z_ok_from, rec["N_TV_U_Q"]["monotone_nondecreasing_from_N"],
            rec["N_Q_Omega_complement"]["monotone_nondecreasing_from_N"], rec["N_delta"]["monotone_nondecreasing_from_N"]))
    out["E2_expansion_closed_forms"] = fit_expansions(e2)
    run.write("summaries.json", out)


def fit_expansions(e2):
    """Fit the exact coefficients of N*TV(U,D) = L + b1/N + b2/N^2 + ... by the
    lowest-degree polynomial in m through the first points (m = 4, 6, ...) and
    verify it exactly at every other m.  Empirical closed forms."""
    ms, cols = [], [[], [], []]
    for m_str, blob in e2["by_m"].items():
        m = int(m_str)
        if m < 4:
            continue
        ms.append(m)
        for i in range(3):
            x = blob["expansion_N_TV_in_1_over_N"][i]
            cols[i].append(Fraction(int(x[0]), int(x[1])))
    res = {}
    for name, ys in zip(("L", "b1", "b2"), cols):
        for deg in range(1, len(ms) - 1):
            pts = list(zip(ms, ys))[: deg + 1]

            def f(x, pts=pts):
                s = Fraction(0)
                for i, (xi, yi) in enumerate(pts):
                    t = yi
                    for j, (xj, _) in enumerate(pts):
                        if j != i:
                            t *= Fraction(x - xj, xi - xj)
                    s += t
                return s

            if all(f(x) == y for x, y in zip(ms, ys)):
                # monomial coefficients by solving the Vandermonde system at x = 0..deg
                n = deg + 1
                A = [[Fraction(x) ** k for k in range(n)] + [f(x)] for x in range(n)]
                for c in range(n):
                    p = next(r for r in range(c, n) if A[r][c] != 0)
                    A[c], A[p] = A[p], A[c]
                    for r in range(n):
                        if r != c and A[r][c] != 0:
                            fac = A[r][c] / A[c][c]
                            A[r] = [a - fac * b for a, b in zip(A[r], A[c])]
                coef = [A[i][n] / A[i][i] for i in range(n)]
                res[name] = {"degree_in_m": deg, "fitted_on_m": ms[: deg + 1], "verified_on_m": ms[deg + 1:],
                             "monomial_coefficients_m^0..": coef}
                break
    return res


if __name__ == "__main__":
    main()
