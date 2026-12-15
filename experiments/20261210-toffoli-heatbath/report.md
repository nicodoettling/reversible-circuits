# Extending the mixing question to Toffoli gates

**Verdict: keep a partial positive extension; constant-window fast/slow
mixing for ordinary NCT remains unresolved by this investigation.** Allowing
runtime and output polynomial in N=2^n avoids the compact-input overlap
obstruction. It does not make the gate alphabet irrelevant.

The precise definitions, derivations, sources, boundary cases and next lemma
are in [proof.md](proof.md). The [claim ledger](claim_ledger.md) separates
proved results, source inputs, invalid inferences and unresolved claims.

## Answer to the user's question

Use the uniform law on literal length-m identity words over standard
NOT/CNOT/Toffoli (NCT), or separately over pure ordinary Toffoli. A half-lazy
uniform same-product window heat bath has exactly that stationary law. Each
fixed-size window can be sampled exactly in polynomial time. This transfers
without any special transposition algebra.

What transfers quantitatively is the **ideal growing-window theorem**.
Published reversible synthesis gives Cayley diameter O(nN). Together with
short odd relators, an elementary spectral comparison yields pointwise
endpoint smoothing at B=O(N^3 n^6). Partition a word into chunks of length
B..2B-1 and update a uniform adjacent pair of chunks, with half-laziness.
For m>=2B the resulting exact heat bath mixes in

    O((m/B) log((m/B)/delta)) completed conditional draws.

This gives an actual mixing theorem for a precisely specified Toffoli
heat bath. It does not supply a polynomial-time algorithm for each large
conditional draw. At m<2B the stated extension uses a whole-word refresh,
which is a global update. The nontrivial local regime has m much larger
than B. Neither m=Theta(N) nor the {3,4,5} chain is settled by this theorem.

The constant-window question reduces to a concrete missing lemma: an
inverse-polynomial gap for **all endpoint fibers**, with lengths from 2B
through 3B-1. The proof gives an explicit comparison factor of order B/m.
This is stronger and more falsifiable than simply assuming that long
Toffoli circuits forget their starting word.

The known transposition fast and slow proofs are not portable as written.
Hurwitz conjugation can turn an ordinary Toffoli into a higher-degree gate.
One ordinary Toffoli is N/8 disjoint transpositions, so bounded gate changes
do not have the bounded support-edge effect needed by the rare-component
bottleneck proof. No ordinary NCT slow band is established here.

The user's simulation intuition is correct for expressive power but fails
for the stationary law and local transitions. As a rigorous illustration,
all point transpositions and all hypercube-edge transpositions simulate each
other with at most O(n) overhead. Yet the latter alphabet has frozen identity
words under five-gate windows at arbitrarily large lengths, including the
former alphabet's dense fast regime. The hypercube-edge gates are fully
controlled positive/negative Toffoli gates, a different library from NCT.
This example is not presented as an ordinary-Toffoli bottleneck.

## Candidate comparison

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Constant-window NCT or pure-Toffoli K_R | Uniform literal identity words | Proved | Transposition invariant not applicable; global connectivity unresolved | Conjugation/odd-relator truth tables; boundary audit | Keep model; rate unresolved |
| Aligned growing-window Toffoli bath | Same uniform target | Proved | All states communicate in theorem regime | Analytic endpoint/coupling proof; short relators checked | Keep ideal-update theorem; implementation unresolved |
| Cube-edge {3,4,5} bath | Uniform cube-edge identity words | Proved | Frozen states prevent global sampling | Star-cycle identities and all minimal star orders | Reject universal global-mixing claim |
| Compiled transposition macro bath | Compiler image of transposition bridge law | With a valid functional embedding | Inherits source chain on encoded language | Distribution/odd-permutation scope audit | Separate model; no literal-uniform NCT result |

## Verification and provenance

The coordinator read PROJECT_MAP, HANDOFF, GOAL_SPEC, the project skill and
its sampling/experiment references, map-update protocol, the relevant current
manuscript proofs, and the compact frozen-pair audit. Historical AGENTS/GOAL_SPEC
open-status statements conflict with the later recorded transposition theorems;
the newer exact statements and their scoped audits were used, as instructed
by PROJECT_MAP. The existing N^6 log N fast threshold and explicit slow band
were not re-certified from scratch in this investigation.

Three analytic workers reviewed distinct roles. They reported no exposed
filesystem/execution tools, so no worker-run experiments or halfway files
were produced. Their final findings were transcribed after completion; the
coordinator supplied the source checks and independently implemented the
decisive finite tests. This is correlated internal review, not independent
human or formal proof certification. A composition-convention discrepancy
in one worker's coordinate formula was corrected and explicitly tested.

Exact command:

    python3 -B experiments/20261210-toffoli-heatbath/check.py

Python 3.12.3, standard library only, no randomness or seed. Starting commit
`4e17869e6d1be3dcad2eec4a6f9e53e19f75491b`. Raw parameters, script hash,
and checks are in [results.json](results.json). All assertions passed,
including standard transposition evaluator counts, NCT and pure-Toffoli odd
relations, the cubic conjugate, width-two ANF compilations, the adverse
alternating-pair relation, and minimal star-order enumeration. Finite tests
do not certify an asymptotic constant-window gap.

## Changed files

All changes are new files in this bounded investigation. Existing manuscript,
handoff, skill, goal, map and sampler files were not edited. These author
results have not been integrated into the project map's accepted catalogue.

- `experiments/20261210-toffoli-heatbath/plan.md`
- `experiments/20261210-toffoli-heatbath/proof.md`
- `experiments/20261210-toffoli-heatbath/report.md`
- `experiments/20261210-toffoli-heatbath/claim_ledger.md`
- `experiments/20261210-toffoli-heatbath/check.py`
- `experiments/20261210-toffoli-heatbath/results.json`
- `experiments/20261210-toffoli-heatbath/roles/fast/report.md`
- `experiments/20261210-toffoli-heatbath/roles/obstructions/report.md`
- `experiments/20261210-toffoli-heatbath/roles/exact/report.md`

Pre-existing untracked directory `experiments/20261210-obfuscation-options/`
was present at the initial status check and was left untouched. No commit,
push, package installation or machine configuration change was made.
