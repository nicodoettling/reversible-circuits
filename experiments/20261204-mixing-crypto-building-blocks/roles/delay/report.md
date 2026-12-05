# Delay role report

**Verdict: keep, conditional.** The most defensible use of the project's
bounded-history assumption is as the OWF input to randomized encodings. The
local-mixing direction supplies a possible additional compiler assumption; it
does not supply sequential lower bounds. No security parameters are established.

## Conventions and scope

The root plan fixes complete-description access, rightmost-first products, and
the half-lazy exact local NCT kernel with feasible windows in {2,3,4,5}. This
role introduces no new sampler distribution. Its cryptographic inputs are the
finite-time sampler-map distribution already formalized in
`experiments/20261204-rewrite-history-attack/formalization.md`, and any separately
declared compiler distribution on an exact-permutation fiber. Complexity is in
the wire count and compact description length. There is no transfer from the
N-based transposition theorem.

## Audited literature dependency

Primary source: Bitansky, Goldwasser, Jain, Paneth, Vaikuntanathan, Waters,
[Time-Lock Puzzles from Randomized Encodings, ePrint 2015/514](https://eprint.iacr.org/2015/514.pdf),
Sections 3.2–3.5. In that version, Theorem 3.10 obtains randomized encodings
from OWFs; Theorem 3.11 obtains weak puzzles under nonparallelizing languages.
Theorem 3.4 uses OWFs plus all-circuit iO for succinct encodings; Theorem 3.7
then obtains ordinary puzzles under the same complexity premise.

Definition 3.6 requires, for a fixed eta<1 and each polynomial delay t, a
language in DTIME(t) that no polynomial-size circuit family of depth t^eta
decides at sufficiently large lengths. Puzzle security has any smaller gap
epsilon<eta and a polynomial minimum delay. Weak generation has
poly(log t,lambda) depth and poly(t,lambda) size; ordinary generation has
polylog(t)poly(lambda) sequential time. Solving costs t poly(lambda).

The older [author-hosted NTT copy](https://ntt-research.com/wp-content/uploads/2022/06/Time-Lock-Puzzles-from-Randomized-Encodings.pdf)
numbers the weak-puzzle theorem 3.10. Appendix B's relaxed uniform result bounds
sequential time, not parallel depth, and still uses succinct encodings.

## Our conditional composition and its quantifier obligation

The frozen history assumption, as written in its formalization at lines 36–45,
is against classical **uniform PPT** attackers. It explicitly does not assert
nonuniform security. The strongest theorem above uses nonuniform polynomial-size
distinguishers. Thus the exact published implication available for citation is:

> **Conditional:** strengthen our history assumption to classical nonuniform
> polynomial-size adversaries, and assume the nonparallelizing-language premise
> just stated. Then the associated sampler OWF yields weak time-lock puzzles.

This changes one security quantifier, not the sampled circuits or history
relation. It must remain explicit. A uniform-only adaptation could be studied,
but is not certified by silently substituting our existing quantifiers in that
theorem. The construction retains our OWF as the cryptographic input; no RSA,
LWE, or independent OWF is substituted.

A weak puzzle is useful when generating a large garbled computation with many
processors is acceptable. Its size and total generation work grow with t. It
does not give a cheap sender running on one processor, and the theorem has a
polynomial gap, rather than a tight wall-clock delay guarantee.

## How useful-range mixing could supply the additional compiler

Let Comp(C) be an efficient exact reversible implementation, padded to a public
size, and let Scr(C) apply the chosen local kernel for a declared polynomial
number of steps. A sufficient compilation hypothesis for a selected class is
that Scr(C0) and Scr(C1) are computationally indistinguishable whenever C0,C1
have the same function and public dimensions. This must remain true with the
auxiliary inputs required by the cryptographic hybrids, including the pair of
source circuits itself. Common-fiber statistical mixing is a stronger
sufficient condition when Comp(C0),Comp(C1) compute exactly the same permutation
on **all** wire states. Ordinary clean-workspace equivalence alone is insufficient.

Under correctness and polynomial overhead this is a scoped iO hypothesis.
However, an unspecified useful class is not the all-circuit hypothesis in
Theorem 3.4. To invoke that theorem, either:

1. prove an exact-equivalence-preserving compiler for all required Boolean
   circuits into the mixing range, with polynomial overhead; or
2. audit the succinct-encoding construction and prove the restricted class
   contains every circuit and hybrid pair it obfuscates.

The second is a genuine narrower research obligation. Simply taking circuits
that count to t and return a message is insufficient: security compares them
with computations that decide an arbitrary chosen hard language and select one
of two messages, and the encoding machinery has its own auxiliary circuits.
For succinct generation, these computations must be represented by small
machine descriptions, not unfolded into t explicit gates before scrambling.

Thus a potential chain is:

    our nonuniform history OWF
      + an adequately scoped local-mixing compiler
      + an independent nonparallelizing-language premise
      -> succinct randomized encoding -> ordinary time-lock puzzle.

The first missing lemma is **compiler-class coverage with exact all-state
equivalence and succinct efficiency**. The report does not claim that lemma.

## Why mixing and history length do not establish delay

**Proved obstruction to the suggested inference.** A statement that a specific
Markov kernel reaches a common law in k updates is an upper bound on one
randomized implementation. It does not bound the depth of a different algorithm
computing or sampling the same target. For instance, successive coordinate
refreshes on a bit string mix, while a direct sampler draws all target bits in
parallel. This counterexample is conceptual; it is not an attack on our kernel.

Likewise, a long recorded rewrite trajectory is not a minimal trajectory. Even
a lower bound on rewrite distance would only constrain algorithms required to
output each local move; a solver might calculate the requested terminal value
without outputting such a path. A time-lock claim must quantify over those
algorithms too. The history OWF asserts absence of polynomial-time inversion,
whereas a puzzle needs a particular slower-but-efficient solving algorithm;
the same frozen relation cannot be assumed both hard for all polynomial time
and always solved in a fixed polynomial delay.

The prior token identity Ptilde D_a = D_(P(a)) Ptilde is algebraically useful:
any valid terminal token reveals P^t(a), regardless of the path taken. It
therefore reduces a proposed shortcut to iterated evaluation, but it does not
prove iteration sequential. For affine P, repeated squaring of its augmented
matrix computes P^t efficiently in O(log t) matrix multiplications. Nonlinearity
does not alone exclude analogous shortcuts. Nor has token transport by the
actual bounded windows been constructed.

## Negative and boundary findings retained

- Identity-only mixing cannot hide a delayed message: evaluating such a
  circuit always returns its input.
- A compiler that reads or emits t explicit gates takes Omega(t) total work;
  a succinct puzzle claim cannot conceal that cost in preprocessing.
- Short local walks can retain syntax and support leakage, so no arbitrary
  useful range is presumed safe.
- Allowing polynomially many processors requires depth security, not just
  total-work hardness. The nonuniform qualifier is an extra strengthening.
- Quantum resistance, fast verification, unique-solution VDFs, and secure
  parameter choices do not follow from the audited composition.

## Evidence and recommended next target

This is an analytic dependency audit; no computational experiment was run.
Primary source theorem/definition text was retrieved from the ePrint PDF's
indexed pages 10–12 and 27–29, cross-checked against the author-hosted older
version. The difference in theorem numbering and Appendix B guarantees is
recorded rather than conflated.

Recommend keeping **weak time-lock puzzles from our strengthened OWF** as an
honest conditional application. For a result that materially uses local mixing,
first formalize a compiler class large enough to support succinct randomized
encoding; do not begin by claiming a no-shortcut local path.
