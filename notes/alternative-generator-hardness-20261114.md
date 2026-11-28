# Alternative-Generator Hardness: Next Research Direction

Date: 2026-11-14. Status: **user-selected priority; proposed investigation**.
This records direction, not a theorem, hardness endorsement or launch approval.

## Objective

Return to computational hardness assumptions for pseudorandom identity bridges
in different generating sets. Seek efficiently sampled ordered words of length
L=poly(log N), with exact identity product, whose public descriptions are
computationally indistinguishable from a precisely specified bridge cover.
Use lambda=ceil(log2 N) as the initial security-parameter convention; any
different convention must be explicit. Runtime should be polynomial in lambda
and output length, not merely polynomial in the permutation degree N.

The user's working concern is that literal transpositions may be a poor basis
for this goal. Treat that as a motivation to compare libraries, not a universal
lower bound. Do not silently replace this computational goal with statistical
mixing of the previous GL transvection chain or the historical S_N heat bath.

## Priority Candidate: Kassabov Generators

Kassabov's explicit bounded-size generating sets for symmetric and alternating
groups give bounded-degree expander Cayley graphs. Source leads:

- [Symmetric Groups and Expanders](https://arxiv.org/abs/math/0503204).
- [Symmetric Groups and Expander Graphs](https://arxiv.org/abs/math/0505624).

The abstracts were checked when recording this direction. Construction-level
uniformity, representations, theorem hypotheses and gate implementation are
still dependencies for investigation, not audited inputs to a construction.
The existing [manuscript discussion](../papers/transposition_identity_samplers/sections/expander_gate_sets.tex)
and map record ALT-EXPANDER are historical context, not a solved hardness model.

Keep three questions separate: mixing of the unconditioned endpoint walk,
sampling words conditioned to return to identity, and computational hiding of
a structured sampler's word distribution. Expansion answers neither of the
latter two by itself. Even the endpoint benchmark needs correct parameters:
log|S_N| and log|A_N| grow on the order of N log N, not log N. With a bounded
alphabet of size D, a length-L endpoint law has at most D^L possible outcomes.
Thus whole-group endpoint uniformity is not a consequence of expansion at
L=poly(log N). This does not rule out pseudorandomness relative to short bridges,
whose endpoint is always the identity.

## First Investigation

1. Specify one concrete generator family, inverses, symbol multiplicities,
   multiplication convention, admissible lengths and exact bridge cover.
   Fix whether the library is public and fixed or setup-generated; do not
   transfer claims between these games.
2. Check succinct uniform evaluation/inversion on log N-bit point labels and
   reversible-circuit cost. Explicit permutations need not have poly(log N)
   implementations. Declare whether adversaries see symbolic words, circuits,
   point-evaluation access or full permutation tables.
3. Give an actual identity-word construction before proposing its hardness
   assumption. Check short relations, cancellation/padding syntax, public
   quotients and invariants, meet-in-the-middle recovery, and repeated samples
   with the same public parameters against the matched ideal bridge law.
4. Name the residual search/distinguishing problem and its distribution after
   these attacks. Seek a reduction or a meaningful independently formulated
   assumption; "the proposed sampler looks uniform" alone is not grounding.

The original exact-bridge cover is the default. A noisy-uniform-bridge cover,
as in the earlier sparse-corruption discussion, is a separate explicit variant
with its own correctness error and noise parameters, not an interchangeable
target. Inspect existing noisy-word attacks before reusing a construction.

Useful output: an explicit public model, one executable candidate or checked
obstruction, and a falsifiable residual hardness question. Negative outcomes
must say whether they reject one construction, one generator realization, or a
broader parameter regime. Neither a failed attack nor expansion establishes
hardness. Completed GL-run findings remain scoped to their frozen kernel;
their results are not consolidated into the main research map by this note.
