"""E3 (TV(U,Q), Q(Omega^c)) and E5 (delta for C5(ii)) for even m <= 12, all N.

Inputs (all produced in this directory):
  pattern_counts.json   Method PAT (patterns.py)
  evenword_counts.json  Method EVENWORDS (evenwords.py), v <= 7, k <= 12
  qdef_checks.json      Method QDEF (qprocess.py), small (N,m)
  t_validation.json     T procedures on all words, small (N,m)

Polynomials in N are kept in the binomial basis: f(N) = sum_v F[v] C(N,v),
where F[v] is the number of words on [v] using all v points (an integer).
  PAT:  F[v] = sum over canonical words with v points of v!/2^d.
  COMP: component recursion (components.py) with ProfileRing values seeded
        by EVENWORDS counts on [v], v <= k/2+1 (the connected counts vanish
        beyond, checked on the seeds available).
The two must agree for every m, multiplicity profile and v.

Quantities (|Omega| from CLASSDP, validated in E1/E2):
  I_lambda(N)  identity words whose letter multiplicities form profile lambda
               (all parts even);  c(lambda) = prod (part-1)!!
  Z = (m-1)!! M^(m/2),  Q(w) = c(w)/Z for w with all multiplicities even.
  Q(Omega)   = sum_lambda c(lambda) I_lambda / Z
  TV(U,Q)    = Q(Omega^c) + sum_lambda I_lambda * max(0, c(lambda)/Z - 1/|Omega|)
  U(Omega \\ Even) = 1 - sum_lambda I_lambda / |Omega|
  |T|, delta = 1 - |T|/|Omega|.

Usage: python3 -B e3_e5.py
"""

import json
from fractions import Fraction
from math import comb, factorial

from components import (
    ProfileRing,
    connected_from_surjective,
    surjective,
    surjective_from_connected,
)
from meta import Run
from omega_classdp import omega_classdp_mitm

MMAX = 12


def dfact(k):
    r = 1
    while k > 1:
        r *= k
        k -= 2
    return r


def c_of(profile):
    r = 1
    for p in profile:
        r *= dfact(p - 1)
    return r


def setpartitions_with_sizes(profile):
    m = sum(profile)
    den = 1
    mult = {}
    for s in profile:
        den *= factorial(s)
        mult[s] = mult.get(s, 0) + 1
    for k in mult.values():
        den *= factorial(k)
    return factorial(m) // den


def falling(x, k):
    r = 1
    for i in range(k):
        r *= x - i
    return r


def forward_differences(vals):
    out = []
    cur = list(vals)
    while cur:
        out.append(cur[0])
        cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
    return out


def stirling1_signed(nmax):
    s = [[0] * (nmax + 1) for _ in range(nmax + 1)]
    s[0][0] = 1
    for n in range(1, nmax + 1):
        for k in range(1, n + 1):
            s[n][k] = s[n - 1][k - 1] - (n - 1) * s[n - 1][k]
    return s


S1 = stirling1_signed(40)


def binom_to_monomial(coeffs):
    deg = len(coeffs) - 1
    p = [Fraction(0)] * (deg + 1)
    for V, c in enumerate(coeffs):
        if c == 0:
            continue
        for j in range(V + 1):
            p[j] += Fraction(c * S1[V][j], factorial(V))
    return p


def evalb(coeffs, n):
    return sum(c * comb(n, v) for v, c in enumerate(coeffs))


def pat_polys(pc):
    """From pattern rows -> dict cat -> profile -> list F[v] (v = 0..m)."""
    out = {}
    for m_str, blob in pc["by_m"].items():
        m = int(m_str)
        cats = {"all": {}, "id": {}, "T": {}}
        for prof, v, d, is_id, is_T, cnt in blob["rows"]:
            prof = tuple(prof)
            w = Fraction(cnt * factorial(v), 2**d)
            assert w.denominator == 1
            w = int(w)
            for cat, flag in (("all", True), ("id", is_id), ("T", is_T)):
                if flag:
                    arr = cats[cat].setdefault(prof, [0] * (m + 1))
                    arr[v] += w
        out[m] = cats
    return out


def comp_polys(ew):
    """Component recursion with EVENWORDS seeds -> dict m -> cat -> profile -> F[v]."""
    vmax_seed = 7
    kmax = MMAX
    res = {}
    vanish = {}
    for cat in ("id", "T"):
        W = [[{} for _ in range(kmax + 1)] for _ in range(vmax_seed + 1)]
        for v in range(vmax_seed + 1):
            W[v][0] = {(): 1}
        for key, rows in ew["by_vk"].items():
            v, k = map(int, key.split(","))
            el = {}
            for prof, is_id, is_T, cnt in rows:
                flag = is_id if cat == "id" else is_T
                if flag:
                    p = tuple(prof)
                    el[p] = el.get(p, 0) + cnt
            W[v][k] = el
        S = surjective(W, ProfileRing)
        C = connected_from_surjective(S, ProfileRing)
        viol = []
        for v in range(vmax_seed + 1):
            for k in range(kmax + 1):
                if v >= 2 and 2 * (v - 1) > k and C[v][k]:
                    viol.append([v, k])
                for p, x in C[v][k].items():
                    if x < 0:
                        viol.append(["negative", v, k, list(p), x])
        vanish[cat] = viol
        Ctr = [[C[v][k] if 2 * (v - 1) <= k else {} for k in range(kmax + 1)] for v in range(vmax_seed + 1)]
        Sfull = surjective_from_connected(Ctr, kmax, kmax, ProfileRing, unit={(): 1})
        for m in range(0, kmax + 1, 2):
            dst = res.setdefault(m, {}).setdefault(cat, {})
            for v in range(m + 1):
                for p, x in Sfull[v][m].items():
                    dst.setdefault(p, [0] * (m + 1))[v] += x
    return res, vanish


def main():
    run = Run()
    pc = json.load(open("pattern_counts.json"))
    ew = json.load(open("evenword_counts.json"))
    qd = json.load(open("qdef_checks.json"))
    tv_ = json.load(open("t_validation.json"))

    P = pat_polys(pc)
    Cp, vanish = comp_polys(ew)

    # ---- normalisation check of PAT: all even words by profile
    norm_ok = True
    for m, cats in P.items():
        for prof, F in cats["all"].items():
            r = len(prof)
            for n in list(range(0, 30)) + [100, 1000]:
                M = n * (n - 1) // 2
                if evalb(F, n) != setpartitions_with_sizes(prof) * falling(M, r):
                    norm_ok = False
        # every even profile of m must be present
    # ---- PAT vs COMP
    agree = {}
    for m in range(2, MMAX + 1, 2):
        ok = True
        for cat in ("id", "T"):
            a = {p: F for p, F in P[m][cat].items() if any(F)}
            b = {p: F for p, F in Cp[m][cat].items() if any(F)}
            if a != b:
                ok = False
        agree[m] = ok
    print("normalisation ok:", norm_ok, " PAT==COMP:", agree, " vanish:", vanish)

    # ---- |Omega| polynomial (binomial basis) from CLASSDP forward differences
    omega_poly = {}
    for m in range(0, MMAX + 1, 2):
        fd = forward_differences([omega_classdp_mitm(n, m) for n in range(m + 3)])
        assert all(x == 0 for x in fd[m + 1:])
        omega_poly[m] = fd[: m + 1]

    Ns_base = list(range(2, 41)) + [48, 50, 64, 80, 96, 100, 128, 150, 200, 256, 300, 400, 500, 512,
                                   1000, 1024, 2048, 4096, 10**4, 10**5, 10**6, 10**9]
    e3 = {}
    e5 = {}
    for m in range(2, MMAX + 1, 2):
        ID = P[m]["id"]
        TT = P[m]["T"]
        Fe = [sum(F[v] for F in ID.values()) for v in range(m + 1)]
        Fq = [sum(c_of(p) * F[v] for p, F in ID.items()) for v in range(m + 1)]
        Ft = [sum(F[v] for F in TT.values()) for v in range(m + 1)]
        Fo = omega_poly[m]
        # sanity: T subset Even-identity subset Omega coefficientwise (counts on [v] using all points)
        assert all(Ft[v] <= Fe[v] <= Fo[v] for v in range(m + 1))
        po = binom_to_monomial(Fo)
        pe = binom_to_monomial(Fe)
        pq = binom_to_monomial(Fq)
        pt = binom_to_monomial(Ft)
        # Z(N) = (m-1)!! (N(N-1)/2)^(m/2) as monomial coefficients
        zc = [Fraction(0)] * (m + 1)
        # (N^2 - N)^(m/2) = sum_j C(m/2, j) N^(m-j) (-1)^j
        h = m // 2
        for j in range(h + 1):
            zc[m - j] += Fraction(dfact(m - 1) * comb(h, j) * (-1) ** j, 2**h)
        lim_tvq = (po[m - 1] - pe[m - 1]) / po[m]
        lim_qc = (zc[m - 1] - pq[m - 1]) / zc[m]
        lim_delta = (po[m - 1] - pt[m - 1]) / po[m]
        lim_tvd = (po[m - 1] - Fraction(dfact(m - 1) * S1[m][m - 1], 2**h)) / po[m]
        Ns = sorted(set(Ns_base + [m * m, 2 * m * m, 4 * m * m, 16 * m * m, m**4]))
        rows3, rows5 = [], []
        z_le_omega_from = None
        for n in Ns:
            M = n * (n - 1) // 2
            om = omega_classdp_mitm(n, m)
            assert om == evalb(Fo, n)
            Z = dfact(m - 1) * M**h
            Iby = {p: evalb(F, n) for p, F in ID.items()}
            ev = sum(Iby.values())
            qid = sum(c_of(p) * x for p, x in Iby.items())
            q_om = Fraction(qid, Z)
            pos = sum(x * max(Fraction(0), Fraction(c_of(p), Z) - Fraction(1, om)) for p, x in Iby.items())
            tvq = (1 - q_om) + pos
            u_odd = 1 - Fraction(ev, om)
            T = evalb(Ft, n)
            A = dfact(m - 1) * falling(n, m) // 2**h
            assert A <= T <= ev <= om
            delta = 1 - Fraction(T, om)
            tvd = 1 - Fraction(A, om) if n >= m else None  # D(N,m) undefined for N < m
            if Z <= om and z_le_omega_from is None:
                z_le_omega_from = n
            if Z > om:
                z_le_omega_from = None
            rows3.append({
                "N": n, "Omega": om, "Z": Z, "even_identity_words": ev, "c_weighted_identity": qid,
                "Q_Omega_complement": 1 - q_om, "TV_U_Q": tvq, "U_odd_multiplicity": u_odd,
                "Z_le_Omega": Z <= om, "TV_equals_U_odd": tvq == u_odd,
                "N_TV_float": float(n * tvq), "N_QOmc_float": float(n * (1 - q_om)),
            })
            rows5.append({
                "N": n, "Omega": om, "T": T, "A": A, "delta": delta, "TV_U_D": tvd,
                "N_delta_float": float(n * delta), "delta_over_TVUD_float": float(delta / tvd) if tvd else None,
            })
        e3[str(m)] = {
            "m": m,
            "PAT_equals_COMP": agree[m],
            "even_identity_by_profile_binomial_coeffs": {",".join(map(str, p)): F for p, F in ID.items()},
            "c_by_profile": {",".join(map(str, p)): c_of(p) for p in ID},
            "limit_N_TV_U_Q": lim_tvq, "limit_N_TV_U_Q_float": float(lim_tvq),
            "limit_N_Q_Omega_complement": lim_qc, "limit_N_Q_Omega_complement_float": float(lim_qc),
            "Z_le_Omega_for_all_tabulated_N_from": z_le_omega_from,
            "rows": rows3,
        }
        e5[str(m)] = {
            "m": m,
            "PAT_equals_COMP": agree[m],
            "T_binomial_coeffs": Ft,
            "limit_N_delta": lim_delta, "limit_N_delta_float": float(lim_delta),
            "limit_N_TV_U_D": lim_tvd,
            "rows": rows5,
        }
        print("m=%2d  lim N*TV(U,Q)=%s  lim N*Q(Om^c)=%s  lim N*delta=%s  lim N*TV(U,D)=%s  Z<=Omega from N=%s" % (
            m, lim_tvq, lim_qc, lim_delta, lim_tvd, z_le_omega_from))

    # ---- cross-checks against QDEF and direct T counts
    qcheck = []
    for case in qd["cases"]:
        n, m = case["N"], case["m"]
        row = next((r for r in e3[str(m)]["rows"] if r["N"] == n), None) if str(m) in e3 else None
        if row is None:
            continue
        a = Fraction(int(case["TV_U_Q"][0]), int(case["TV_U_Q"][1]))
        b = Fraction(int(case["Q_Omega_complement"][0]), int(case["Q_Omega_complement"][1]))
        qcheck.append({"N": n, "m": m, "TV_match": a == row["TV_U_Q"], "QOmc_match": b == row["Q_Omega_complement"]})
    tcheck = []
    for case in tv_["cases"]:
        n, m = case["N"], case["m"]
        row = next((r for r in e5[str(m)]["rows"] if r["N"] == n), None)
        if row is not None:
            tcheck.append({"N": n, "m": m, "T_all_words_bruteforce": case["T"], "T_PAT": row["T"],
                           "match": case["T"] == row["T"]})
    for key, rows in ew["by_vk"].items():
        v, k = map(int, key.split(","))
        Td = sum(c for prof, i, t, c in rows if t)
        Ed = sum(c for prof, i, t, c in rows if i)
        r5 = next((r for r in e5[str(k)]["rows"] if r["N"] == v), None)
        r3 = next((r for r in e3[str(k)]["rows"] if r["N"] == v), None)
        if r5 is not None:
            tcheck.append({"N": v, "m": k, "T_evenwords_direct": Td, "T_PAT": r5["T"], "match": Td == r5["T"],
                           "even_identity_direct": Ed, "even_identity_PAT": r3["even_identity_words"],
                           "match_even_identity": Ed == r3["even_identity_words"]})
    q_ok = all(x["TV_match"] and x["QOmc_match"] for x in qcheck)
    t_ok = all(x["match"] and x.get("match_even_identity", True) for x in tcheck)
    print("QDEF checks ok:", q_ok, len(qcheck), " direct T checks ok:", t_ok, len(tcheck))

    run.write("e3_tv_uq.json", {
        "task": "E3 exact TV(U(N,m),Q(N,m)) and Q(Omega(N,m)^c)",
        "methods": "PAT polynomials (== COMP polynomials for every m <= 12), |Omega| by CLASSDP; "
                   "spot checks by QDEF (definition of Q) on small (N,m)",
        "PAT_normalisation_ok": norm_ok,
        "PAT_equals_COMP": agree,
        "connected_vanishing_violations": vanish,
        "qdef_crosschecks": qcheck,
        "qdef_all_match": q_ok,
        "by_m": e3,
    })
    run.write("e5_delta.json", {
        "task": "E5 exact delta = U(Omega \\ T) for C5(ii), transpositions",
        "T_definition": "words reducible to the empty word by t t -> empty and swaps of adjacent disjoint transpositions",
        "T_decision": "T_GREEDY inside PAT; T_MATCH inside EVENWORDS/COMP; T_BFS (literal) on all words for small (N,m)",
        "methods": "PAT polynomials == COMP polynomials (independent seeds and T test) for every m <= 12",
        "PAT_equals_COMP": agree,
        "direct_crosschecks": tcheck,
        "direct_all_match": t_ok,
        "by_m": e5,
    })


if __name__ == "__main__":
    main()
