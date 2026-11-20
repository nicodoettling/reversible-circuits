# Hand-back: u1-blind-referee, phase 2 (Opus 5.5, effort max): exact-version review of proof A

Received by the coordinator 2026-11-20T16:02Z.  Verbatim final message of the
worker.  Review file: `roles/u1-blind-referee/review-a.md`, SHA-256
`ce74f66e52cc88e59e4edf6fd612c57a29ebd99f5bff831a01da2db5d92c7776`.  Reviewed
proof: `roles/u1-author-a/proof-a.md`, SHA-256
`742bf08ef819d4db852791c781b79838aecd0f388ffa206518eaf725df0a4340`.  The
coordinator re-verified that `blind-report.md` still matches `freeze.sha256`.
Usage for this phase: 528,516 tokens, 36 tool uses, 16.3 minutes.

---

Every numbered result in the author's proof of Statement A is correct as stated; I found no error in any statement, constant or range. My review is in review-a.md, and the corrections it asks for are wording and status labels only. The proof file's hash matched 742bf08e...4340 before I read it. My blind report is unchanged and its freeze.sha256 still verifies.

CLAIM 3 (Thm A.8, TV <= rho for N >= 4m^2) has no slack in its leading term, so I re-derived each step:
- The leading term carries no loss: the (3,4)-component term reproduces rho exactly, and the (2,4) term gives rho/(8N') with the safe-direction inequality.
- Every other term (A6, T8, and the sum R^i/i! covering all higher orders) is non-negative, bounded above, and compared against rho^2 <= rho/(1-rho) - rho. The direction is right.
- All constants in Step 4, Lemma A.7 and Lemma A.6 check out.

COMPUTATIONS
- Three of the author's computations are proof ingredients, and I recomputed each independently: the P2(2m^2,m) table in Thm 6.5 matches. The computer-assisted constant matches (maximum 0.926909 at m=12). It depends on using the exact h(3,4)=24; with the crude value 27 it would exceed 1.
- The author's arithmetic, TV-bound, Q and sampler scripts all re-run with no failures.
- My exact TV values match all 145 of the author's grid cells I compared. The Q bounds held at 2,424 (N,m) points. Majorant (SG-3) holds on all 465 nonzero table cells. The S_DYZ evaluations match.

AGAINST MY BLIND REPORT: nothing contradicts in either direction. The author's constants are sharper: 2/3 against my 1.04, 4/13 against my 0.27, and 0.9 against my 1.54 for TV(U,Q). All limits agree.

SECTION 11: checked against the records file and the two cited proof files; the author's descriptions are accurate. I did not re-audit those records' own proofs or the Dubrovin-Yang-Zagier (DYZ) recursion they rely on.

CLOSING LIST

Certified as proved in this version:
1. A1, and TV = 1 - |A|/W.
2. rho/(1+rho) <= TV <= M1 for all N >= m.
3. TV <= rho < (2/3)m^2/N for N >= 4m^2, with 2/3 optimal. Also the first-moment form (Thm 6.4) and Cor A.5.
4. TV <= m^2/N for N >= 2m^2, and TV <= 2m^2/N for all N >= m.
5. TV >= m^2/(3N+m^2) for m >= 4, and lim N*TV = 2m(m-2)/3.
6. Props 8.2 and 8.4 (Q(Omega^c) <= E1, with equality at m=4) and Thm 8.6(a)-(e).
7. Sampler results, Props 9.1-9.3 and Thm 9.4, including the truncation error (3m/2)(17/32)^r.
8. All boundary cases.
9. The computer-assisted range: TV <= m^2/N for N >= ceil(5m^2/4) and even m <= 200.
10. The negative part of Section 11; S_DYZ is correctly labelled conditional.

Needing correction (wording or labels only):
- Section 11: (SG-3) is derived in the S-SPARSE-OLD proof's Section 3 from the imported DYZ recursion and genus-zero value; it is not imported directly from DYZ.
- Section 12.1: my exhaustive exact scan of every N in [m, 4m^2], combined with Thm A.8, proves TV <= rho for all N >= m and every even m <= 60. It stays conjectured for m > 60. On that window TV/rho never exceeds 0.92094.
- Section 12.2: the "sup N*TV/m^2 = 2/3" conjecture follows from 12.1, so it is also proved for every even m <= 60.

Could not verify: the proofs behind the S-SPARSE records and the DYZ recursion, which only the conditional S_DYZ bound uses, and conjecture 12.1 for m > 60.

Files are in roles/u1-blind-referee/:
- review-a.md
- review_a_checks.py
- review_a_checks.json
- review_a_section11.py
- review_a_section11.json
- checkpoint.md (updated)
