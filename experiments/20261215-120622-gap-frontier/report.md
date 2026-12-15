# A smaller dense threshold and sharper local-mixing bounds

**Coordinator verdict: promote the audited improvements below; keep the sharp transition and N^3 log N all-root target unresolved.** All review is correlated internal mathematical review, with exact finite falsification checks. No external referee or formal proof certification is claimed.

For N>=3 and even m>=C N^(7/2) log N, the original global uniform pair heat bath and K345 chain now satisfy, with d=binom(N,2),

    gap >= c/(m^4 d^3),
    Phi >= c/(m^3 d^3),
    t_mix(epsilon) <= C m^4 d^3 [m log d+log(1/epsilon)].

The sufficient length improves from N^4 log N by sqrt(N). The previous gap denominator m^5d^4 improves by m*d; the conductance denominator improves by d. These are worst-case statements for the unchanged kernels, polynomial in explicit N,m rather than the logarithmic wire count. The sparse slow band C N^(2/3)(log N)^(4/3)<=m<=epsilon N remains unchanged.

## Why the fast regime shrinks

At a reset, put an odd-parity auxiliary deck between the reference and the distance-two discrepancy. Its relative permutation is always a transposition, and the exact gate-by-gate transition kernel is doubly stochastic. Starting it uniformly therefore preserves its unconditional uniform law even when the prescribed reference gates change. The earlier failed approach conditioned that law on survival; this proof instead keeps the unconditional marginal and subtracts the probability of already having coalesced.

Moved-label fallbacks create marked three-cycles. Virtual future certificates, continued even after the real tag is erased, turn a backward copying identity into enough long-cycle encounters. Fair orientation makes those encounters contract with constant probability. This proves O(N^3) distance-two coupling for arbitrary prescribed reference words, upgrading the earlier fixed-gate calculation.

A geodesic intermediate deck lifts that success probability to a decrease from every even distance b. Combining it with the older b²/N² progress gives max{c/N,c b²/N²} success per O(N²) gates. The current-image phase cost is O(min{N³r,N⁴/r}log N); its dyadic sum peaks at r about sqrt(N), producing N^(7/2)log N. Genuine all-root synchronization is preserved, so the existing pointwise preparation and unique-root encoding remain valid.

The gap improvement is separate. Conditional Efron--Stein on the accepted product instruction law compares one instruction replacement at a time, saving m relative to Cauchy--Schwarz across the whole interpolation. Each replacement has a legal O(m) physical route; two full-word rotations carry a connector across the seam. Comparing directly to exact triple heat bath saves d, and a uniform local triple-gap theorem transfers back to the original pair chain.

## What the sparse investigation establishes

A new exact connected-count moment representation bounds safe-square deletion, while the positive DYZ recurrence bounds weighted fragmentation. Safe squares in a sufficiently long donor component can be refreshed to join any two old components, even when neither is the donor. For potential sum v_i², weighted forward merger flow dominates reverse fragmentation.

Precisely, let A_K cap every support component at 2K gates and put R=m−4N−2K. If A_K is nonempty and R>sqrt(2)N, its stationary conditional pair escape is at least

    N(R²−2N²)/[8(K+1)²m(m−1)d_N],

and K345 escape is at least one twelfth of this. Thus every fixed-fraction cap K<=(1/2−epsilon)m has polynomial escape along superlinear lengths. This rules out that family of exponential traps; it does not prove global fast mixing, exclude other cuts, or move the accepted sparse lower bound. Near-total caps, with 2K within O(N) of m, remain outside this result.

## Failed shortcuts retained

An exact S5 example merges all 35 initial distance-two neighbors of the reference but leaves three distance-four entrances distinct. The same six-instruction map has a closed reference and unique even fixed root; composing it after an explicit four-instruction prefix removes every even fixed root. Therefore local neighborhood collapse or unique-root existence cannot replace full half synchronization in the hybrid encoding argument.

The optional general-star proof is retained separately and is not required by the promoted theorem. Average-word synchronization still does not justify deleting exceptional starting words in a worst-case gap proof.

The first quantitative open step is a stronger uniform higher-distance progress estimate, or a different all-root argument. Even a c b/N success bound per O(N²) gates gives only N³ log² N through the current radius schedule; a one-logarithm result needs another refinement. No N³ log N all-root theorem is claimed.

## Validation and dependencies

The coordinator read both new role proofs, their cross-audits, the actual inherited interfaces, and the local triple-gap source. The DYZ primary recurrence and normalization were reopened and checked; see source-audit.md. Exact commands, ranges, seeds and raw outputs are in the role plans/reports and validation.json.

Fresh coordinator replays passed:

- Literal compatible-instruction kernels, exact double stochasticity and reset births for N=3,...,8, including an independently implemented audit.
- 14,348,907 S3 joint instruction tuples for the shared-coordinate splice density; 1,500 routes across three seeds; all identity-word seam/square checks at S3,m4,m6 and S4,m4,m6; rational local triple-gap certificates.
- Both S5 obstruction certificates on every even starting deck.
- Independent character-based connected counts, exact weighted profile flows, cap enumeration, and N=2 / m odd,0,2 boundary checks.

No production sampler changed. Finite checks supplement the proofs and do not infer asymptotic mixing from spectra or simulation. See claim-ledger.md for every promoted, supplementary, refuted and unresolved claim.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
| --- | --- | --- | --- | --- | --- |
| Odd middle deck plus tensorized instruction comparison | Global uniform fixed-length identity fiber under unchanged P2/K345 | Proved and checked splice routes | Inherited square refresh/global comparison | Exact instruction, route, density and triple-gap checks | promote scoped dense theorem |
| Safe-donor merger drift | Conditional escape from named support cap under P2/K345 | Safe square deletion/refresh | Selected mergers change support components | Independent connected counts and exact profile flows | promote cap obstruction; no global mixing claim |
| Local-radius-two replacement for full synchronization | Auxiliary common-map encoding | Actual DM.3 instruction examples | Not a sampler claim | Exact S5 counterexamples | reject |

Manuscript: odd_middle_mixing.tex and superlinear_cap_escape.tex. HANDOFF and the project map record the new frontier while preserving earlier historical statements. Existing unrelated map fingerprint and discovery drift remains explicitly pending. The complete changed-file inventory is changed-files.md.

Final read-only manuscript review: roles/dense_alternatives/manuscript-audit.md accepts both integrated proofs. Its one wording correction was applied. Both 77-page PDFs were rebuilt, with no undefined references/citations; the two new theorem pages were visually inspected. All 25 map unit tests and deterministic rendering pass. The nine pre-existing source fingerprint mismatches and broader inventory drift are retained in the integration receipt.
