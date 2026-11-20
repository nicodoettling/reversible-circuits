"""Coordinator check of the witness refuting the blind referee's B5 caveat.

Claim refuted: "global parameters of G are fully visible to U_S(m;id) when diam <= m/2".
Witness: S = {+1,-1}; G = Z/(m+1) (diameter m/2 for even m) versus Z.
Checks, for even m in {2,4,6,8}: the two libraries have the same identity words at every length k <= m,
and diam(C_{m+1}) = m/2, although the groups differ.  Usage: python3 -B u1b5_witness.py OUT.json
"""
import json, sys
from itertools import product
out = {}
for m in (2, 4, 6, 8):
    n = m + 1
    same = all({w for w in product((1, -1), repeat=k) if sum(w) % n == 0} == {w for w in product((1, -1), repeat=k) if sum(w) == 0} for k in range(0, m + 1))
    diam = max(min(x, n - x) for x in range(n))
    out[str(m)] = {"identity_words_agree_for_all_k_le_m": same, "diam_C_m_plus_1": diam}
    assert same and diam == m // 2
    print("m=%d: identity words of Z/%d and Z agree for all lengths <= %d; diam(C_%d) = %d" % (m, n, m, n, diam))
json.dump(out, open(sys.argv[1], "w"), indent=1)
