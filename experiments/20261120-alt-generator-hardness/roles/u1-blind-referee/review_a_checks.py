#!/usr/bin/env python3
"""Phase-2 review of u1-author-a/proof-a.md: independent recomputation of the
computational ingredients and exact checks of the stated inequalities.

Uses only my blind-phase code (a2_structure.build_tables, q_t_enum tables);
nothing from the author's scripts is imported.  Author's h(v,k) = my h[(k,v)].
All comparisons are exact integer/rational unless marked float.
Run: python3 -B review_a_checks.py -> review_a_checks.json
"""
import ast
import json
import math
import sys
import time
from fractions import Fraction
from math import comb, factorial
from multiprocessing import Pool

from a2_structure import build_tables
from common import A_count, dfact, falling

T0 = time.time()
KMAX = 60
_, AT, HT = build_tables(KMAX)          # AT[(m,V)], HT[(k,v)]


def W(N, m):
    return sum(comb(N, V) * AT[(m, V)] for V in range(m + 1))


def rise(x, j):
    r = 1
    for i in range(j):
        r *= (x + i)
    return r


# ------------------------------------------------------------ 1. TV vs rho
def scan_m(m):
    """all N in [m, 4m^2] plus a sparse set beyond: TV<=rho, TV>=rho/(1+rho),
    sup N*TV/m^2, TV/rho range at N=4m^2."""
    res = {"m": m, "viol_TV_le_rho": [], "viol_lower": [], "max_NTV_over_m2": 0.0,
           "argmax_N": None, "max_TV_over_rho_below_4m2": 0.0, "argmax_ratio_N": None}
    Ns = list(range(m, 4 * m * m + 1)) + [4 * m * m + d for d in (1, 2, 3, 7, 50)] + \
        [k * m * m for k in (5, 6, 8, 16, 64, 1024)] + [10 ** 6, 10 ** 9, 2 ** 64]
    for N in Ns:
        w = W(N, m)
        a = A_count(N, m)
        Np = N - m + 1
        # TV <= rho  <=>  3 Np (w - a) <= 2 m (m-2) w
        if 3 * Np * (w - a) > 2 * m * (m - 2) * w:
            res["viol_TV_le_rho"].append(N)
        # TV >= rho/(1+rho) <=> (w-a)/w >= r/(1+r), r = 2m(m-2)/(3Np)
        num, den = 2 * m * (m - 2), 3 * Np
        if (w - a) * (den + num) < num * w:
            res["viol_lower"].append(N)
        x = N * (w - a) / (w * m * m)
        if x > res["max_NTV_over_m2"]:
            res["max_NTV_over_m2"], res["argmax_N"] = x, N
        if N < 4 * m * m and x > res.setdefault("max_NTV_over_m2_below_4m2", 0.0):
            res["max_NTV_over_m2_below_4m2"] = x
        if m >= 4 and N < 4 * m * m:
            ratio = (w - a) * 3 * Np / (w * 2 * m * (m - 2))
            if ratio > res["max_TV_over_rho_below_4m2"]:
                res["max_TV_over_rho_below_4m2"], res["argmax_ratio_N"] = ratio, N
        if N == 4 * m * m and m >= 4:
            res["TV_over_rho_at_4m2"] = (w - a) * 3 * Np / (w * 2 * m * (m - 2))
        # Theorem 6.5 / Cor 6.6 / Thm 6.4(c) sanity on this N
        if N >= 2 * m * m and (w - a) * N > m * m * w:
            res.setdefault("viol_6.5", []).append(N)
        if (w - a) * N > 2 * m * m * w:
            res.setdefault("viol_6.6(1)", []).append(N)
    return res


# ------------------------------------------------------------ 2. M1 with exact h
def M1(N, m, crude=False):
    n = m // 2
    Np = N - m + 1
    tot = Fraction(0)
    for q in range(2, n + 1):
        for v in range(2, q + 2):
            if crude and q >= 3:
                # author's M1bar: exact q=2 terms (h(2,4)=1, h(3,4)=24), crude bound for q>=3
                hv = comb(v, 2) ** (2 * q - 1)
            else:
                hv = HT.get((2 * q, v), 0)
            if hv == 0:
                continue
            tot += Fraction(comb(N, v) * hv * 4 ** q * falling(n, q), factorial(2 * q) * rise(Np, 2 * q))
    return tot


def P2(N, m):
    """closed form (6.2) with 54.6 in rbar; returns None if rbar >= 1."""
    Np = N - m + 1
    n = m // 2
    rho = Fraction(2 * m * (m - 2), 3 * Np)
    first = rho * Fraction(N, N - m + 2) ** 3
    if m < 6:
        return first
    z = Fraction(m * N, Np * Np)
    eta = Fraction(n + 1, N)
    rbar = Fraction(546, 640) * z * (m + 1) ** 2 / m
    if rbar >= 1:
        return None
    second = Fraction(36, 10) * m * (m - 2) * (m - 4) * Fraction(N, Np) ** 4 / (Np * Np * (1 - eta) * (1 - rbar))
    return first + second


def m1bar_check(m):
    N0 = (5 * m * m + 3) // 4          # ceil(5 m^2/4)
    val = M1(N0, m, crude=True) * N0 / (m * m)
    N2 = 2 * m * m
    val2 = M1(N2, m, crude=True) * N2 / (m * m)
    return m, float(val), float(val2)


# ------------------------------------------------------------ 3. Q checks
def load_q_tables():
    import q_t_enum as Qm
    tables = {}
    for fname in ("q_t_enum.json", "q_t_enum12.json"):
        d = json.load(open(fname))
        coeffs = d["coeffs"]
        if "q" in coeffs:      # q_t_enum12 layout
            coeffs = {"12": coeffs}
        for m, c in coeffs.items():
            q = {int(k): v for k, v in c["q"].items()}
            e = {}
            for k, v in c["e"].items():
                V, prof = k.split("|")
                e[(int(V), ast.literal_eval(prof))] = v
            tau = {int(k): v for k, v in c["tau"].items()}
            tables[int(m)] = (q, e, tau)
    return Qm, tables


def q_checks():
    Qm, tables = load_q_tables()
    out = {"viol": [], "m4_equality_E1": True, "checked_points": 0}
    for m in sorted(tables):
        if m < 2:
            continue
        Ns = list(range(2, 400)) + [4 * m * m + d for d in (0, 1, 5)] + [8 * m * m, 10 ** 4, 10 ** 6]
        for N in Ns:
            s = Qm.stats_for(N, m, tables)
            Qc = s["Q(Omega^c)"]
            E1 = Fraction(m * (m - 2) * (N - 2), 6 * N * (N - 1))
            low = E1 * (1 - Fraction(m * (m - 2) * (2 * N - 3), 4 * N * (N - 1)))
            out["checked_points"] += 1
            if not (low <= Qc <= E1):
                out["viol"].append(("8.4", m, N, float(Qc), float(low), float(E1)))
            if m == 4 and Qc != E1:
                out["m4_equality_E1"] = False
            if N >= m:
                TVD = s["TV(U,D)"]
                TVQ = s["TV(U,Q)"]
                qA = Fraction(A_count(N, m), dfact(m - 1) * (N * (N - 1) // 2) ** (m // 2))
                x = Fraction(m * (m - 2) * (2 * N - 1), 4 * N * (N - 1))
                if not (x - x * x / 2 <= 1 - qA <= x):
                    out["viol"].append(("8.2", m, N))
                if not (Qc <= TVQ <= TVD + 1 - qA):
                    out["viol"].append(("8.6a", m, N))
                bmax = max(TVD - (1 - qA), Fraction(0)) / qA
                if not (TVQ <= Qc + bmax + Fraction(m * (m - 2), 4 * N * (N - 1))):
                    out["viol"].append(("8.6b", m, N))
                rho = Fraction(2 * m * (m - 2), 3 * (N - m + 1))
                if not (TVQ >= rho / 2 * (1 - TVD)):
                    out["viol"].append(("8.6c", m, N))
                if m >= 4 and N >= 4 * m * m:
                    Pm = Fraction(m * (m - 2), N)
                    s2 = Fraction(m * m, N)
                    if not (Pm / 3 * (1 - Fraction(3, 4) * s2) <= TVQ <= Pm / 3 * (1 + Fraction(68, 10) * s2)):
                        out["viol"].append(("8.6d", m, N))
                    if not (TVQ <= Fraction(9, 10) * s2):
                        out["viol"].append(("8.6d-0.9", m, N))
    return out


def main():
    out = {"python": sys.version, "checks": {}}
    ms = list(range(2, KMAX + 1, 2))
    with Pool(30) as pool:
        scans = pool.map(scan_m, ms)
    out["checks"]["scan"] = scans
    allv = [(r["m"], r["viol_TV_le_rho"][:5]) for r in scans if r["viol_TV_le_rho"]]
    out["checks"]["TV_le_rho_all_N_ge_m_violations(m<=60)"] = allv
    out["checks"]["lower_bound_violations"] = [(r["m"], r["viol_lower"][:5]) for r in scans if r["viol_lower"]]
    out["checks"]["max_over_m_of_sup_N_NTV_over_m2"] = max(r["max_NTV_over_m2"] for r in scans)
    out["checks"]["max_TV_over_rho_below_4m2"] = max(r["max_TV_over_rho_below_4m2"] for r in scans)
    best = max((r for r in scans if r["m"] >= 4), key=lambda r: r["max_TV_over_rho_below_4m2"])
    out["checks"]["argmax_TV_over_rho_below_4m2_(m,N)"] = (best["m"], best["argmax_ratio_N"])
    out["checks"]["max_NTV_over_m2_below_4m2"] = max(r.get("max_NTV_over_m2_below_4m2", 0.0) for r in scans)
    rats = [r["TV_over_rho_at_4m2"] for r in scans if "TV_over_rho_at_4m2" in r]
    out["checks"]["TV_over_rho_at_N=4m^2_range_4<=m<=60"] = [min(rats), max(rats)]
    out["checks"]["viol_6.5_or_6.6"] = [(r["m"], r.get("viol_6.5", [])[:3], r.get("viol_6.6(1)", [])[:3])
                                        for r in scans if r.get("viol_6.5") or r.get("viol_6.6(1)")]
    print("scan done", time.time() - T0, flush=True)
    # 2. TV <= M1 (exact h) on m <= 30, all N in [m, 2m^2] and some larger
    m1v = []
    maxratio = 0.0
    for m in range(4, 31, 2):
        for N in list(range(m, 2 * m * m + 1, max(1, m // 4))) + [4 * m * m, 10 ** 5]:
            w = W(N, m)
            tv = Fraction(w - A_count(N, m), w)
            M = M1(N, m)
            if tv > M:
                m1v.append((m, N))
            if N >= 4 * m * m:
                P = P2(N, m)
                Pthm = Fraction(2 * m * (m - 2), 3 * (N - m + 1)) * Fraction(N, N - m + 2) ** 3 + \
                    Fraction(63, 10) * m * (m - 2) * (m - 4) / Fraction(N - m + 1) ** 2
                if not (tv <= M <= Pthm) or (P is not None and M > P):
                    m1v.append(("chain", m, N))
                maxratio = max(maxratio, float(Pthm * N / (m * m)))
    out["checks"]["TV_le_M1_le_P_violations"] = m1v
    out["checks"]["max_P_N_over_m2_on_N>=4m^2_m<=30"] = maxratio
    print("M1 done", time.time() - T0, flush=True)
    # 3. Table of Theorem 6.5 Step 3
    tab = {}
    for m in range(4, 19, 2):
        v = P2(2 * m * m, m)
        tab[m] = float(v)
    out["checks"]["P2(2m^2,m)_m=4..18"] = tab
    # 4. computer-assisted claim: N0*M1bar(N0)/m^2 at N0=ceil(5m^2/4), m<=200
    with Pool(50) as pool:
        mb = pool.map(m1bar_check, list(range(4, 201, 2)))
    out["checks"]["max_M1bar_N/m^2_at_ceil(5m^2/4)"] = max(v for _, v, _ in mb)
    out["checks"]["argmax_m"] = max(mb, key=lambda t: t[1])[0]
    out["checks"]["max_M1bar_N/m^2_at_2m^2"] = max(v for _, _, v in mb)
    # monotonicity of N*M1bar spot check
    mono = True
    for m in (4, 6, 8, 12, 20):
        prev = None
        for N in range((5 * m * m + 3) // 4, 6 * m * m, max(1, m // 2)):
            val = M1(N, m, crude=True) * N
            if prev is not None and val > prev:
                mono = False
            prev = val
    out["checks"]["N*M1bar_nonincreasing_spot(m in 4,6,8,12,20)"] = mono
    print("M1bar done", time.time() - T0, flush=True)
    # 5. Lemma M / (SG-3) on exact h table
    viol, eq, cells = [], 0, 0
    for (k, v), hv in HT.items():
        if (k - 2 * v + 2) % 2:
            continue
        g = (k - 2 * v + 2) // 2
        if g < 0 or v > 31:
            continue
        cells += 1
        bound = Fraction(factorial(k)) * Fraction(v) ** (v - 3) * Fraction(v ** 3 - v, 36) ** g / factorial(g)
        if hv > bound:
            viol.append((v, k))
        if hv == bound:
            eq += 1
    out["checks"]["LemmaM_cells_nonzero_h"] = cells
    out["checks"]["LemmaM_violations"] = viol
    out["checks"]["LemmaM_equalities"] = eq
    # 6. m=4 closed form
    ok4 = all(Fraction(W(N, 4) - A_count(N, 4), W(N, 4)) == Fraction(16 * N - 30, 3 * N * N + N - 12)
              for N in range(4, 2000))
    out["checks"]["m4_closed_form_(16N-30)/(3N^2+N-12)_N<=2000"] = ok4
    # 7. Q checks
    out["checks"]["Q"] = q_checks()
    print("Q done", time.time() - T0, flush=True)
    # 8. cross-check author's exact TV values against mine
    auth = json.load(open("../u1-author-a/out_tv.json"))
    mism, cmp = [], 0
    for rec in auth["grid"]:
        N, m = rec["N"], rec["m"]
        if m > KMAX or N < m or rec.get("TV_exact") is None:
            continue
        mine = Fraction(W(N, m) - A_count(N, m), W(N, m))
        theirs = Fraction(rec["TV_exact"])
        cmp += 1
        if mine != theirs:
            mism.append((N, m))
    out["checks"]["author_TV_exact_cells_compared"] = cmp
    out["checks"]["author_TV_exact_mismatches"] = mism
    out["seconds"] = time.time() - T0
    with open("review_a_checks.json", "w") as f:
        json.dump(out, f, indent=1, default=str)
    c = out["checks"]
    for k, v in c.items():
        if k in ("scan",):
            continue
        print(k, ":", v if not isinstance(v, dict) or k != "Q" else {kk: vv for kk, vv in v.items()})
    print("seconds", round(out["seconds"], 1))


if __name__ == "__main__":
    main()
