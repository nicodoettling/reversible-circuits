# u1-blind-referee checkpoint

## Phase 2 (exact-version review of u1-author-a/proof-a.md): FINAL

- Reviewed hash `742bf08e...4340` (verified).
- Output: `review-a.md`.
- Supporting scripts: `review_a_checks.py`, `review_a_section11.py`, each
  with a `.json` output.
- Verdict: every numbered result is accepted.  This includes Thm A.8,
  `TV <= rho` on `N >= 4m^2`, whose step-by-step re-derivation found no
  error.
- Corrections are wording or labels only:
  - Section 11: the provenance of (SG-3).
  - Section 12.1: `TV <= rho` for all `N >= m` is proved for even
    `m <= 60` (exhaustive exact scan plus A.8).
  - Section 12.2: implied by 12.1.

## Phase 1 (blind)

Status: FINAL (2026-11-20).  `blind-report.md` is frozen; its SHA-256 is in
`freeze.sha256` (`88bbf28d...3b5577`).  Repository commit 4e5bd9e.  Blind
boundary respected: under RUN/ only `u1/statements.md` was read.

Summary of verdicts (details and proofs in blind-report.md):

- A1 true.
- A2 true: `c = 1/4`, `C = 1.04`.
- A3 true once stated: `TV(U,Q) <= 1.54 m^2/N`, limit `m(m-2)/3`.
- A4 sharp: `c' = 0.27`; `lim N*TV = 2m(m-2)/3`.
- A5 true, with the worst-case caveat.
- A6 resolved.
- B1 and B2 true; root condition superfluous.
- B3: radius optimal; directed out-balls give only `m <= r+1`.
- B4: exact condition; the distance condition is not necessary in general.
- B5 true only after repair.
- C1 true.
- C2 true with hidden hypotheses (uniform model).
- C3: efficiency needed.
- C4 true after repair.
- C5(ii): `delta <= TV(U,D)`, `lim N*delta = m(m-2)/3`.
- C5(iii): consequence stated.
