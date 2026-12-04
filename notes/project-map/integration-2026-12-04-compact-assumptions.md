# Compact-circuit assumption audit integration

Date: 2026-12-04 Europe/Berlin. Starting commit:
`efe2ad8ea422a05ffc0ed4dceb6b9e2ae41721fb`.
The 57 changed/new files recorded in the previous rare-cap receipt were already
present. This audit preserves that work and does not commit or push.

## Reviewed delta and verdict

The user asked to audit both proposed full-description compact-circuit
assumptions against the new attack on Canetti et al. Three tool-enabled
workers independently wrote checkpoints and reports in their role directories.
The coordinator read the reports and primary-source statements, reconstructed
an elementary short-time attack, checked the history-search bounds and rare-seed
calculation, and ran exact counting/direct enumeration.

Add ALT-COMPACT-AUDIT version 1 and nine pinned sources. Retain all 68 previous
record objects and all 227 previous source fingerprints unchanged. Add one
separate compact-circuit model, coverage family, external input and navigation
route. No previous theorem premise changed and no logical descendant requires
re-adjudication. No manuscript, HANDOFF, workflow reference, priority or campaign
launch is changed by this audit. Its scope is the current user-authorized check.

The accepted-reviewed/proof-reviewed status certifies only the scoped elementary
rejections and the documented audit. The general computational mixing and
history-preimage assumptions remain unresolved. The external SCP statement is
used with its exact hypotheses; its cited spectral theorem was not independently
reproved. The stronger quadratic-time attack remains conditional and unpromoted.
The stationary rare-seed result is retained as a limitation on a naive attack,
not as positive security evidence. No new cryptographic assumption is accepted.

Initial map checks passed: 68 records, 227 sources, rendered views consistent;
discovery identified the newly created audit artifacts only. The new directory
has 12 compact research files. Inventory exclusions are unchanged. No sampler
logic changed. The deterministic exact check produced 32 records and eight direct
enumerations evaluating 202154 identity words, with all assertions passing.
Python version, parameters, command, source PDF hash and artifact hashes are in
[the manifest](../../experiments/20261204-compact-assumption-audit/run_manifest.json).

## Reviewed source fingerprints

| Source | SHA256 |
|---|---|
| compact-audit-plan | `b05c8da5e5c9474e551b73ccce08bc9c76839ee8c5fd47ee38befc55e496c260` |
| compact-audit-report | `def406ec1b2ed241bba8dd823492e64e36144b743cabd221973791ffaf61f74c` |
| compact-audit-ledger | `33539d7bf079cf8dfad7ec06c3c76e9bef93305f25fffb472c52fc603abb6805` |
| compact-audit-manifest | `38e5e54f28c545373f1a9fa8e40385e6c685a51ba9b2113d06a1c81ce770cd59` |
| compact-audit-check | `691b271afe50bea44199e3e7c4b74c5b8f37bf374e1f45b62a3eb548e9450dc7` |
| compact-audit-results | `b5daf25123c70b265e9bb44e0f7f5d5281e24b1fd77fd1bc56f0d5c0d857dc75` |
| compact-audit-paper | `be0424c79150615cb7911a22c01045369ddd3421ae1a6107a645bf59f879a25d` |
| compact-audit-inversion | `c9036242aae8c98002e37621351b403f763313316553f622be0e58c8636b3e12` |
| compact-audit-bridge | `fe6e3063f5796e7b6978eb08d811149709c781b1664689191e4b0a8c94414525` |

## Verification commands

```sh
python3 -B experiments/20261204-compact-assumption-audit/check.py > experiments/20261204-compact-assumption-audit/results.jsonl
python3 -B notes/project-map/manage.py inventory --output notes/project-map/inventory.json --accept-reviewed --review-receipt notes/project-map/integration-2026-12-04-compact-assumptions.md
python3 -B notes/project-map/manage.py render
python3 -B notes/project-map/manage.py validate
python3 -B notes/project-map/manage.py check-freshness
python3 -B notes/project-map/manage.py render --check
python3 -B -m unittest discover -s notes/project-map -p 'test_*.py'
python3 -B notes/project-map/manage.py find --query ALT-COMPACT-AUDIT
git diff --check
git status --short --untracked-files=all
```

Final verification and the complete dirty-tree inventory are appended after the
checks. The inventory includes retained changes from previous turns; it does
not imply that this audit authored those files.

## Final verification

All four map checks pass: 69 records, 236 pinned sources, no discovery drift,
deterministic views, and 25 unit tests. The new-record retrieval resolves to
all nine sources. Git whitespace checking passes. The exact numerical checks
are recorded above and were not repeated after documentation-only changes.
No external spectral theorem or general security claim was promoted.

## Complete changed-file inventory

This includes all retained earlier changes. This audit added its twelve-file
experiment directory and this receipt; it updated PROJECT_MAP.md, catalogue,
inventory and generated coverage/obstruction navigation. The other existing
modifications belong to earlier work.

```text
 M .codex/skills/reversible-circuit-sampler/references/experiments.md
 M HANDOFF.md
 M PROJECT_MAP.md
 M notes/project-map/COVERAGE.md
 M notes/project-map/OBSTRUCTIONS.md
 M notes/project-map/RESULTS.md
 M notes/project-map/TARGETS.md
 M notes/project-map/catalogue.json
 M notes/project-map/inventory.json
 M notes/project-map/retrieval_checks.json
 M papers/transposition_identity_samplers/README.md
 M papers/transposition_identity_samplers/main.pdf
 M papers/transposition_identity_samplers/main.tex
 M papers/transposition_identity_samplers/sections/internal_sources.tex
 M papers/transposition_identity_samplers/sections/next_steps.tex
 M papers/transposition_identity_samplers/sections/theoretical_status.tex
?? experiments/20261203-232415-fast-slow-frontier/check.py
?? experiments/20261203-232415-fast-slow-frontier/claim_ledger.md
?? experiments/20261203-232415-fast-slow-frontier/fast-results.jsonl
?? experiments/20261203-232415-fast-slow-frontier/fast_probe.py
?? experiments/20261203-232415-fast-slow-frontier/plan.md
?? experiments/20261203-232415-fast-slow-frontier/report.md
?? experiments/20261203-232415-fast-slow-frontier/results.jsonl
?? experiments/20261203-232415-fast-slow-frontier/roles/r1-slow/checkpoint.md
?? experiments/20261203-232415-fast-slow-frontier/roles/r1-slow/plan.md
?? experiments/20261203-232415-fast-slow-frontier/roles/r1-slow/report.md
?? experiments/20261203-232415-fast-slow-frontier/roles/r2-audit/checkpoint.md
?? experiments/20261203-232415-fast-slow-frontier/roles/r2-audit/plan.md
?? experiments/20261203-232415-fast-slow-frontier/roles/r2-audit/report.md
?? experiments/20261203-232415-fast-slow-frontier/roles/r3-fast/checkpoint.md
?? experiments/20261203-232415-fast-slow-frontier/roles/r3-fast/plan.md
?? experiments/20261203-232415-fast-slow-frontier/roles/r3-fast/report.md
?? experiments/20261203-232415-fast-slow-frontier/run_manifest.md
?? experiments/20261203-endpoint-buffer-routing/check.py
?? experiments/20261203-endpoint-buffer-routing/claim_ledger.md
?? experiments/20261203-endpoint-buffer-routing/drift-results.jsonl
?? experiments/20261203-endpoint-buffer-routing/drift_check.py
?? experiments/20261203-endpoint-buffer-routing/exposure-results.jsonl
?? experiments/20261203-endpoint-buffer-routing/exposure_check.py
?? experiments/20261203-endpoint-buffer-routing/instruction_buffer_lemma.md
?? experiments/20261203-endpoint-buffer-routing/plan.md
?? experiments/20261203-endpoint-buffer-routing/report.md
?? experiments/20261203-endpoint-buffer-routing/results.jsonl
?? experiments/20261203-endpoint-buffer-routing/roles/r1-counting/checkpoint.md
?? experiments/20261203-endpoint-buffer-routing/roles/r1-counting/plan.md
?? experiments/20261203-endpoint-buffer-routing/roles/r1-counting/report.md
?? experiments/20261203-endpoint-buffer-routing/roles/r2-local-transport/checkpoint.md
?? experiments/20261203-endpoint-buffer-routing/roles/r2-local-transport/plan.md
?? experiments/20261203-endpoint-buffer-routing/roles/r2-local-transport/report.md
?? experiments/20261203-endpoint-buffer-routing/roles/r3-coupling-audit/checkpoint.md
?? experiments/20261203-endpoint-buffer-routing/roles/r3-coupling-audit/plan.md
?? experiments/20261203-endpoint-buffer-routing/roles/r3-coupling-audit/report.md
?? experiments/20261203-endpoint-buffer-routing/run_manifest.md
?? experiments/20261204-compact-assumption-audit/check.py
?? experiments/20261204-compact-assumption-audit/claim_ledger.md
?? experiments/20261204-compact-assumption-audit/plan.md
?? experiments/20261204-compact-assumption-audit/report.md
?? experiments/20261204-compact-assumption-audit/results.jsonl
?? experiments/20261204-compact-assumption-audit/roles/bridge/checkpoint.md
?? experiments/20261204-compact-assumption-audit/roles/bridge/report.md
?? experiments/20261204-compact-assumption-audit/roles/inversion/checkpoint.md
?? experiments/20261204-compact-assumption-audit/roles/inversion/report.md
?? experiments/20261204-compact-assumption-audit/roles/paper/checkpoint.md
?? experiments/20261204-compact-assumption-audit/roles/paper/report.md
?? experiments/20261204-compact-assumption-audit/run_manifest.json
?? notes/project-map/integration-2026-12-03-endpoint-buffer.md
?? notes/project-map/integration-2026-12-04-compact-assumptions.md
?? notes/project-map/integration-2026-12-04-rare-cap.md
?? papers/transposition_identity_samplers/sections/endpoint_buffer_routes.tex
?? papers/transposition_identity_samplers/sections/rare_cap_mixing.tex
```
