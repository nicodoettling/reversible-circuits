# Manuscript revision integration receipt

Date: 2026-12-07. Prior commit:
`4542d14cde85e722e3a1073540fb0a460a1b50f0`.
User scope: revise the existing paper, combine its sampler results with recent
cryptographic results, shorten sentences, define terms before technical use,
and move numerical results to a separate file.

## Reviewed delta

The existing main manuscript and compatibility PDF are retained as the primary
paper. A separate experimental supplement and shared preamble were added.
The [revision report](../20261207-crypto-revision/report.md) describes the
organization and checks. The [claim ledger](../20261207-crypto-revision/claim-ledger.md)
records scope repairs and preserves negative and conditional findings.

The eleven changed mapped manuscript sources were compared with the baseline.
Their exact old and new SHA-256 values, paths and individual review judgments
are in [manuscript-revision-source-changes.json](manuscript-revision-source-changes.json).
Each old pin was checked against the baseline Git bytes before replacement.
The original archived proof reports and raw experiment records were not edited.
The workers checked displayed estimates and moved tables; the coordinator
checked original labels/tags, the integrated statements and noted scope repairs.
This is editorial preservation with targeted mathematical review, not a fresh
line-by-line audit of every inherited proof.

The following existing records retain their versions, statuses and original
review depths: ALT-EXPANDER, EXP-EARLY, HB-CONDUCTANCE-BOUNDS,
HB-DENSE-PAIR-MIXING, HB-DENSE-REFRESHED, HB-ENDPOINT-BUFFER,
HB-QUADRATIC-REDUCTIONS, HB-WINDOW-REDUCTIONS, O-HUB,
O-LOCAL-BOTTLENECK, O-RARE-CAP-SLOW, and S-DENSE-OLD.
These are the affected cone reported by validation before the edit.
No exponent or parameter regime was strengthened. Explicit hypotheses were
restored where needed, and historical summaries were reconciled with existing
later theorems. No failed claim or frozen source was overwritten.

New record `ALT-INTERLEAVED-FAULT-RECOVERY`, version 1, has status **open**.
It navigates to the fixed public-program assumption and its conditional OWF
consequence. The canonical compiler and obstruction material retain their
separate premises. No recovery or iO security claim is accepted by this receipt.
Three new pins identify the integrated crypto sections and synthesis ledger.

## Coverage and exclusions

The two December 6 experiment directories were already untracked at the start.
Their fourteen original files remain byte-for-byte identical to the captured
[manifest](../20261207-crypto-revision/source-manifest.json). They are now
acknowledged in discovery, together with the editorial review directory.
Selected statements and raw records were read; unselected draft branches remain
pending. Their presence is not independent proof acceptance.

Only `papers/transposition_identity_samplers/build/` was added to exclusions.
It contains reproducible LaTeX intermediates and duplicate generated PDFs.
Final PDFs beside the manuscript sources remain hashed. No only copy of a
research result is excluded. No research priority, campaign authorization,
historical theorem version or target stop condition changed.

## Checks and limitations

The initial map validation correctly detected eleven changed source pins and
three renamed locators. The existing deterministic views and 25 unit tests
passed before integration; freshness detected the editorial files and the
preexisting untracked research families. These changes were reviewed above
before accepting the new baseline.

Both manuscripts compile cleanly. The revision validation records original
source preservation, retained labels/tags, exact separation and record checks.
Final map validation, freshness, rendering, unit tests and representative
retrieval queries are recorded in the revision verification artifact.
These checks do not certify every mathematical proof or establish hardness.

Pre-commit review removed a redundant final blank line in each new crypto
section. The two new source pins were updated after verifying that all other
bytes were unchanged. This whitespace cleanup changes no statement or proof.
