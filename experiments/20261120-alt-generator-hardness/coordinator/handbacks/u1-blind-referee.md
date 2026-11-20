# Hand-back: u1-blind-referee (Opus 5.5, effort max)

Received by the coordinator 2026-11-20T14:47Z.  Verbatim final message of the
worker.  The harness refused to let the worker write `report.md`, so this
message is its report.  Frozen blind report:
`roles/u1-blind-referee/blind-report.md`, SHA-256
`88bbf28df48d921253f377b3c6741ab8d9ee9b48095bf1e8c9ff0f15dd3b5577`
(verified by the coordinator against `freeze.sha256`).
Usage: 355,489 tokens, 56 tool uses, 43.6 minutes.

---

I wrote blind-report.md and froze it. report.md was NOT written: the harness refused that file for a subagent ("return findings as text"), so its content (pointer to blind-report.md plus the file list) is this message.

VERDICTS (proved unless noted)
- A1: true.
- A2: true as stated.
- A3: true once stated: TV(U,Q) <= TV(U,D) + 1 - Q(A) <= 1.54 m^2/N. N*TV(U,Q) -> m(m-2)/3 and N*Q(Omega^c) -> m(m-2)/6, with two-sided bounds on Q(Omega^c).
- A4: sharp. TV >= 0.27 m^2/N for m >= 4, N >= 4m^2.
- A5: the conclusion is true.
- A6: all boundary cases resolved.
- B1, B2: true.
- B3: radius 2r+1 is optimal (witness Z_{2r+2} vs Z_{2r+3}).
- B4: true. Exact condition: ker(pi) meets {ev_G(w): |w| <= m} only in e.
- B5: true only after repair.
- C1: true.
- C2: true, with hidden hypotheses.
- C3: efficiency of T is needed.
- C4: true after repair.
- C5(ii): delta <= TV(U,D), and N*delta -> m(m-2)/3, half the D limit. T is decidable in O(m^3).
- C5(iii): C2 turns any exact sampler indistinguishable from U into a collision finder for the 4-letter Cayley hash, modulo free reduction.

A2 CONSTANTS: c = 1/4, C = 1.04. TV(U,D) <= 1.04 m^2/N for every even m >= 2 and every N >= 4m^2. This range contains every pair with m <= N^(1/4). Smaller c gives C(1/16) <= 0.74, and C(c) -> 2/3 as c -> 0. The proof is an exact expansion over non-trivial support components. It uses connected-word counts for k <= 60, checked by two independent methods, plus an analytic tail bound.

A4 LIMIT: lim N*TV(U,D) = 2m(m-2)/3 for fixed even m (proved). That is 0, 16/3, 16, 32, 80 for m = 2, 4, 6, 8, 12. For m = 4 the next term is -106/(9N).

FALSE OR IMPRECISE AS WRITTEN
- A2: the range must force N >= m (c <= 2), or D is undefined.
- A5: "poly time" has to mean worst case. No exact fair-coin sampler for D has a bounded worst case (exception (2,2)). A trial budget with an identity-word fallback fixes this at an extra 2^-lambda in TV.
- B2: the root condition f(e)=e' is superfluous. With directed balls only m <= r+1 holds, and that is tight.
- B4: the natural condition ker cap B_m = {e} is not necessary when phi(S) is not inverse-closed (witness Z5xZ5 -> Z5).
- B5: either tautological or false. Once diam <= m/2, every global parameter of G is determined by U.
- C2: for a fixed library the finder assumption fails for non-uniform algorithms whenever delta > 0, so it must be stated for uniform algorithms.
- C3: under a PRG assumption, a sampler can output only T-words and still be indistinguishable from U. Unconditionally this holds against fixed-size circuits. C2 survives only with delta replaced by U(Omega \ T') for an efficiently decidable T' >= T.
- C4: "for each library and length" conflicts with negligibility. The finder is only infinitely-often, and efficient T is required.
- C5(ii): it is ambiguous whether T means one-way rewriting or the congruence. I used rewriting.
- C5(iii): collisions count only modulo free reduction. The positive 2-letter hash is not covered.

FILES (all in experiments/20261120-alt-generator-hardness/roles/u1-blind-referee/)
- blind-report.md, frozen; SHA-256 88bbf28df48d921253f377b3c6741ab8d9ee9b48095bf1e8c9ff0f15dd3b5577 in freeze.sha256
- checkpoint.md
- common.py
- make_tables.py
- Scripts with matching .json output: e1_counts, a2_structure, a2_tail_check, gamma_series, verify_classdp, q_t_enum, q_t_enum12, a5_sampler, b_examples, abelian_instance, c5iii_cayley.

Every exact check E1-E5 passed. Nothing outside the role directory was changed.
