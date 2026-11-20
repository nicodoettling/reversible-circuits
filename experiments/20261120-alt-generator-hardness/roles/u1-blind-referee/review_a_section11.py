#!/usr/bin/env python3
"""Phase-2 review, Section 11 of proof-a.md: recompute the conditional bound
S_DYZ(N,m) = sum_{v=2}^{k+1} C(N,v) v^(v-3) (k)_(v-1) (4/N'^2)^(v-1)
             (1 + (v^3-v)/(9 N'^2))^(k-v+1)  -  N(N-1)k/N'^2
(m = 2k, N' = N-m+1) and its maxima of S_DYZ*N/m^2 over even 4<=m<=40 at
N = m^2, 2m^2, 4m^2, 1000m^2; also check S_DYZ >= TV exactly (it must, if
the imported majorant holds; the majorant itself was checked on the exact
h-table in review_a_checks.py).
Run: python3 -B review_a_section11.py -> review_a_section11.json
"""
import json
from fractions import Fraction
from math import comb

from a2_structure import build_tables
from common import A_count, falling

_, AT, _ = build_tables(40)


def S_DYZ(N, m):
    k = m // 2
    Np = N - m + 1
    tot = Fraction(0)
    for v in range(2, k + 2):
        tot += comb(N, v) * Fraction(v) ** (v - 3) * falling(k, v - 1) * Fraction(4, Np * Np) ** (v - 1) \
            * (1 + Fraction(v ** 3 - v, 9 * Np * Np)) ** (k - v + 1)
    return tot - Fraction(N * (N - 1) * k, Np * Np)


def main():
    out = {}
    bad = []
    for mult in (1, 2, 4, 1000):
        worst, wm = 0.0, None
        for m in range(4, 41, 2):
            N = mult * m * m
            s = S_DYZ(N, m)
            w = sum(comb(N, V) * AT[(m, V)] for V in range(m + 1))
            tv = Fraction(w - A_count(N, m), w)
            if tv > s:
                bad.append((m, N))
            r = float(s * N / (m * m))
            if r > worst:
                worst, wm = r, m
        out[f"N={mult}m^2"] = {"max_S_DYZ_N_over_m2": worst, "argmax_m": wm}
    out["S_DYZ_below_TV_violations"] = bad
    with open("review_a_section11.json", "w") as f:
        json.dump(out, f, indent=1)
    print(out)


if __name__ == "__main__":
    main()
