# Exact-version referee report for the DSD embedding

Sources first retrieved 14:23:48 UTC after blind-r1b-dsd-v1.md froze. The separate parent-released finite result j006 had been read at 14:15:54 UTC after the same blind assessment.

| r1-established-reduction source | SHA-256 |
|---|---|
| syndrome-proof-001.md | b429c52cfd5cd688ee8e5b88fc496f7f70e762a9fd8f013d13f00936869b0bd2 |
| syndrome_001.py | c667af0c51cc0e6334f142e6cdd39bec1e4a25ffc73af244c89828c844c38844 |
| j006-raw-v1.json | 80d1b124b5b80dba2d022b5018b8e666c1a9fcf2b688729bdcaa7ca39c378dd7 |

**Verdict.** Accept the explicit conditional computational reduction to the framed *proper literal sublanguage*, and accept the unconditional rejection against the full uniform M1 bridge. The assumption here is explicitly the parameter-specific independent-H fixed-weight DSD game; this review establishes no conjectured rate of its best attack or equivalence to average-case hardness for another family.

For k=isqrt(s//15), n=2k, t=n//16, all parameter values k have exactly the consecutive s interval [15k²,15(k+1)²−1]. The null output conditional on full row rank H is uniform in H and all x: the elimination zeroes all other pivot rows, randomizes exactly the free coordinates and reconstructs every pivot without imposing conditions on the discarded bits. This is uniform over each affine fiber. The left-null vector union bound gives rank defect ≤(2^k−1)2^{-2k}; both branches simply output zero^m there. In the planted source, the restricted-weight lexicographic unranking increments correctly including forced last positions, and the bounded fair-bit modulo error is ≤2^{-λ}. Use of one fresh H per call matches the single challenge hybrid and keeps fixed only the public K144 s.

The frame gives two copies of each bit in a known fixed order, encoding kn matrix entries and n vector bits. The ordinary bit-polynomial product puts row i in the half-open interval of width 2n−1 and indeed reads y_i from its central term. Overwriting those exact bits with the supplied y in the group coefficient makes the claim an actual obligation of the shear. All degrees are below 4k²<s, so the nonzero difference on a false equation moves the stated basis vector. The frame and trailing padding are neutral; the body [e₀₁(F),e₁₂(X)]e₀₂(Z) has zero coefficient iff the equation holds. The conservative 173k² prebound follows from the claimed inequalities even at k=1, and the odd padding correction fits 36s. The frame is injective on accepted triples because y is determined by H,x. Thus the true null-law TV relative to U_E includes only the rank defect. A uniform equation count on (H,y,x) would fail without such an injective frame or other literal multiplicity calculation.

The reduction handles many-to-one indexing in the required uniform model. Given k one can locally simulate either DSD branch at every associated s with negligible error, and therefore estimate signed test gaps rather than hardwire a favorable s or assume common signs. A fixed nonnegligibility exponent gives polynomial repetition, a union bound over O(k) parameters ensures correct orientation and a fresh independent actual challenge supplies the advantage on the witness subsequence. The one-item hybrid uses efficiently generated complementary samples, and all error losses polynomial in q remain negligible.

Under U_s the mass of words starting with 00 or 11 equals 2 Z_{m−2}/Z_m, with Z_m≥144 Z_{m−2} by the disjoint square-prefix embeddings. Thus its real-always-true framing test has advantage ≥1−2/144. This applies to rank-deficient fallback as well as full-rank outputs. The direct conditional embedding therefore leaves the sole full-law bridge obligation untouched.

The finite j006 output records all 12 full-rank s=15 equations distinguished, 840 full-rank systems and 184 deficient systems for the 2×4 test, and 18 ordinary draws. These are deterministic finite checks/seeded point-evaluation evidence under the stated script and no evidence for the cryptographic assumption. The reviewed arithmetic also relies on the separately hash-bound linear ring sweep proved in referee-core-and-ring-v1.md.
