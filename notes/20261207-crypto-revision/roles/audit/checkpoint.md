# Definition and proof audit: halfway checkpoint

Scope: read-only audit of the December 6 interleaved-fault proof, report and
claim ledger, with the original noisy-history note as provenance. No experiments
were rerun and no shared research source was edited.

The focused proofs are consistent at their stated scopes. The draft's main
problem is that it reads as an audit log: the general game, concrete candidate,
proofs, experimental outcomes and repository history are interleaved.

The paper should define the model and verifier before stating hardness. In
particular, distinguish a general recovery property from the assumption about
the frozen NCT distribution. Define negligible functions, probabilistic
polynomial time, circuit evaluation, word-map composition, the same-product
fiber, the alphabet order and the full sampler law before use.

One precision issue needs care in the one-way-function reduction. Each bounded
rejection draw, conditional on its own success, is uniform on its range.
Conditioning the entire adaptive generator on success need not give the exact
ideal generator law when later range sizes depend on earlier choices. A direct
coupling gives the required negligible statistical distance and suffices for
the reduction. The probability bound stated in the draft is sufficient.

Finite outcome counts, seeds, backend limitations, diagnostics and repository
provenance belong in a separate experimental appendix or report. The theoretical
paper should retain the hypotheses of each proposition and a short statement
that the growing-budget security claim remains unvalidated.

The fixed-budget attack needs efficient source recognition and extraction,
in addition to efficient source sampling. The public verifier does not need
source recognition when its witness includes the source seed. The source
palindrome specialization satisfies both requirements.

## Second phase: unified sampler manuscript

The user clarified that the revision should combine the existing sampler
manuscript and the cryptographic results. The coordinator assigned four
theoretical sections for concrete editing: conductance obstruction, rare
component traps, growing-window mixing, and quadratic-length diagnostics.
Proposed full copies now reside in `proposed/`; the manuscript originals
remain untouched by this worker.

All four sections contain theoretical statements and proofs rather than
empirical outcomes. No result passage needs transfer to the experimental
supplement. The edits shorten compound sentences, define local notation before
use, and make the distinction between full-stationary and trap-conditional
starting distributions explicit. A mechanical comparison confirms that all
displayed equations, labels and theorem/proof environment sequences are
preserved.
