# Cryptography-paper revision

Date: 2026-12-07. This is an editorial integration of the sampler manuscript
and recent cryptographic drafts, following the user's request for shorter sentences, definitions
before use, a unified presentation, and a separate experimental document.

The user clarified that the revision should combine the existing results,
especially those in `papers/transposition_identity_samplers/main.pdf`.
That manuscript is now the primary deliverable. The December 6 interleaved-fault
and noisy-observation notes supply the new cryptographic material. The December
4 compiler and overlap-barrier reports supply the bridge to obfuscation.

Deliverables: revise the existing `main.tex` and `main.pdf`, and add a separately
compiled `experiments.tex`/`experiments.pdf` in the same paper directory. Share
notation and build instructions. The initially drafted standalone crypto text
will be integrated into this manuscript, not retained as a competing main paper.
Preserve audit reports and raw data as source records. The main paper contains
formal statements and proofs; numerical results, seeds, diagnostic definitions
and reproducibility details belong in the supplement.

The scientific status is unchanged: constant budgets and commuting-coordinate
programs are easy; growing-budget NCT recovery is an unvalidated conjecture.
The one-way-function implication is conditional. Approximate obfuscation needs
additional correctness and equivalent-source hiding properties.

Review roles: `roles/style/` studies two primary-source Nico Döttling papers and
proposes revisions to direct-sampling/local-kernel sections; `roles/audit/`
audits definitions and revises obstruction sections; `roles/mixing/` revises
the dense-mixing and comparison sections. Workers write proposed copies only
inside their role directories. The coordinator reviews and integrates them.
Worker findings are retained and reconciled in a claim ledger.

Validation: compile both documents, inspect extracted text and page layout,
check labels/citations and numerical tables against existing raw records, and
rerun the smallest decisive checks if the revision exposes a mathematical
issue. This task does not change sampler code or launch a security campaign.
