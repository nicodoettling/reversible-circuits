# Direct-sampling notation revision

Date: 2026-12-07. Baseline: `2d2f9d3`.
Verdict: **keep for human review**.

The revised [main paper](../../papers/transposition_identity_samplers/main.pdf)
uses ordinary counts and probabilities throughout the direct-sampling proof.
The [supplement](../../papers/transposition_identity_samplers/experiments.pdf)
has matching local count definitions. Original experiment results are unchanged.

## The main replacement

Section 4.1 now defines `a_{r,L}(g)` as the number of length-L transposition
words with endpoint g, and `b_{r,k}(q)` as the corresponding star-word count.
The decomposition is proved by partitioning words according to star positions
and applying a product-preserving bijection. Every summand is an integer.
There are no formal sums of transpositions or group-element coefficient
operators in the current manuscript.

The star formula uses finite polynomials with explicit rational coefficients.
Their multiplication is described by finite numerical convolution. The
sampling algorithm then uses last-gate completion counts, an ordinary exact
sampling technique. The small-rank cases use the same technique over at most
24 endpoints. This replaces an overly compressed parity-law explanation.

The branch proof now derives the two aggregate weights, explains their common
normalizing factor, and gives the actual conditional selection probabilities.
The tracked-label sampler specifies its action order and reverses the sampled
sequence to match the paper's rightmost-first convention. The error proof
shows the ceiling estimate, Bernstein denominator, endpoint conditioning, and
three-step total-variation comparison explicitly.

## Document-wide audit

Shared preliminaries define stochastic-matrix entries, powers, expectations,
kernel mixtures and conditional variance. Heat-bath formulas display their
transition probabilities. The conductance proof identifies the real matrix
behind its character expansion. The quadratic proof separates the constant
and sign eigenvalues before restricting to parity.

Compact scrambling is written as sampling from a transition distribution.
The covariance proof uses ordinary real vectors and a symmetric matrix in
place of an unexplained tensor operator. A product law is written as the
product of two probabilities. The independently readable supplement now
defines its count, acceptance-probability and distance symbols locally.
The [global review](roles/global/report.md) records the inspected locations.

Conventional scalar sums, expectations, matrix operations, and finite-field
vector sums remain. Their meanings are stated where needed. Imported
enumeration and spectral theorems retain their original roles; a change in
notation does not replace those mathematical dependencies.

## Verification

The [exact checks](../../experiments/20261207-sampling-notation-check/report.md)
compare the count identities and sampling probabilities independently,
including 48,035 literal sorting/reversal checks. All passed.
The [claim ledger](claim-ledger.md) distinguishes these checks from the
analytic proof and records the review scope. All 74 original section labels
and all 72 equation tags are retained. Theorem bounds and parameter regimes
remain unchanged, with the trivial one-vertex exception made explicit in
the spectral lemma.

The existing primary inputs were checked at their precise statements:
[Féray, Theorem 1.2](https://arxiv.org/pdf/0904.4854) supplies the scalar
enumeration formula; [Caputo–Liggett–Richthammer, Theorem 1.1](https://arxiv.org/pdf/0906.1238)
supplies equality of the two Laplacian gaps. The discrete-time normalization
and parity symmetry are explained in the revised proof. This is a scoped
statement check, not a new audit of either published paper.

Both PDFs build cleanly. The main paper has 61 pages and the supplement has
10. Rendered pages 7, 10 and 13 were inspected for the rewritten definitions,
spectral proof and tail calculation. Final validation details are recorded
in [verification.json](verification.json).

[changed-files.md](changed-files.md) lists every changed or new file.
The research map records an editorial source update, without promoting any
claim or changing a research priority. Previous reports, source data and
review artifacts are preserved. No commit or push is part of this revision.
