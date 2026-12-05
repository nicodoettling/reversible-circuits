# Test of the stronger local-hiding hypothesis

Date: 2026-12-04. Verdict: **obstruction-progress**. Broad statistical mixing
would imply NP=coNP; the computational hypothesis M_R remains **unresolved**.
Some tested finite schedules leak. No secure parameter range is identified.

The user authorized this falsification pass after the preceding compiler
audit. Starting commit `b96b214f636af3e865bf3eb3bbf44859205d1a13`; that audit
and its map delta were already dirty and are preserved. Three independent
roles (theory, invariants, empirical) supplied checkpoints and final reports.
The coordinator reconstructed the proofs, tested actual canonical outputs,
and independently checked the decisive finite certificates.

## 1. Main analytic obstruction

**Proved implication:** if every equivalent pair in our broad canonical
compiler family has overlapping distributions after a polynomial number of
local updates, then NP=coNP. In particular a common-law statistical mixing
guarantee with error below 1/2 for each start has this consequence.

The reason is local certification. An overlap gives two short legal histories
meeting at one circuit. Each replacement touches at most 30 wires across its
old/new windows, so its all-state equality is polynomial-time checkable.
The histories then form an NP certificate for arbitrary Boolean circuit
equivalence. Comparing a formula with zero gives a certificate for UNSAT.
Even identity endpoints suffice if starts include every compiled UNSAT
formula. The complete statement, proof, quantifiers and boundary audit are
in [proof.md](proof.md).

**Correction to the preceding direction:** its statement that common-law
mixing implies computational hiding remains a valid conditional implication.
However, obtaining that broad compact mixing premise would imply NP=coNP.
It should no longer be presented as an ordinary plausible strengthening of
the explicit-transposition mixing results.

**Not refuted:** computational M_R can allow statistically disjoint output
laws whose origin is hard to distinguish. Under NP!=coNP, every broad fixed
polynomial schedule has some equivalent pairs with disjoint reachable
neighborhoods. The theorem does not efficiently find those pairs or classify
their outputs. Restricting to a smaller, explicitly specified class may also
avoid the coNP-hard coverage premise.

## 2. Actual canonical-pair test

We tested two Boolean implementations of f(x)=x: direct projection and x AND x.
The preceding compiler maps them to distinct 5-wire NCT words of lengths 8
and 12, using one workspace bit, one output, one dirty flag and one borrowed
bit. Their all-state permutation is

    (x,y,z,b,a) -> (x, y xor ([z=0]x), z,b,a).

Both are padded to m=16 with the same NOT-square rule. All 32 input states
agree. The target is the exact finite-time K law: half hold, otherwise uniform
r in {2,3,4,5}, uniform nonwrapping position, uniform exact same-product
replacement. Weighted meet-in-the-middle sampling is used with full truth
tables; this diagnostic backend is exponential in wire count. No surrogate
chain, approximation or stationary law is substituted.

At each time we trained a single-feature threshold on 64 examples (32 per
label), selecting its feature/threshold only from those examples. Features
include gate counts, quarter-position gate types, source-position matches,
repeats and short motifs. The initial held-out set also had 64 examples.
Then we froze those three classifiers and ran 1,024 entirely fresh held-out
trajectories, with no retuning. All seeds, words and counts are retained.

| Updates T | Initial held-out accuracy | Fresh accuracy (correct / 1,024) | Fresh descriptive 95% Wilson interval |
|---:|---:|---:|---|
| 16 = m | 90.63% | 94.82% (971) | 93.29%–96.02% |
| 256 = m^2 | 59.38% | 55.08% (564) | 52.02%–58.10% |
| 1,024 = 4m^2 | 48.44% | 52.73% (540) | 49.67%–55.78% |

Chance is 50%. The first schedule leaks strongly and the second retains a
smaller finite signal. The third is inconclusive. Time snapshots share
trajectories; intervals are descriptive, not simultaneous bounds or a claim
of negligible asymptotic advantage. A finite counterexample to small T does
not refute the existence of some better polynomial T, which M_R did not fix.

Artifacts: [initial script](canonical_test.py), [initial results](canonical-results.json),
[fresh replication](canonical_replication.py), [replication results](canonical-replication-results.json),
and the two raw JSONL files. The raw starts use rightmost-first order; the
compiler's execution-order lists are reversed when imported. Every update
and saved endpoint was checked, including dirty workspace behavior.

## 3. Independent finite and algebraic attacks

The empirical worker tested elementary identity and nonidentity chosen pairs
on 3 and 4 wires, with m=16,32 and T=m,m^2,4m^2. The exact sampler was checked
against all 16,750 nonempty 3-wire block-fiber cardinalities and 100 complete
fiber sets. All 30,720 saved snapshots preserve their specified endpoint.
These elementary pairs are not asserted to be canonical compiler outputs.

Short walks leaked strongly. A 4-wire, m=32 nonidentity pair at T=m^2 gave
233/384 correct held-out threshold guesses (60.68%). A fresh 3-wire replication
retained a 54.17% centroid signal at T=m^2. An initially surprising 57.81%
signal at T=4m^2 failed replication, falling to 49.87%; both results remain
recorded. The [worker report](roles/empirical/report.md) gives every table,
seed and limitation. No asymptotic extrapolation is made.

The invariant worker found two equivalent six-gate words that are completely
frozen: every allowed window has only itself in its fiber. This was verified
in the full 3-, 4- and 5-wire alphabets. Their output laws stay perfectly
distinguishable at every time. **Padding repairs this witness:** appending
one common NOT-square connects them in three legal updates. Thus this rejects
the unpadded finite variant but does not break padded canonical M_R.

The same worker established a useful negative attack result: **for every
n>=4, any additive gate-count invariant into any abelian group, globally
preserved by our local rules, depends only on total word length.** A compact
certificate gives 27 independent short-relation constraints on 28 four-wire
gates. Embed into four-wire subsets to force every weight equal. Square
refresh makes weight differences 2-torsion, extending the GF(2) argument to
arbitrary abelian groups. This eliminates that attack family; it does not
eliminate nonlinear or position-dependent invariants.

Exact graph enumeration additionally found 32,308 components among 29,490
endpoint products at n=3,m=6, with 2,540 disconnected fibers. Its identity
fiber is connected. These aggregate finite graph counts are worker-reproduced;
the coordinator independently checked the smaller decisive frozen-pair and
padding certificates rather than rerunning the whole graph. See the
[invariant report](roles/invariants/report.md).

## 4. Coordinator audit and dependencies

[audit.py](audit.py) independently evaluates every one of the 34,176 saved
endpoint snapshots using scalar bit operations. It also recomputes all 84
frozen-window fiber counts with independent count-only permutation convolution
and validates the three-update repair at lengths 8 and 10. All checks passed.
The independent four-wire rank certificate passed 432 truth-table equalities
and the three-step path passed 24 further input checks. The algebraic
embedding supplies completeness for the general additive-invariant lemma.

No shared sampler logic changed. All experiments use Python 3.12.3 and the
standard library. Exact commands, parameters, seeds, code hashes and starting
commit are in raw result metadata. Compressed worker samples retain every
record, with decoded hashes in their manifest. No finite absence of an attack
is used as security evidence, and no quantum or nonuniform upgrade of H is made.

The Schur-cover idea recorded by the theory worker remains unresolved:
compatibility of lifts, relevance to the canonical image and efficient
invariant evaluation are missing. It is not evidence against M_R.

## 5. Decision

**Revise the broad statistical-mixing route; keep computational M_R open.**
For a mixing-driven application, select a restricted supported class whose
equivalence coverage does not include arbitrary UNSAT, then verify every
hybrid circuit and the effect of padding. For general Boolean iO, a surviving
local-description assumption must be computational even on some statistically
disjoint local neighborhoods, under NP!=coNP.

The direct conditional applications of H remain unchanged. The earlier
all-state compiler lemma also survives. No committed result is rewritten,
and no commit or push is performed in this turn.
