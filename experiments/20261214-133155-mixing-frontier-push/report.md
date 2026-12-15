# Mixing frontier: a factor-N dense improvement

Run classification: **proof-progress**. Project decision: **continue-local-chain**.
Verdict: **promote** the internally audited dense theorem; retain negative
findings on the sparse extension and spatial extraction routes.

For the original lazy pair heat bath and K345 on global uniform identity
words, the sufficient fast-mixing length improves from

**m >= C N^6 log N to m >= C N^5 log N**, for N>=3 and even m.

The gap remains at least c/(m^5 d^4), conductance at least c/(m^3 d^4), and
worst-case mixing time at most C m^5 d^4 (m log d+log(1/epsilon)), where
d=binom(N,2), 0<epsilon<=1/2. This is a factor N in the length threshold;
the gap exponents are unchanged. All polynomials are in explicit N,m.

The sparse slow band remains
C N^(2/3)(log N)^(4/3)<=m<=epsilon N, with worst-case time
exp(cN/sqrt(m)). Neither quadratic mixing nor the sharp transition is settled.

## Why the new proof works

The old synchronization proof repeatedly union-bounded over N! entrance
decks. The new proof restarts from distinct surviving images. Once all images
lie within radius r of the reference, there are at most 2N^(2r) such images.
The existing quadratic progress bound makes O(N^3 log N/r) fresh squares
sufficient to halve r. Summing phases costs O(N^3 log N) squares instead of
O(N^4 log N). Preparation still needs length O(dK), giving the new threshold.

All-root synchronization, unique even roots, joint per-input conditioning,
bounded physical densities and the old local comparison remain intact.
See [proof.md](proof.md) and the
[manuscript section](../../papers/transposition_identity_samplers/sections/staged_square_mixing.tex).

## Independent routes and retained findings

| role | strongest claim | evidence | verdict | next lemma |
|---|---|---|---|---|
| dense-sync | staged synchronization in O(N^3 log N) squares | complete phase proof; exact common-map and progress checks | promote | control discrepancy types under fixed intervening gates to improve further |
| dense-preparation | retaining the old square inventory at shorter length forces exponential density | exact deletion/union-bound count; exhaustive small cases | keep obstruction; accept phase proof | a route needing fewer simultaneous squares or new temporal encoding |
| sparse-extension | frozen core plus doubled-edge reservoir has polynomial local escape | exact triple count and profile-conditional portal | keep obstruction; no stronger slow theorem | a stationary boundary-layer estimate for a relaxed core trap |

The original pure spatial extraction idea is rejected at its stated inventory
and density requirements. A genus-zero assembly constant m/N=1/3 is retained
only as an unreviewed conditional suggestion. The exact distance-two square
coalescence probability 8(N+2)/N^4 explains a limit of scalar progress bounds;
the adaptive-gap obstruction is not an actual-chain slow-mixing theorem.

| candidate | claimed target | identity ok | crosses Hurwitz components | exact diagnostics | verdict |
|---|---|---|---|---|---|
| unchanged pair / K345 kernels with improved comparison proof | global fixed-length uniform | yes, unchanged | square refresh does | S3,m4; S4,m4,6; instruction laws, extraction, splices and scan weights | promote proof, no sampler logic changed |
| frozen-core trap | same global law, conditioned on a profile | portal preserves identity | portal changes profile | complete N4,m4 and N5,m6 marked portal checks | reject naive trap embedding |

## Validation and review scope

- New deterministic checks: phase arithmetic for 1000 N values; exact metric
  balls through S7; all 243 and 1536 fresh-square instruction maps for S3
  and S4; exact square-inventory counts on S3,m4 and S4,m4,6; triple fibers
  N3..8; double-transposition progress and disjoint-gate type changes through
  N16; exact core-growth portals. The three seeded trajectory checks verify
  checkpoint identity and coalescence invariants, not asymptotic convergence.
- Original dense checker rerun successfully, including 10260 hybrid splices,
  all-endpoint triple fibers through S6, extraction bijections and 97 scan
  normalizations. Refreshed checker and fresh-square probe through S8 passed.
- No sampler transition rule changed. Odd m, m0, m2, N2 and near-minimal
  scope are explicitly separated in the proof and raw records.
- Three analytic workers reviewed supplied excerpts; none had tools. The
  coordinator read actual DM/RS source proofs, reconstructed the phase proof
  and executed every check. Review is correlated internal review, not human
  or formal certification.

The most useful human review target is the conditional phase lemma: verify
that the shared image set is the complete state, that future square labels
remain fresh after exposing the past, and that the unchanged unique-root
encoding can use the reduced square inventory. No new unresolved lemma is
needed for the N^5 log N theorem.

## Repository state

The project map already had thirteen stale source fingerprints and unrelated
discovery drift before work began. Integration records only inspected inputs
and the new result, preserves historical theorem versions, and leaves
unreviewed drift visible. Build/map outcomes are in validation.json. Every
changed file, with the pre-existing untracked files separated, is listed in
[changed_files.txt](changed_files.txt). No commit or push was made.
