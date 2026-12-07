# Counting-notation integration receipt

Date: 2026-12-07. Prior commit:
`2d2f9d39b9680a0e86cfd7ea28ccfa52b66f3c97`.
User scope: remove confusing sums of transpositions, audit analogous notation
throughout the paper, and make the sampling derivations more readable.

The [revision report](../20261207-sampling-notation/report.md) and
[claim ledger](../20261207-sampling-notation/claim-ledger.md) describe the
changes and their scope. The group-algebra identities are now ordinary
cardinality identities. Conditional probabilities, the two aggregate weights,
and the error triangle inequality are explicit. Fixed-rank exact dynamic
programming replaces the compressed base-case explanation. The other edits
type transition matrices, covariance matrices and independent probability laws.

Five mapped sources changed. Their old and new hashes and individual review
judgments are in [sampling-notation-source-changes.json](sampling-notation-source-changes.json).
Each old pin was verified against the baseline Git bytes. The coordinator
read all integrated changes and checked the displayed analytic inequalities.
The global role independently reviewed four proposed sections. Its report
is retained; partial direct/audit role checkpoints are not counted as completed
independent reviews.

Initial map validation, freshness and rendering passed. After editing,
validation correctly reported drift in the five sources and this affected
cone: ALT-INTERLEAVED-FAULT-RECOVERY, HB-CONDUCTANCE-BOUNDS,
HB-DENSE-PAIR-MIXING, HB-DENSE-REFRESHED, HB-ENDPOINT-BUFFER,
HB-QUADRATIC-REDUCTIONS, HB-WINDOW-REDUCTIONS, O-LOCAL-BOTTLENECK,
O-RARE-CAP-SLOW, and S-DENSE-OLD. Their versions, statuses, and original
review depths are retained. Theorem bounds and regimes were not strengthened.
The spectral lemma explicitly excludes the trivial one-vertex graph, whose
constant/sign vectors would coincide; this does not change any application.

The new [exact checks](../../experiments/20261207-sampling-notation-check/report.md)
cover scalar star counts, the rank decomposition, completion probabilities,
normalization and 48,035 literal sorting/reversal cases. Original experiment
data and previous proof/review records remain unchanged. Two new coverage
prefixes acknowledge this deterministic validation and the editorial notes.
No inventory exclusions, priorities, campaigns, or stop conditions changed.

Both PDFs were rebuilt and the affected layouts inspected. Original labels
and equation tags are preserved. Final map checks and 25 unit tests are
recorded in the revision verification artifact. Acceptance of the inventory
acknowledges this reviewed editorial delta; it does not certify every proof
or resolve a cryptographic assumption.
