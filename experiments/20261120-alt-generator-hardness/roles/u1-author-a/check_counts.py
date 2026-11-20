#!/usr/bin/env python3
"""Exact small-case checks for the counting lemmas behind Statement A.

Run:  python3 -B check_counts.py            (writes out_counts.json)

What is checked (all exact integer arithmetic):

 C1  |Omega(N,m)| by four methods on 2 <= N <= 12, even m <= 12:
       character formula, cycle-type DP (all cells), Cayley-graph closed walks
       (N <= 8), literal enumeration (tiny cells).
       Regression values 27, 120, 3936.
 C2  Claim A1 on real data: literal enumeration of T_N^m, membership test for
       A(N,m), A subset of Omega, |A| against the closed formula.
 C3  Lemma 3.2 (parity and support bound), Lemma 3.3 / Corollary 3.4
       (components) and the counting formula of Lemma A.1 on real data: every
       identity word is classified by the multiset of (v_i, k_i) of its support
       components; tallies are compared with
           m!/prod k_i! * (N)_V/prod v_i! * prod h(v_i,k_i) / prod mult!.
 C4  h(v,k) table (Lemma 3.5): zero unless k even and k >= 2(v-1); crude
       bound h(v,k) <= C(v,2)^(k-1); the values h(2,k)=1, h(3,4)=24 used in
       the proof; literal enumeration of h for small (v,k); comparison with
       Hurwitz's formula (2v-2)! v^(v-3) (empirical side remark, not used).
 C5  |B| / |A| = 2 m (m-2) / (3 (N-m+1)) for the one-triangle class B
       (Proposition 4.1), by literal enumeration.
 C6  Marking identity and incidence inequality (Lemmas 5.1, 5.2 of
       proof-a.md) on the literally enumerated cells:
         sum_w X_{v,q}(w) = C(N,v) C(m,2q) h(v,2q) |Omega(N-v, m-2q)|,
         |Omega(N-v,m-2q)| C(m,2q) (2q-1)!! rising(N-m+1,2q) / 2^q
              <= C(m/2,q) |Omega(N,m)|            (when N >= m),
       where X_{v,q}(w) is the number of support components of type (v,2q).
 C7  Lemma A.6: the class-count vectors u_i for S_4 (number of words of
       length i over T_4 whose product has a given cycle type), the one-step
       transition numbers between cycle types, |Omega(4,6)| = 3936, and the
       decomposition 3936 = h(4,6) + 4*240 + 6 + 90 with h(4,6) = 2880.
"""
import json
import sys
import time
from fractions import Fraction
from itertools import product
from math import comb, factorial

import lib_exact as L

t0 = time.time()
out = {"script": "check_counts.py", "python": sys.version.split()[0]}
ok_all = True


def note(msg):
    print(f"[{time.time() - t0:7.1f}s] {msg}", flush=True)


# ---------------------------------------------------------------- C1
grid = {}
mismatch = []
walk_cache = {}
for N in range(2, 13):
    if N <= 8:
        walk_cache[N] = L.W_walk(N, 12)
    for m in range(0, 13, 2):
        a = L.W_char(N, m)
        b = L.W_cycle_dp(N, m)
        rec = {"char": a, "cycle_dp": b}
        if N <= 8:
            rec["walk"] = walk_cache[N][m]
        if a != b or (N <= 8 and a != rec["walk"]):
            mismatch.append((N, m))
        grid[f"{N},{m}"] = rec
    # odd lengths are empty
    for m in (1, 3, 5):
        assert L.W_cycle_dp(N, m) == 0
        if N <= 8:
            assert walk_cache[N][m] == 0
brute_cells = [(2, 2), (2, 4), (2, 6), (3, 2), (3, 4), (3, 6), (4, 2), (4, 4), (4, 6), (5, 4), (5, 6), (6, 4)]
brute = {}
for (N, m) in brute_cells:
    v = L.W_brute(N, m)
    brute[f"{N},{m}"] = v
    if v != L.W_char(N, m):
        mismatch.append((N, m, "brute"))
regress = {"3,4": 27, "4,4": 120, "4,6": 3936}
for k, v in regress.items():
    N, m = map(int, k.split(","))
    if not (L.W_char(N, m) == v == L.W_cycle_dp(N, m) == brute[k]):
        mismatch.append((k, "regression"))
out["C1_Omega_grid"] = {
    "cells": {k: v["char"] for k, v in grid.items()},
    "methods_agree": not mismatch,
    "mismatch": mismatch,
    "brute_cells": brute,
    "regression": regress,
}
ok_all &= not mismatch
note(f"C1 done, mismatches={mismatch}")

# ---------------------------------------------------------------- C2
a1 = {}
a1_ok = True
for (N, m) in [(2, 2), (3, 2), (4, 2), (5, 2), (3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (4, 6), (5, 6), (6, 6)]:
    T = L.transpositions(N)
    cntA = 0
    subset = True
    for w in product(T, repeat=m):
        if L.in_A(w):
            cntA += 1
            if not L.is_identity_word(w, N):
                subset = False
    formula = L.size_A(N, m)
    a1[f"{N},{m}"] = {"enumerated": cntA, "formula": formula, "A_subset_Omega": subset}
    if cntA != formula or not subset:
        a1_ok = False
out["C2_A1"] = {"cells": a1, "ok": a1_ok}
ok_all &= a1_ok
note(f"C2 done ok={a1_ok}")

# ---------------------------------------------------------------- C4 (table first; used by C3)
cc = L.ConnectedCounts(L.W_char)
VMAX, KMAX = 9, 16
h_table = {}
c4_ok = True
c4_viol = []
for v in range(2, VMAX + 1):
    for k in range(0, KMAX + 1):
        hv = cc.h(v, k)
        h_table[f"{v},{k}"] = hv
        feasible = (k % 2 == 0 and k >= 2 * (v - 1) and k >= 2)
        if hv < 0:
            c4_ok = False
            c4_viol.append((v, k, "negative"))
        if not feasible and hv != 0:
            c4_ok = False
            c4_viol.append((v, k, "nonzero outside range"))
        if feasible and hv <= 0:
            c4_ok = False
            c4_viol.append((v, k, "zero inside range"))
        if k >= 1 and hv > comb(v, 2) ** (k - 1):
            c4_ok = False
            c4_viol.append((v, k, "crude bound"))
small_vals = {"h(2,2)": cc.h(2, 2), "h(2,4)": cc.h(2, 4), "h(2,6)": cc.h(2, 6), "h(3,4)": cc.h(3, 4),
              "h(3,6)": cc.h(3, 6), "h(4,6)": cc.h(4, 6)}
c4_ok &= (small_vals == {"h(2,2)": 1, "h(2,4)": 1, "h(2,6)": 1, "h(3,4)": 24, "h(3,6)": 240, "h(4,6)": 2880})
for k in range(2, 41, 2):
    c4_ok &= (cc.h(2, k) == 1)
    c4_ok &= (cc.h(3, k) == (3 ** (k - 1) - 3 if k >= 4 else 0))
hurwitz = {}
for v in range(2, 13):
    lhs = cc.h(v, 2 * v - 2)
    rhs = Fraction(factorial(2 * v - 2) * v ** v, v ** 3)
    hurwitz[str(v)] = {"h": lhs, "matches_(2v-2)!v^(v-3)": lhs == rhs}


def h_brute(v, k):
    cnt = 0
    for w in L.identity_words_brute(v, k):
        types, _, _ = L.component_types(w, v)
        if types == ((v, k),):
            cnt += 1
    return cnt


h_brute_cells = {}
for (v, k) in [(2, 2), (2, 4), (2, 6), (3, 2), (3, 4), (3, 6), (3, 8), (4, 4), (4, 6), (4, 8), (5, 6), (5, 8)]:
    hb = h_brute(v, k)
    h_brute_cells[f"{v},{k}"] = hb
    if hb != cc.h(v, k):
        c4_ok = False
        c4_viol.append((v, k, "brute mismatch", hb, cc.h(v, k)))
out["C4_h_table"] = {"h": h_table, "ok": c4_ok, "violations": c4_viol, "small_values": small_vals,
                     "hurwitz_minimal": hurwitz, "h_brute": h_brute_cells,
                     "range": f"2<=v<={VMAX}, 0<=k<={KMAX}; h(2,k), h(3,k) to k=40"}
ok_all &= c4_ok
note(f"C4 done ok={c4_ok} viol={c4_viol}")

# ---------------------------------------------------------------- C3 and C5
c3 = {}
c3_ok = True
for (N, m) in [(2, 4), (3, 4), (4, 4), (5, 4), (6, 4), (8, 4), (3, 6), (4, 6), (5, 6), (6, 6), (7, 6), (3, 8), (4, 8), (5, 8), (4, 10)]:
    tally = {}
    nA = 0
    nB = 0
    lemma1 = True
    total = 0
    for w in L.identity_words_brute(N, m):
        total += 1
        types, letters, verts = L.component_types(w, N)
        tally[types] = tally.get(types, 0) + 1
        for (v, k) in types:
            if k % 2 or k < 2 * (v - 1):
                lemma1 = False
        isA = L.in_A(w)
        nA += isA
        # A is exactly the class "all components are (2,2)"
        if isA != all(t == (2, 2) for t in types):
            c3_ok = False
        if sorted(types) == sorted([(2, 2)] * (m // 2 - 2) + [(3, 4)]):
            nB += 1
    cell_ok = lemma1 and total == L.W_char(N, m) and nA == L.size_A(N, m)
    pred = {}
    for types, cnt in tally.items():
        V = sum(v for v, k in types)
        val = Fraction(factorial(m) * L.falling(N, V))
        mult = {}
        for (v, k) in types:
            val = val * cc.h(v, k) / (factorial(k) * factorial(v))
            mult[(v, k)] = mult.get((v, k), 0) + 1
        for c in mult.values():
            val /= factorial(c)
        pred[types] = val
        if val != cnt:
            cell_ok = False
    # C5: |B| = |A| * 2m(m-2) / (3(N-m+1)) when N >= m
    if N >= m:
        rho = Fraction(2 * m * (m - 2), 3 * (N - m + 1))
        if Fraction(nB) != rho * nA:
            cell_ok = False
    # C6: marking identity and incidence inequality
    def Wconv(j, k):
        if k == 0:
            return 1
        return L.W_char(j, k) if j >= 2 else 0
    marking_ok = True
    incidence_ok = True
    for q in range(1, m // 2 + 1):
        for v in range(2, q + 2):
            lhs = sum(cnt * sum(1 for t in types if t == (v, 2 * q)) for types, cnt in tally.items())
            rhs = comb(N, v) * comb(m, 2 * q) * cc.h(v, 2 * q) * Wconv(N - v, m - 2 * q) if v <= N else 0
            if lhs != rhs:
                marking_ok = False
        if N >= m:
            ris = 1
            for i in range(2 * q):
                ris *= (N - m + 1 + i)
            for v in range(0, min(N, q + 1) + 1):
                if Wconv(N - v, m - 2 * q) * comb(m, 2 * q) * L.double_factorial_odd(2 * q - 1) * ris \
                        > comb(m // 2, q) * total * 2 ** q:
                    incidence_ok = False
    cell_ok = cell_ok and marking_ok and incidence_ok
    c3[f"{N},{m}"] = {
        "Omega": total, "A": nA, "B_one_triangle": nB, "lemma1_holds": lemma1,
        "marking_identity_holds": marking_ok, "incidence_inequality_holds": incidence_ok,
        "types": {str(list(k)): v for k, v in sorted(tally.items())},
        "formula_matches": cell_ok,
    }
    c3_ok &= cell_ok
    note(f"C3 cell {(N, m)} total={total} ok={cell_ok}")
out["C3_decomposition"] = {"cells": c3, "ok": c3_ok}
ok_all &= c3_ok

# ---------------------------------------------------------------- C7
def cycle_type(p):
    seen = [False] * len(p)
    lens = []
    for i in range(len(p)):
        if not seen[i]:
            l = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            lens.append(l)
    return tuple(sorted(lens, reverse=True))


T4 = L.transpositions(4)
names = {(1, 1, 1, 1): "1^4", (2, 1, 1): "2.1^2", (3, 1): "3.1", (2, 2): "2^2", (4,): "4"}
u = []
for i in range(0, 7):
    vec = {}
    for w in product(T4, repeat=i):
        ct = names[cycle_type(L.word_product(w, 4))]
        vec[ct] = vec.get(ct, 0) + 1
    u.append(vec)
u_expected = [
    {"1^4": 1},
    {"2.1^2": 6},
    {"1^4": 6, "3.1": 24, "2^2": 6},
    {"2.1^2": 120, "4": 96},
    {"1^4": 120, "3.1": 864, "2^2": 312},
    {"2.1^2": 3936, "4": 3840},
]
trans = {}
from itertools import permutations as _perms
for sigma in _perms(range(4)):
    a = names[cycle_type(sigma)]
    row = {}
    for (x, y) in T4:
        q = list(sigma)
        q[x], q[y] = q[y], q[x]          # sigma o (x y)
        b = names[cycle_type(tuple(q))]
        row[b] = row.get(b, 0) + 1
    if a in trans and trans[a] != row:
        ok_all = False
    trans[a] = row
trans_expected = {"1^4": {"2.1^2": 6}, "2.1^2": {"1^4": 1, "3.1": 4, "2^2": 1}, "3.1": {"2.1^2": 3, "4": 3},
                  "2^2": {"2.1^2": 2, "4": 4}, "4": {"3.1": 4, "2^2": 2}}
cell46 = c3["4,6"]["types"]
c7_ok = (u[:6] == u_expected) and (u[6].get("1^4") == 3936) and (trans == trans_expected) and \
        (cell46 == {"[(2, 2), (2, 4)]": 90, "[(2, 6)]": 6, "[(3, 6)]": 960, "[(4, 6)]": 2880})
out["C7_lemma_A6"] = {"u_vectors": u, "transitions": trans, "types_Omega(4,6)": cell46, "ok": c7_ok}
ok_all &= c7_ok
note(f"C7 done ok={c7_ok}")

out["all_ok"] = bool(ok_all)
out["seconds"] = round(time.time() - t0, 1)
with open("out_counts.json", "w") as fh:
    json.dump(out, fh, indent=1, sort_keys=True)
note(f"ALL OK = {ok_all}")
sys.exit(0 if ok_all else 1)
