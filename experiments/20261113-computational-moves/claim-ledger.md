# Claim ledger

## Current Disposition: Foreground Audit of 2026-11-14

This section supersedes the historical author-status table below. Intake
commit733b264 preserves every original statement and correction. The complete
[reconciliation](reviews/20261114-audit/reconciliation-v1.md) binds the exact
reports, qualifications, regressions and remaining gaps. Same-model reviews
are correlated and do not constitute external certification. No sampler or
hardness assumption is established by this audit.

| IDs | Current status | Surviving scope / failed inference | Evidence / action |
| --- | --- | --- | --- |
| L1-L4 | proved (internally reviewed, scoped) | Exact prefix/failure law, norm estimates and identity-window claims under their stated coset, symmetry, feasibility and nonnegative-error hypotheses | R1 blind report, exact-current coordinator proof inspection; preserve all boundaries |
| L5-L6 | proved (internally reviewed, scoped) | Dense-regime counting necessity; not an impossibility theorem for all short computational targets | R1; general proof; keep target distinction |
| L7-L8 | proved (internally reviewed, scoped) | Quantitative game implications require correct efficient maps, common bounds and resource-class closure; these equivalences do not ground security | R1; retain mirror TV=2/15 and unequal pair masses |
| L9 | unresolved | No efficient reduction from unaided security to the true-sample game is established | Do not insert an unavailable ideal conditional sampler |
| L10-L12 | proved (internally reviewed, scoped) / conditional application | Postprocessing, refresh and exit inequalities survive. Exact uniqueness needs a measure-determining test class; computational obstructions need efficient events and nonnegligible gaps | R1 and G1 clarification; no mixing theorem or arbitrary-start guarantee |
| N1-N2 | conditional route / refuted overinterpretation | Density is a hypothesis of one route, not a mandatory definition of computational usefulness. Small log-group-size alone does not ensure short mixing | G2 cyclic counterexample; user target preferences pending |
| A1-A2 | proved (reviewed, scoped) | Feasible-fiber counting and BRIDGE law; expected fair-bit time, not bounded-depth exact randomness | R2; bit-length endpoints and infeasible inputs explicit |
| A2' | proved sampler / refuted universal lower bound | Exact standard-library sampler survives; density lower bound fails at n=1 and n=2,m=0 | R2-CUBE; proposed corrected scope pending fresh recheck |
| A3 | proved identities / refuted broad scale claim | Ambient Fourier expectation valid for iid unconditioned A; neither per-library density nor n/log n onset follows from M=poly(n) alone | R2; account for rank and even-step subgroup |
| A4-A5 | proved confinement / refuted unqualified consequence | Reducibility needs two realizable parity classes; one matching nonzero word does not suffice at odd length. Unequal laws alone need not yield computational distinction | R2-ODD-CONFINEMENT; 120 connected words at n4,M5,m5 |
| A6,A6c | proved quantitative reduction / conditional hardness | Finder success is at least 1-2^n tau(m)-epsilon; an actual contradictory LCS hardness window remains an unproved premise | R2; no unconditional sampler impossibility |
| A6' | proved bound / refuted blanket implication | Collision bound may be vacuous; a correct factorizer need not find a nonzero codeword | R2-FACTORING; require a nonvacuous quantitative success premise |
| A7(1)-(3) | proved (reviewed, scoped) | Exact finite likelihood ratios and stated t-dependent bounds survive | R2; preserve conditional versus marginal joint laws |
| A7 budget prose | refuted | Quietness for every t<=M-n and a sharp sample budget do not follow and are false as stated | R2-BUDGET: n1,M17,m1000,t16 has joint TV>0.6103096260; use actual B_t bound, not this budget |
| A8 | conditional counting law / unresolved exact primitive | Require feasible parity-augmented affine space and expected-time exact random primitives | R2; rational integer-envelope repair is separate and pending fresh recheck |
| A9-A10 | conditional dictionary / proved existential relation | Ordinary LPN requires specified public/secret/noise laws; a planted bounded-noise relation is neither a uniform word nor a reusable sampler | R2 and R3; no hardness endorsement |
| A11,S1,GA,GB,GC | unresolved / programme proposals | No intermediate sampler, exhaustive shape classification or candidate reduction supplied | Retain only as proposed questions, not assumptions established here |
| W1 | proved algebra, scoped | Transvection formulas valid; Hurwitz map is linear in one label with the other fixed, not jointly linear | R3; distinguish full Lagrangian family from selected span |
| W2 | refuted as word uniqueness | Decoding uniqueness is not ordered-word uniqueness; precise bounded-decoding repair remains separately proposed | R3; independent six-word/single-decoding regression |
| W3 | conditional source reading / refuted exactness and stationarity inferences | Listed source operations transform instances; flooding and uniform-key claims are approximate, and a library-changing automorphism is not a fixed-law free move | R3 source locators; Appendix C not audited |
| W4-W5 | empirical peeling / proved rank inequality with conditional use | Seeded peeling reproduced, not universal. Noise-rank regime needed for an attack; new quantitative repair requires fresh recheck | R3; keep GL and Sp transvection lengths distinct |
| W6-W7 | unresolved / conditional identification | Public commutative algebra alone supplies no noisy decoder; additive symmetric-code identification requires code and noise in the same shear subgroup | R3; no general Sp-noise or sympLPN transfer |
| E1-E2,C1 | empirical / conjectured, unchanged | Small-case length and density data do not imply asymptotic mixing. R3 supplies a separate GL rank-length proof, not a Sp length theorem | Keep source/model distinction; no new walk theorem |
| C2-C3 | conditional, restricted dictionary | sympLPN is additive with an isotropic full-rank ensemble and qubit noise, not all L0 iid-library results verbatim. Augmented-library analogy is not a secret word-sampling trapdoor | R2/R3; fixed-versus-generated target still a user choice |

Three full reviews have been performed. Their negative verdicts are not
missing reviews: R2/R3 reject the packages as written while retaining the
listed restricted results. Proposed repairs do not inherit old verdicts.
Read [target options](reviews/20261114-audit/target-options-v1.md) before any
new work package. The paused Codex campaign is unaffected.

## Historical Author Ledger at Intake 733b264

The wording and statuses below are preserved as the reviewed input, not the
current effective verdict. In particular the old pending-review banner and
the quiet-budget/unique-word claims are superseded above.

Coordinator-owned. Status labels: `proved | conditional | empirical |
conjectured | refuted | unresolved`. "proved (author)" means a written proof
plus exact finite checks by the same agent; it becomes "proved (reviewed)"
only after the review named in the last-but-one column is recorded. Same-model
reviews are correlated and are not external certification.

R1 status (2026-11-13): the R1 reviewer was cut off by an API rate limit
before writing a report. Its independent checker `reviews/R1_check.py`
(output `reviews/R1_check.out.txt`) confirms every numbered statement of
`proofs/c-dense.md` numerically (179,119 checks) and refuted two sentences,
both now corrected (row L8; the exchangeability reason in section 5). No proof
reading exists, so rows L1-L12 stay "pending R1". R2 produced nothing; R3 was
never launched.

| ID | Claim | Status | Assumptions | Evidence / artifact | Independent check | Action |
| --- | --- | --- | --- | --- | --- | --- |
| L1 | Exact formula `TV(U_S(m;id), Q_{m,r}) = (1/2) sum_g p_k(g) \|p_r(g^-1)/p_m(id) - 1\|`, equal to the prefix-marginal distance | proved (author) | none | `proofs/c-dense.md` Lemma 1; literal enumeration equals formula in 19 tiny cases (`results.jsonl`, record `literal`) | review R1 pending | keep pending R1 |
| L2 | C-dense: `TV <= eps/(1-eps)` (pointwise) and `TV <= (d_r + eta(1+d_k))/(1-eta)` (chi-square), under COSET | proved (author) | COSET, `p_m(id) > 0` | `proofs/c-dense.md` Theorem; both bounds asserted exactly on every `(m,r)` of 12 models | review R1 pending | keep pending R1 |
| L3 | `eps_inf(j) <= chi_{j1} chi_{j2}`; for symmetric steps `\|G_0\| p_{2j}(id) - 1 = chi_j^2`; `chi` nonincreasing | proved (author) | COSET; symmetry for the identity | Lemmas 3, 4; asserted exactly | review R1 pending | keep pending R1 |
| L4 | Windows: every cyclic window of length `m - r` of a uniform identity word is at distance exactly `TV(U, Q_{m,r})` from iid | proved (author) | none | Corollary W; rotated-window distances equal the formula in the literal cases | review R1 pending | keep pending R1 |
| L5 | Counting bound: `chi_j <= eps` forces `\|S\|^j >= \|G_0\|/(1+eps^2)`; dense regime needs `m >= 2 log(\|G_0\|/(1+eps^2))/log\|S\|` | proved (author) | symmetric steps for the `m` form | Proposition N; asserted on all models | review R1 pending | keep pending R1 |
| L6 | In the all-transposition model the `1/2`-dense regime needs `m >= (1-o(1)) N`; a sampler writing dense words is `Omega(N)`. Dense words of `poly(log N)` gates need `log\|G\| = poly(log N)` | proved (author) | L5 | Corollary N1; numeric bound `0.745N .. 0.951N` for `N = 10 .. 10^6` | review R1 pending | keep pending R1; this is the precise form of "transpositions are too local" |
| L7 | Computational C-dense: `(W_1, Comp(W_1))` is secure for `U_S(m;id)` iff `PF[m-r, r]`, up to `TV(U,Q)` | proved (author) | none | Theorem C | review R1 pending | keep pending R1; an equivalence, not a grounding |
| L8 | With INV and E3 at `k = r`: `PF1` iff `PF0` and `PU2`; `PU2[r]` is the security of the symmetric sampler for `U_S(2r;id)` up to `TV(U_S(2r;id), Q_{2r,r})` (corrected 2026-11-13; the earlier "exactly" was refuted by the R1 checker) | proved (author) | INV, E3, distinguisher class closed under `F`, `eval` | Proposition C2, Remark C3 | review R1 pending | keep pending R1 |
| L9 | `PF0` alone implies `PF1` | unresolved | - | Remark C3: the obvious reduction needs a true sample of `U_S(r;h)` | none | open question; no separating example known |
| L10 | Free moves: a `U`-preserving efficient map cannot increase any distinguishing advantage | proved (author) | none | Lemma F | review R1 pending | keep pending R1 |
| L11 | Heat-bath = Stat + Forget; canonical form + pseudo-mixing chain gives a refresh with perfect Forget | proved (author) | none | Lemma H, Corollary H1 | review R1 pending | keep pending R1 |
| L12 | A decidable low-conductance set or computable invariant refutes pseudo-mixing from a compatible start | proved (author) | none | Lemma P | review R1 pending | keep pending R1 |
| N1 | Nontriviality criterion: use the `eps`-dense regime `theta_m = \|G_0\|p_m(id) - 1 <= eps^2` instead of pointwise mixing time | proved (author) for the stated properties; the choice itself is a design decision | L2-L5 | `definitions.md` section 6 | review R1 pending | adopted; user may veto (see STATE open decisions) |
| N2 | Two tracks: Track A small groups (`log\|G\| = poly(log N)`), Track B large groups (never statistically dense in `poly(log N)` gates) | proved (author) as a consequence of L5 | L5 | `definitions.md` section 6 | review R1 pending | user decision on priority after WP3 |
| A1 | L0 dictionary: `eval_A(w) = A c(w)`; fiber counts `W_m(\|c\|;M)`; `U_A(m;g)` is the law `W_m(\|c\|)` on a coset of `ker A`, then a uniform arrangement | proved (author) | none | `proofs/l0-abelian.md` Lemma A1; enumeration on ten libraries | review R2 pending | keep pending R2 |
| A2 | BRIDGE samples words with a prescribed parity vector exactly; with the standard library `{e_i}` every fiber of `(F_2)^n` is sampled exactly in `poly(log N, m)`, including the dense regime `m = (n/2) ln n + Theta(n)` | proved (author) | none | Lemma A2, Corollary A2'; exact output law checked on 9 fibers and all endpoints at `(n,m) = (3,4),(3,6),(4,6)` | review R2 pending | keep pending R2; this is the statistical `M-polylog` control at L0 |
| A3 | `theta_m(A) = sum_{y != 0} (1 - 2 wt(y^T A)/M)^m`, and `E_A theta_m(A) = (2^n - 1) tau(m)` for uniform `A` | proved (author) | even `m` for nonnegativity | Lemma A3; exact over all matrices in 12 parameter sets | review R2 pending | keep pending R2 |
| A5 | At L0 Hurwitz moves preserve the multiset of gates, and block moves of length `r < d_min/2` preserve the parity vector; the local chain is reducible when light codewords exist | proved (author) | none | Propositions A4, A5; seeded library with `d_min = 5` | review R2 pending | keep pending R2; "computational Hurwitz" is vacuous in abelian models |
| A6 | Over a public uniformly random library, a computational-global sampler in the dense regime, or any factorization algorithm at length `r`, solves light-codeword search `LCS(n, M, m)` resp. `LCS(n, M, 2r)` | proved (author) | none for the reduction | Propositions A6, A6' | review R2 pending | keep pending R2 |
| A6c | No efficient sampler for `U_A(m;0)` exists for public random libraries in the dense, light window | conditional | hardness of `LCS` in that window (its relation to LPN is one-directional; exponential hardness is an unverified lead) | A6 | review R2 pending | keep as conditional pending R2; assumption is an obstruction here, not a resource |
| A7 | Quiet planting: `TV(Planted_1, Null_1) <= (2^n - 1) tau(m)` with an exact formula; a `t`-word bound; sample budget `t <= M - n` is sharp | proved (author) | even `m` | Theorem A7; exhaustive over all matrices (12 sets for `t=1`, 5 for `t=2`) | review R2 pending | keep pending R2; statistical, no assumption; equals full-group-library triviality (A7') |
| A8 | Saturated regime `m >= (M/2)(ln M + 1)`: exact sampler for every library at L0 | proved (author) | none | Proposition A8; cube and acceptance bounds checked for `M = 6..12` | review R2 pending | keep pending R2 |
| A9 | D3 at L0 with unit-vector noise is decision decoding of a random `[n,k]` code (LPN with `n` samples) | proved (author) | none | Remark A9 | review R2 pending | keep pending R2; closes the L0 part of C2 |
| A10 | A structured D3 instance is a library containing one planted identity word of prescribed shape | proved (author) | none | Remark A10 | review R2 pending | keep pending R2; supports C3 (H1 shape), still to be checked against the paper in WP2 |
| A11 | Efficient sampling of the L0 Gibbs law between the `LCS`-hard window and saturation | unresolved | - | `proofs/l0-abelian.md` section 5 | none | not on the critical path |
| S1 | An assumption-grounded sampler must be Shape I (keyed library with planted relations) or Shape II (public conjugation-closed library where finding is easy); L0 has no robust Shape II instance | conjectured (programme-level reading of A5-A7) | - | `proofs/l0-abelian.md` section 8 | none | use to organize WP3-WP5; raise with user |
| W1 | Transvection dictionary: `T_u, T_v` commute iff `u ⊙ v = 0`; `C T_v C^-1 = T_{Cv}`; Hurwitz move on labels is `(a,b) -> (b, a + (a ⊙ b) b)`; for orthogonal `a_i`, `prod T_{a_i}^{x_i} = 1 + (sum x_i a_i a_i^T) Omega` with diagonal `Ax` | proved (author) | none | `source-audit.md` section 4; exhaustive for `n = 1, 2, 3` (`results.jsonl`, unit WP2) | review R3 pending | keep pending R3; this is the bridge from the paper's vectors to L2 |
| W2 | In the paper's regime (`p = Theta(1/sqrt n)`) the planted word of a structured instance is asymptotically unique (first moment `<= (2^n-1) Vol(2w)/(4^n-1)`), so hiding is purely computational; in the abundant regime planting is statistically quiet (A7). The assumption and the dense sampling target are in opposite regimes | proved (author) for the first-moment bound; the "opposite regimes" sentence is a reading | transitivity of `Sp_2n(F_2)` on nonzero vectors (checked `n <= 3`; standard) | `source-audit.md` T3; table at `n = 128..4096` (not small at `n <= 512` with a 6-sd weight cap) | review R3 pending | keep pending R3 |
| W3 | None of the paper's proof steps is a computational move on words: the Clifford change of basis is an automorphism relabeling, noise symmetrization is statistical flooding | proved (author) by inspection | Appendix C not read | `source-audit.md` T5 | review R3 pending | keep pending R3 |
| W4 | O1: public generators that are single transvections can be peeled greedily by `rank(Z-1)` below the diameter | empirical | seeds 17, 29, 43; `GL_16`, `GL_24` over `F_2` | `results.jsonl` record `peeling_by_rank`: 195-200 of 200 exact below the diameter, bit error about 1/2 beyond | none | constrains WP5: code generators must be far from the identity in the noise metric |
| W5 | O2: for commuting (isotropic) generators, `rank(prod T_{a_i}^{x_i} E - 1) <= n + rank(E-1)` in dimension `2n`, so a comparison with a uniform group element is decided by rank | proved (author) for the inequality; typical rank of a uniform symplectic matrix is an unverified standard fact | - | `source-audit.md` section 5 | none | WP3: verify the typical-rank statement |
| W6 | O3: a public abelian subgroup with a public commutative span is decodable by linear algebra | conjectured | - | `source-audit.md` section 5 | none | WP3/WP6 |
| W7 | The abelian shadow of D3 at L2 (commuting transvections of one Lagrangian) is rank-metric decoding of a code spanned by rank-one symmetric matrices | proved (author) for the identification; hardness not assessed | - | `source-audit.md` section 4 | review R3 pending | WP5/WP6 |
| GA | Assumption shape "dense public elements, short noise" (AGENTS.md baseline) in a matrix group | unresolved | - | `source-audit.md` section 6 | none | WP5 candidate; WP6 attack pass |
| GB | Assumption shape "long subset products of short generators" (Cayley-hash-type preimage) | unresolved | - | `source-audit.md` section 6 | none | WP5 candidate; WP6 attack pass |
| GC | Assumption shape "noisy conjugated subgroup" in the style of LSN | unresolved | - | `source-audit.md` section 6 | none | WP5 candidate; WP6 attack pass |
| E1 | Over `F_2`, transvection word length equals `rank(g-1)` on all of `GL_2`, `GL_3`, `GL_4`; diameters 2, 3, 4 | empirical (exact finite fact) | - | `results.jsonl`, record `transvection_length` | none | general statement is a literature lead for WP3 |
| E2 | Dense onset (least even `m` with `theta_m <= 1/4`): `GL_3(F_2)` 6, `GL_4(F_2)` 8, `S_6` 10, `F_2^10` 18 | empirical (exact finite fact) | - | `results.jsonl`, record `dense_onset` | none | no asymptotic inference |
| C1 | In `GL_n(F_2)` the transvection walk has dense onset `2n + O(1)` and bounded relaxation time | conjectured | Hildebrand-type cutoff (unverified lead) | E1, E2 for `n = 3, 4` only | none | WP3: verify source; Magma character check for `n = 5, 6` |
| C2 | D3 dictionary: Hamming/LPN at L0; qubit weight/sympLPN at L1; rank of `g-1`/rank-metric decoding at L2 | proved (author) for L0 (A9) and L1 (`source-audit.md` T1, with the correction that the paper's group is abelian, so L1 is L0 in dimension `2n`); conjectured for L2 | - | `proofs/l0-abelian.md` A9; `source-audit.md` T1, section 4 | review R3 pending | L2 part in WP3 |
| C3 | sympLPN is an H1-type assumption: a keyed library with one planted relation (Shape I); the planted word is the secret key, not an output | proved (author) by inspection of the source | statements of the paper as printed | `source-audit.md` T3, T6 | review R3 pending | settled as stated |
