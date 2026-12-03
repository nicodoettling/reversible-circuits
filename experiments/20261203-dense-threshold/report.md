# Dense threshold improvement

Date: 2026-12-03 (Europe/Berlin). Verdict: **promote the scoped improvement**.
Project decision: **proof-progress; continue local-chain work only in
restricted length regimes**. The all-length polynomial claim remains refuted.

## Result

For N>=3 and every even m>=C N^6 log N, the original half-lazy uniformly
scanned adjacent-pair exact same-product heat bath on the global uniform
identity-word fiber satisfies, with d=binom(N,2),

    Phi >= c/(m^3 d^4),
    gap >= c/(m^5 d^4),
    t_mix(epsilon) <= C m^5 d^4 (m log d + log(1/epsilon)).

The same orders hold for the project K345 by its existing form comparison.
This improves the previous sufficient N^7 log N length by one power of N.
It covers every initial word without requiring adjacent squares. Constants
are absolute but coarse; polynomial means in explicit N,m, not log N wires.

The complete proof is in
[refreshed_square_mixing.tex](../../papers/transposition_identity_samplers/sections/refreshed_square_mixing.tex).
The earlier November 28 proof is preserved unchanged and supplies the
nonexpansion, extraction, interpolation and congestion lemmas.

## New mechanism and critical audit

Refresh every equal pair in the fixed extracted-pair grid, holding unequal
pairs. This is a stationary legal operation and yields independent uniform
square labels. For discrepancy distance b, a fallback correction followed by
an ordinary correction has probability at least b²/(2N³), compared with the
old N^-4 worst prescribed-square bound. Thus K=O(N^4 log N) fresh squares
synchronize all parity-compatible inputs; preparation costs m>=C dK.

The proof must condition preparation, square refreshes, the reference root,
and instructions jointly per ORIGINAL endpoint. Synchronization probability
need not be large for every realized refreshed word. The joint success bound
3/(16d) gives physical-stage density O(d); unique-root counting cancels the
front-square factor and gives instruction density at most 16/3. The original
splice proof then retains O(d³) stage density and O(m²) route length.

Three analytic workers addressed progress, preparation, and an adversarial
audit. They lacked filesystem/tools, so the coordinator supplied definitions
and excerpts, persisted their reports, inspected the actual source proof and
ran all checks. This is correlated internal proof review with exact checks,
not an independent blind full-source audit, human certification, or formal
verification. The claim ledger records exact dependencies and negative
findings rather than accepting worker agreement as proof.

## What remains between slow and fast

The known slow theorem gives selected pairs on an unbounded sequence within
c N^(2/3)<=m<=C N^(2/3)(log N)^(4/3), with exponential-in-m/log²m slowdown.
It does not establish slow mixing for every N or throughout that band.
At m=4, K345 already has gap>=1/4 and TV<=(3/4)^t because it contains a
whole-word refresh branch. The goal is a sharper eventual fast regime, not
a single monotone slow-below/fast-above statement over every length.

Quadratic m=Theta(N²) mixing remains unresolved. The all-endpoint pair
conductance lemma at lengths Theta(N log N) remains a sufficient route to
all longer lengths. The new identity-only theorem does not supply it.

Further improvements need a structural all-input synchronization certificate,
a more effective fixed-word coupling, or a different preparation/encoding.
Nonexpansion alone cannot reduce the N! test set. A simple cycle-shape
potential increases under a disjoint intervening gate. The present square-
rich bounded-density preparation cannot simply drop its d length factor.
These are method limitations, not lower bounds on the chain's actual mixing.

## Checks and reproducibility

See run_manifest.md for exact commands, commit and environment. All new
calculations are deterministic, Python 3.12.3, standard library, seed null.

- Exact averaged-square law and explicit successful-event count for all 65
  nontrivial even cycle types in S3 through S10. These are finite checks;
  the universal inequality is proved separately by counting events.
- Aggregated conditional instruction law independently compared with literal
  compatible triples in S3,S4 (324 cases).
- Equal-only pair refresh has unit incoming mass at every fixed stage on
  all 27 S3,m4 words, 120 S4,m4 words and 3936 S4,m6 words. Equality masks and
  all prefixes beyond a completed square are preserved.
- Per-original-input joint density calculation checked exactly in a finite
  example with unequal success probabilities.
- Disjoint-gate cycle-shape obstruction and prescribed-square probabilities
  checked for N=5 through 10.
- Complete inherited November 28 checker rerun: instruction/nonexpansion,
  extraction bijections, all triples through S6, 10260 hybrid splices,
  8208 triple comparisons and 97 project scan normalizations all pass.
- Odd m, m=0, m=2, N=2 and near-minimal scope are stated explicitly. No
  production sampler logic changed and no long MCMC trace is offered as proof.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Original pair heat bath | Global fixed-length uniform identity words | Yes | Square refresh permits it | New square law, stationary refresh, inherited splice/extraction checks | Promote lower sufficient dense threshold |
| Project K345 | Same global uniform target | Yes | Existing connectivity and form comparison | Boundary normalization and inherited 97 scan geometries | Promote corollary |

No unproved step is asserted inside the scoped new theorem; the inherited
lemmas and their existing audit qualifications remain explicit dependencies.
Independent referee review and lowering N^6 log N remain open.
