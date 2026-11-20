# Hand-back: u1-reviewer-bc (Opus 5.5, effort max): exact-version review of proofs B and C

Received by the coordinator 2026-11-20T16:17Z.  Partial review, cut short by
the wind-down.  Verbatim final message of the worker.  Review file:
`roles/u1-reviewer-bc/review-bc.md`, SHA-256
`74a78d6d71377082c32da62da856d2f806b6797c0609b3436150d23fcdc30aff`.  Reviewed:
`roles/u1-author-bc/proof-b.md` (SHA-256 `b3a9f6a8...69cbf7`) and
`proof-c.md` (SHA-256 `1247409e...0f3f76`).  Usage: 298,254 tokens, 30 tool
uses, 21.8 minutes.

---

This is a partial review, cut short by the wrap-up. All three hashes matched. Every verdict rests on my line-by-line reading. rev_quick.py ran and passed every assertion. My full independent δ recomputation (rev_c_transp.py) was written but not run, so I claim nothing from it.

CERTIFIED PROVED (this exact version):
- B1, Lemmas 2.1–2.3, B2, B2', B2'', B3(a)–(f), B4(1)–(5), B5(1)–(4), B6(1)–(5).
- C1, Lemma C2.1, C2(1)–(2), C3.1–C3.5, C4(1)–(3), C5.i. C5.i uses only the audit-accepted A1/A3 identities and the scoped A6, nothing rejected.
- Lemmas T1–T9, Theorem T10(a)–(c), T11(1)–(2), H1–H3. H4 is accepted as conditional on Sanov's theorem, which follows by a standard ping-pong argument.

NEEDS CORRECTION:
- B5 prose: the ball of radius floor(m/2) *determines* the relations R_m; the converse fails.
- B6(4): needs Lmax ≥ 1.
- C2(3): "no sampler meets F" must read "no uniform sampler".
- C4 item 3: "FIND-HARD self-amplifies" holds only for exact-identity samplers.
- C4 dichotomy: the finder is infinitely-often (on the set where δ is noticeable).
- C3: the author's "unresolved" must be limited to the version that also assumes FIND-HARD.

NOT VERIFIED: the B6 worked-instance table, the E4 tables in proof-b §7, the §7.4 SL_2 δ table, and anything from rev_c_transp.py.

SETTLED POINTS OF DIFFERENCE:
- **C3:** efficiency of T is not needed for C1 or the single-test bound. The strongest correct form is the author's C3.2, equivalent to the referee's T′ form, with σ taken over T∩Ω. As literally posed, C3 is answered yes for a concrete library (the referee's transposition model, conditional on PRGs) and unconditionally against fixed-size circuits. For C2's second sentence only the author's oracle model applies; the non-oracle version is unresolved.
- **C5(ii):** the bounds are proved. They also hold exactly at about 470 values of N ≥ 16m² for each m = 4..12, up to N ≈ 10^18. The author's grid matches the exact reference in all 66 cells.
- **B5:** the author's formulation is the correct and more useful one. The referee's caveat "fully visible when diam ≤ m/2" is refuted: Z and the cycle of length m+1 have the same relations up to length m at even m, although that cycle has diameter m/2.
- **C2/C4:** a fixed library needs a uniform FIND-HARD and a uniform sampler. One sample suffices for the distinguisher; q enters only through the qδ terms and amplification.
- **C5(iii):** C2 says uniform collision resistance of the four-symbol hash (u, v reduced, total length ≤ m with the parity of m) forces advantage ≥ δ_m − η − f. It says nothing about the positive-word hash.

Files are in experiments/20261120-alt-generator-hardness/roles/u1-reviewer-bc/:
- review-bc.md
- checkpoint.md
- rev_quick.py
- rev_quick.json
- rev_c_transp.py (written, not run)
