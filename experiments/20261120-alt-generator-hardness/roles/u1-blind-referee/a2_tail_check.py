#!/usr/bin/env python3
"""Check the two analytic tail inequalities used for Gamma(c) (c <= 1/3):
 (T1) for crude terms tau_cr(k,v) = 2^(k/2) c^(k-v-1) k^(2v-3k/2) (v(v-1)/2)^(k-1)/(v!k!),
      sum_{v=2}^{k/2+1} tau_cr(k,v) <= (16/15) tau_cr(k,k/2+1);
 (T2) r(j) = tau_top(j+1)/tau_top(j) equals the closed form
      c (j/(j+1))^(j-1) ((j+2)/j)^(2j-1) (j+1)(j+2)/(8j(2j+1))
      and is <= (c e^3/16) e^(3/(2j)) (1+3/j+2/j^2).
Exact rational arithmetic except the final comparison with e.
Run: python3 -B a2_tail_check.py -> a2_tail_check.json
"""
import json
import math
from fractions import Fraction
from math import factorial


def tau_cr(k, v, c):
    return Fraction(2) ** (k // 2) * c ** (k - v - 1) * Fraction(k) ** (2 * v - 3 * k // 2) \
        * Fraction(v * (v - 1), 2) ** (k - 1) / (factorial(v) * factorial(k))


def main():
    out = {"T1_max_ratio_sum_over_top": {}, "T2_max_closed_form_err": 0.0, "T2_violations": 0}
    for c in [Fraction(1, 3), Fraction(2, 7), Fraction(2, 15)]:
        worst = Fraction(0)
        for k in range(4, 161, 2):
            top = tau_cr(k, k // 2 + 1, c)
            s = sum(tau_cr(k, v, c) for v in range(2, k // 2 + 2))
            worst = max(worst, s / top)
        assert worst <= Fraction(16, 15)
        out["T1_max_ratio_sum_over_top"][str(c)] = float(worst)
        for j in range(2, 400):
            t0 = tau_cr(2 * j, j + 1, c)
            t1 = tau_cr(2 * j + 2, j + 2, c)
            r = t1 / t0
            closed = c * Fraction(j, j + 1) ** (j - 1) * Fraction(j + 2, j) ** (2 * j - 1) \
                * Fraction((j + 1) * (j + 2), 8 * j * (2 * j + 1))
            assert r == closed, j
            bound = float(c) * math.e ** 3 / 16 * math.exp(1.5 / j) * (1 + 3 / j + 2 / j ** 2)
            if float(r) > bound * (1 + 1e-12):
                out["T2_violations"] += 1
    with open("a2_tail_check.json", "w") as f:
        json.dump(out, f, indent=1)
    print(out)


if __name__ == "__main__":
    main()
