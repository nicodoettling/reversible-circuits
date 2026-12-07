# Sampling-notation revision

Date: 2026-12-07. Baseline: commit `2d2f9d3`.

The user requests a document-wide revision of confusing notation, especially
formal sums of transpositions in Section 4.1. Replace these expressions with
integer word counts, endpoint probabilities, and explicit sampling steps.
Derive the decomposition by a bijection and ordinary counting. Explain the
normalization and the error argument rather than merely renaming symbols.

The target remains uniform on the specified fixed-length endpoint fiber.
Products act rightmost first. Preserve theorem regimes, error bounds and
the distinction between exact sampling and approximation. This task changes
exposition, not the research target or sampler implementation.

Workers own `roles/direct`, `roles/global`, and `roles/audit`. They write
checkpoints, proposed copies and final findings inside those directories.
Only the coordinator integrates manuscript and research-map changes.
The global review also checks transition matrices, covariance notation,
and the experimental supplement for ambiguous object types.

Validation: check old/new count identities and sampling probabilities,
preserve theorem labels and tagged bounds where applicable, compile both
documents, inspect affected pages, and run the map checks after explicit
source review. Any finite computations are bounded checks of equivalent
formulations, not new security or asymptotic evidence. Original experiment
records and previous review artifacts remain unchanged.
