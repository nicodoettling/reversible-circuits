# Targeted jumps integration, 2026-12-16

Based on c2c2093fdebcbe8ea2340fe4d7fc61840852dc1b with prior worktree
changes. Exact new statements are in manuscript Section 25.
[Report](../../experiments/20261216-114740-reversible-cap-jump/report.md)
and [claim ledger](../../experiments/20261216-114740-reversible-cap-jump/claim-ledger.md)
bind the verdicts below. This is a single-session mathematical review
with reproduced enumeration checks. External certification is pending.

## Decisions

- HB-CAP-JUMP v1 records reversible sparse escape, the finite count test,
  contraction and the frequency of large edits. Used the vertex sweep
  and (CB.4) in the reviewed HB-CONDUCTANCE-BOUNDS proof. The older
  provisional HB-NONLOCAL-LIFT record keeps its status. The historical
  conditional guide predates the manuscript's constructive lemma. Only
  the elementary full-support count (UP.4) is needed from S-LINEAR-SOURCE.
- O-CAP-JUMP-BALANCE v1 keeps the negative finding for these particular
  choices of destination, even with arbitrarily large budgets. Traced
  Theorem 24.4 at its balanced cut, corrected the jump so it never
  directly refreshes one capped word to another, and checked stationary
  flow through the destination set. The earlier pooled design remains
  an experimental comparison only.
- HB-FLAGGED-REPAIR v1 uses the shorter tape in Theorem 24.3, the
  prefix density estimate (CB.7), a single trial (EX.5) from Section 22
  and the new symmetric test. This is an augmented chain with a proper
  prefix. No change to the status of the pure local question.
- T-HEATBATH v8 to v9 retains rank 6. Test the sparse projection and
  seek a larger destination family with sufficient mass at balance.
  At long lengths seek a local substitute for the prefix repair.
  Historical launch briefs and unrelated branches retain their statuses.

Read the full new section and experiment files, rechecked the stated
input interfaces in their sources, and compared the handoff and
structural summary additions to their prior matching hashes. Only
the new opening summaries changed in those two evidence sources.
Older dependent claims do not use the additions. Existing proof
statuses and affected descendants are unchanged. The source hashes
below refer to the current worktree. No unrelated fingerprints were
refreshed.

source | path | SHA-256
---|---|---
| tj-proof | `papers/transposition_identity_samplers/sections/targeted_jumps.tex` | `db3df367284b2daa72ca1fc8186556c0cda71fafca4a1e5fb7fd9f2ca8fad00d` |
| tj-report | `experiments/20261216-114740-reversible-cap-jump/report.md` | `f522ce39a8ea27980a979f1772ba763aeea826b3a4204a58fc35cacca01e42aa` |
| tj-ledger | `experiments/20261216-114740-reversible-cap-jump/claim-ledger.md` | `8bddcdbfc68a27a7deca424366502ceed1e6cfd78adc3a83030429c0a70f5e67` |
| tj-manifest | `experiments/20261216-114740-reversible-cap-jump/run_manifest.md` | `f0d753ed651d74262095f85e96f8f2b9850d3045b16f5efdc7b5db221e5fae5f` |
| tj-jump | `experiments/20261216-114740-reversible-cap-jump/jump.py` | `840dcc92d9c2ef388b9b84912f8d0fdd69ff8f735388bfeb1064ae065dc64153` |
| tj-support | `experiments/20261216-114740-reversible-cap-jump/small_support.py` | `9022ad39d0e6f2cb51dc8e7502f1afb73c05235b723a6e257bd5ee9f831f58b4` |
| tj-flagged | `experiments/20261216-114740-reversible-cap-jump/flagged.py` | `c730fd87e40f07fec066a711160023cbc615f3b1e050ed59af5b6fe337e2a871` |
| tj-check | `experiments/20261216-114740-reversible-cap-jump/check.py` | `4aee110aa21713b8ee8ed3b6bdf17e2d54045027a0d440a10de2b0fd582afcca` |
| tj-data | `experiments/20261216-114740-reversible-cap-jump/results.json` | `24c1d320bc4cffd2ed62955ef7dad4b82b1d0327fd5267b57af2489c92f32fca` |
| tj-capacity | `experiments/20261216-114740-reversible-cap-jump/capacity.py` | `6ba6645f4e50b77734bb8aa5ef48b5171066a10610dce4f33c654fd54061b722` |
| tj-capacities | `experiments/20261216-114740-reversible-cap-jump/results.jsonl` | `196c14746eabf7a801ed9389f99b4d9153b54fb6c4ed19eb92f85e954c17921a` |
| handoff | `HANDOFF.md` | `e67dc4b8cc109a1f1278ba12bf10c47b3d8e1506ff90c686df194f06e9659ede` |
| manuscript-status | `papers/transposition_identity_samplers/sections/theoretical_status.tex` | `ceedd3bd8ccbf5758f97b3cea3a66c19c7b887d16e8a2a3acaaa14f97b44fbd8` |
| mw-proof | `papers/transposition_identity_samplers/sections/marked_windows.tex` | `8ba3143f017fe8def0936213575f28f4e3d465186b31c54eb241eb66b0e11f64` |
| conductance-proof | `papers/transposition_identity_samplers/sections/conductance_obstruction.tex` | `011c0b40a926c50fe9f0ee4d2bc2005cd32c54ad9236798a87b432d48bb85984` |
| positions-proof | `papers/transposition_identity_samplers/sections/uniform_positions.tex` | `750ff499e2d27d4667719439b2bd6d74d2c9bd15d963a8caea854d68ab33dd9b` |
| extract-proof | `papers/transposition_identity_samplers/sections/short_identity_extraction.tex` | `6e0acfc74facbf61c23d4efa97208c22d4b733b933ef50dbbda0ba4b26812b11` |
| extract-code | `experiments/20261215-184458-short-identity-extraction/sampler.py` | `744f1e273a0245d374727e8a8fac41b04087fdcf69bd42c48abf4e8d1e587a74` |

## Verification and outstanding items

Both experiment outputs were reproduced exactly. The example executed.
The final two PDF copies matched, with no unresolved references or
overfull boxes in the build log. The project skill validator passed
after adding the reverse-probability diagnostic. Map rendering and its
25 unit tests passed. Retrieval by HB-CAP-JUMP, balanced trap and
randomized warning located all three records.

The initial validation and final validation have the same nine
pre-existing stale evidence fingerprints and the same affected cone.
They remain pending review.

```text
evidence drift: manuscript-dense: papers/transposition_identity_samplers/sections/rank_recursive_sampler.tex
evidence drift: expander: papers/transposition_identity_samplers/sections/expander_gate_sets.tex
evidence drift: references: papers/transposition_identity_samplers/sections/references.tex
evidence drift: window-proof: papers/transposition_identity_samplers/sections/growing_windows.tex
evidence drift: quadratic-proof: papers/transposition_identity_samplers/sections/quadratic_diagnostics.tex
evidence drift: endpoint-buffer-proof: papers/transposition_identity_samplers/sections/endpoint_buffer_routes.tex
evidence drift: rare-cap-proof: papers/transposition_identity_samplers/sections/rare_cap_mixing.tex
evidence drift: revision-history-recovery: papers/transposition_identity_samplers/sections/cryptographic_history_recovery.tex
evidence drift: revision-crypto-hiding: papers/transposition_identity_samplers/sections/cryptographic_hiding.tex
affected claims (recheck, not automatic refutation): ALT-EXPANDER, ALT-INTERLEAVED-FAULT-RECOVERY, HB-ENDPOINT-BUFFER, HB-QUADRATIC-REDUCTIONS, HB-WINDOW-REDUCTIONS, O-RARE-CAP-SLOW, S-DENSE-OLD
```

Discovery inventory was written outside the map. At the initial
freshness check 270 files were new including the plan and initial
results file of this run, 30 changed. At completion 282 are new,
30 changed. No missing files or branch changes. The increase is
confined to Section 25 and this experiment. Unrelated material
has not been reviewed, so the discovery baseline remains untouched.
Map receipts and generated views are excluded from discovery by the
existing protocol. No new historical campaign or global proof
certification is implied.
