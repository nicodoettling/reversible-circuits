"""E1: exact |Omega(N,m)| on 2 <= N <= NMAX, 0 <= m <= MMAX by several methods.

Methods (independent code paths):
  CHAR     character formula            (omega_char.py)        all cells
  CLASSDP  cycle-type DP, meet-in-middle (omega_classdp.py)    all cells
  CLASSFULL cycle-type DP, full length, pruned                 all cells
  GROUPDP  DP over the elements of S_N   (omega_groupdp.py)     N <= 8
  BRUTE    literal enumeration of words  (omega_groupdp.py)     M^m <= budget
  COMP_G   component recursion seeded by GROUPDP on S_v, v <= m/2+1
           (components.py), extrapolated to every N            m <= 12

Usage: python3 -B e1_omega.py [NMAX] [MMAX]
"""

import sys
import time
from math import comb

from components import (
    connected_from_surjective,
    count_from_surjective,
    surjective,
    surjective_from_connected,
)
from meta import Run
from omega_char import omega_char_table
from omega_classdp import omega_classdp_full, omega_classdp_mitm
from omega_groupdp import omega_brute, omega_groupdp

BRUTE_BUDGET = 2_000_000
GROUPDP_NMAX = 8


def main():
    run = Run()
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    MMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    Ns = list(range(2, NMAX + 1))
    ms = list(range(0, MMAX + 1))
    timings = {}

    t = time.time()
    char = {n: omega_char_table(n, ms) for n in Ns}
    timings["CHAR"] = time.time() - t

    t = time.time()
    cdp = {n: {m: omega_classdp_mitm(n, m) for m in ms} for n in Ns}
    timings["CLASSDP"] = time.time() - t

    t = time.time()
    cfull = {n: {m: omega_classdp_full(n, m) for m in ms} for n in Ns}
    timings["CLASSFULL"] = time.time() - t

    t = time.time()
    gdp = {n: omega_groupdp(n, ms) for n in Ns if n <= GROUPDP_NMAX}
    timings["GROUPDP"] = time.time() - t

    t = time.time()
    brute = {}
    for n in Ns:
        M = n * (n - 1) // 2
        for m in ms:
            if M**m <= BRUTE_BUDGET:
                brute[(n, m)] = omega_brute(n, m)
    timings["BRUTE"] = time.time() - t

    # COMP_G: seeds from GROUPDP on S_v for v <= 7 (covers m <= 12)
    t = time.time()
    comp = {}
    kmax = min(MMAX, 12)
    vseed = kmax // 2 + 1
    seeds_g = {v: omega_groupdp(v, list(range(kmax + 1))) if v >= 2 else None for v in range(vseed + 1)}
    W = [[0] * (kmax + 1) for _ in range(vseed + 1)]
    for v in range(vseed + 1):
        for k in range(kmax + 1):
            if v <= 1:
                W[v][k] = 1 if k == 0 else 0
            else:
                W[v][k] = seeds_g[v][k]
    S = surjective(W)
    C = connected_from_surjective(S)
    # connected counts for v <= k/2+1 only (others not determined by these seeds)
    Ctrunc = [[C[v][k] if 2 * (v - 1) <= k else 0 for k in range(kmax + 1)] for v in range(vseed + 1)]
    Sfull = surjective_from_connected(Ctrunc, kmax, kmax)
    for n in Ns:
        for m in ms:
            if m <= kmax:
                comp[(n, m)] = count_from_surjective(Sfull, n, m)
    timings["COMP_G"] = time.time() - t

    # vanishing check of connected counts beyond v = k/2+1, using CHAR seeds up to v = MMAX
    t = time.time()
    vmax = MMAX
    Wc = [[0] * (MMAX + 1) for _ in range(vmax + 1)]
    for v in range(vmax + 1):
        tab = omega_char_table(v, list(range(MMAX + 1))) if v >= 2 else None
        for k in range(MMAX + 1):
            Wc[v][k] = (1 if k == 0 else 0) if v <= 1 else tab[k]
    Sc = surjective(Wc)
    Cc = connected_from_surjective(Sc)
    vanish = {"checked_cells": 0, "violations": [], "nonzero_cells": {}}
    for v in range(vmax + 1):
        for k in range(MMAX + 1):
            val = Cc[v][k]
            if v >= 2 and 2 * (v - 1) > k:
                vanish["checked_cells"] += 1
                if val != 0:
                    vanish["violations"].append([v, k, val])
            if val != 0:
                vanish["nonzero_cells"]["%d,%d" % (v, k)] = val
            if val < 0:
                vanish["violations"].append(["negative", v, k, val])
    # also: surjective counts S[v][k] vanish for v > k
    surj_violations = [[v, k] for v in range(vmax + 1) for k in range(MMAX + 1) if v > k and Sc[v][k] != 0]
    timings["VANISH_CHECK"] = time.time() - t

    cells = {}
    all_agree = True
    for n in Ns:
        for m in ms:
            meth = {"CHAR": char[n][m], "CLASSDP": cdp[n][m], "CLASSFULL": cfull[n][m]}
            if n in gdp:
                meth["GROUPDP"] = gdp[n][m]
            if (n, m) in brute:
                meth["BRUTE"] = brute[(n, m)]
            if (n, m) in comp:
                meth["COMP_G"] = comp[(n, m)]
            vals = set(meth.values())
            agree = len(vals) == 1
            all_agree &= agree
            cells["%d,%d" % (n, m)] = {
                "N": n,
                "m": m,
                "value": char[n][m],
                "methods": meth,
                "agree": agree,
            }

    regression = {
        "Omega(3,4)": [cells["3,4"]["value"], 27],
        "Omega(4,4)": [cells["4,4"]["value"], 120],
        "Omega(4,6)": [cells["4,6"]["value"], 3936],
    }
    reg_ok = all(a == b for a, b in regression.values())

    payload = {
        "task": "E1 exact |Omega(N,m)|",
        "definition": "Omega(N,m) = words (t_1..t_m) of transpositions of S_N with t_1*...*t_m = id",
        "convention": "permutation p as tuple, p[x] image of x; (p*q)[x] = p[q[x]] (rightmost first)",
        "grid": {"N": Ns, "m": ms},
        "independence_note": (
            "CHAR (Frobenius/content formula), CLASSDP/CLASSFULL (cycle-type transition counts), "
            "GROUPDP (explicit permutations, multiplication tables), BRUTE (literal words) share no "
            "counting code.  COMP_G uses GROUPDP values on S_v (v <= m/2+1) as seeds and the "
            "support-component recursion; for N > m/2+1 it is an extrapolation, not a copy."
        ),
        "all_methods_agree": all_agree,
        "regression": regression,
        "regression_ok": reg_ok,
        "connected_vanishing_check": {
            "statement": "C[v][k] (connected spanning identity words on v points, length k) = 0 when 2(v-1) > k",
            "seed_method": "CHAR for v <= %d, k <= %d" % (vmax, MMAX),
            "checked_cells": vanish["checked_cells"],
            "violations": vanish["violations"],
            "surjective_vanishing_violations_v_gt_k": surj_violations,
            "nonzero_connected_counts": vanish["nonzero_cells"],
        },
        "timings_seconds": {k: round(v, 3) for k, v in timings.items()},
        "cells": cells,
    }
    out = run.write("e1_omega.json", payload)
    print("wrote", out, "all_agree", all_agree, "regression_ok", reg_ok)
    print("vanishing violations", vanish["violations"], surj_violations)
    print({k: round(v, 2) for k, v in timings.items()})
    # brief table
    print("N\\m " + " ".join("%d" % m for m in ms if m % 2 == 0))
    for n in Ns:
        row = []
        for m in ms:
            if m % 2 == 0:
                c = cells["%d,%d" % (n, m)]
                row.append("%s[%d]" % (c["value"], len(c["methods"])))
        print(n, " ".join(row))


if __name__ == "__main__":
    main()
