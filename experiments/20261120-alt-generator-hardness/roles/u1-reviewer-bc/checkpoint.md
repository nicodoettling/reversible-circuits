# u1-reviewer-bc checkpoint

Role: exact-version reviewer of proof-b.md and proof-c.md (author u1-author-bc).

## Hashes verified (2026-11-20, start of review)

- proof-b.md   b3a9f6a8bd1d9413e9031694db6dad4fb8aa94ad371c373ab3e1930c0569cbf7  OK
- proof-c.md   1247409edcfa4e7cc7fc2449cd7317101503a67fd021ff2503c86f0edd0f3f76  OK
- blind-report 88bbf28df48d921253f377b3c6741ab8d9ee9b48095bf1e8c9ff0f15dd3b5577  OK

## Status

- [x] Read statements.md, GOAL_SPEC Target Contract, proof-b.md, proof-c.md, blind report s3/s4/s6.
- [ ] Abelian audit sources (l0-abelian.md, reconciliation-v1.md, r2-abelian/report.md).
- [ ] Independent recomputation: E4 pairs (B), delta(N,m) grid and T10 bounds (C5(ii)), H3/C5(iii) instances, abelian instance.
- [ ] Write review-bc.md.

## Provisional findings (line-by-line pass of proof-b.md, not yet final)

- B1, Lemmas 2.1-2.3, B2, B2', B2'', B3(a)-(f), B4(1)-(5), B5(1)-(4), B6(1)-(5): proofs check on first pass.
- B5 prose "the same data are encoded by the ball of radius floor(m/2)": only one direction holds
  (ball determines R_m; converse fails, e.g. C_0 vs C_{2r+1} at m = 2r, and (Z/n)^2 vs Z/n).
- B6(4) with Lmax = 0 gives radius -1 (degenerate; read Lmax >= 1).
- Referee B5 caveat "fully visible when diam <= m/2" is FALSE as stated: C_{m+1} vs Z at even m
  (diam C_{m+1} = m/2, same R_m); single-length law: Z/(2r+1) vs Z at m = 2r+2.

## Provisional findings for proof-c.md (first pass)

- C1, Lemma C2.1, Theorem C2(1)-(3), C3.1-C3.5, Theorem C4, dichotomy: proofs check on first pass.
- "FIND-HARD self-amplifies" (C4 remark 3) holds for exact-identity samplers (or when Omega is
  decidable), not for arbitrary FIND adversaries.
- C3: referee's PRG Model 2 (transposition library) answers the literal C3 question for a concrete
  library, conditional on PRGs; author's "unresolved" is correct only for the stronger version with
  FIND-HARD.

## Final state (wrap-up ordered by coordinator)

- review-bc.md written (partial review; verdicts only where checked).
- rev_quick.py / rev_quick.json: all assertions passed (<1 min): T9/T10 constants, c(3,4)=24,
  c_T(3,4)=12, H3 over Z, T10(a)(b)(c) exact on ~470 N >= 16m^2 per m=4..12 (exact-reference
  polynomials), author grid == reference grid (66 cells), abelian n=3,M=6 table.
- rev_c_transp.py written, NOT run (independent delta pipeline); no results claimed from it.
