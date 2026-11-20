#!/usr/bin/env python3
"""Exact low-order coefficients of Gamma(c) = sum_j g_j c^j (terms with
k-v-1 = j), using exact h(k,v) for k <= 60 (a2_structure.build_tables), and the
genus-0 values h(2v-2,v) used in the report.  Coefficient g_j receives
contributions only from k <= 2j+4, so g_j is exact for j <= 28.
Run: python3 -B gamma_series.py -> gamma_series.json
"""
import json
from fractions import Fraction
from math import factorial

from a2_structure import build_tables

_, _, h = build_tables(60)
g = {}
for (k, v), hv in h.items():
    if k < 4:
        continue
    j = k - v - 1
    term = Fraction(2) ** (k // 2) * Fraction(k) ** (2 * v - 3 * k // 2) * Fraction(hv, factorial(v) * factorial(k))
    g[j] = g.get(j, 0) + term
out = {"g_j": {str(j): str(g[j]) for j in sorted(g) if j <= 8},
       "g_j_float": {str(j): float(g[j]) for j in sorted(g) if j <= 8},
       "h_small": {f"{k},{v}": hv for (k, v), hv in sorted(h.items()) if k <= 10}}
with open("gamma_series.json", "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps(out, indent=1))
