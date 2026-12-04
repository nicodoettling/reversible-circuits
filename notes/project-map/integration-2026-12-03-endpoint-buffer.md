# Endpoint-buffer route integration

Date: 2026-12-03, Europe/Berlin.
Starting commit: `efe2ad8ea422a05ffc0ed4dceb6b9e2ae41721fb`.
Initial main checkout was clean; the preceding research result was published.
This bounded research follow-up does not commit or push.

## Scope and review

The user asked to exploit the N log N scale of approximately equal endpoint
counts in the route construction. The coordinator used the project skill,
read the relevant source proofs, and assigned three analytic roles: exact
counting, local transport, and coupling audit. Workers had no tools and saw
explicit excerpts; their returned analyses were transcribed into role-owned
directories. The coordinator reconstructed the proofs and executed all checks.
This is correlated internal review, not blind independent full-source, human
or formal certification. No background campaign or broad literature review
was started.

The [report](../../experiments/20261203-endpoint-buffer-routing/report.md) and
[ledger](../../experiments/20261203-endpoint-buffer-routing/claim_ledger.md)
promote exact state/edge-demand cancellation, the one-base-length comparison,
the scoped size-biased exposure flow, and a fresh instruction-buffer lemma.
The all-endpoint base gap and fixed-length auxiliary-buffer localization
remain unresolved. The unconditional local-mixing threshold stays N^6 log N.

## Catalogue delta and affected claims

- Add HB-ENDPOINT-BUFFER version 1, accepted-reviewed/proof-reviewed, with
  explicit conditional local-mixing application and unresolved obligations.
  Its fifteen new pinned sources include complete proofs, scripts/results,
  report/ledger and all three analytic reviews. Add a narrow experiment family.
- Dependency is the preserved CB.7 endpoint estimate in HB-CONDUCTANCE-BOUNDS.
  The new exact ratio argument is self-contained; no new literature dependency.
  HB-WINDOW-REDUCTIONS remains useful with its smaller comparison loss. A typed
  covers relation records only the new single-length sufficient premise.
- Keep all 66 previous record objects unchanged, verified against HEAD.
  The growing-window, conductance, dense-mixing and refreshed-square proof
  sources are preserved byte-for-byte. No old mathematical verdict is erased.
- Refresh exactly two existing whole-file fingerprints: HANDOFF gains a dated
  summary; theoretical_status cites the new one-length reduction. Previously
  supporting passages remain intact. O-HUB, ALT-CRYPTO and EXP-EARLY and their
  dependency cone retain prior statuses; no unrelated result is promoted.
- Update the frontier, rank-6 T-HEATBATH navigation and one retrieval contract.
  The route's correction usually has nonidentity product. All endpoints are
  required in the base premise. Counting cannot be cited as local installation.
- Retain negative results: prescribed-gate absence is typical at N log N;
  Hurwitz exposure has a size-biased input and a recycling condition; a
  monochromatic word obstructs per-word instruction synchronization; small
  exceptional mass cannot be dropped from a Poincare comparison. None of
  these is a slow-mixing theorem in the N log N regime.
- Add a reusable exact-counting/conditioning lesson to the experiment skill
  reference. Its validator passes. AGENTS, GOAL_SPEC and campaign files are
  untouched. All new role artifacts were read during synthesis, including
  their explicit retrospective checkpoint-transcription disclosure.

## Validation and discovery before baseline acceptance

The starting map passed at 66 records and 200 sources. During integration,
expected source drift identified HANDOFF and manuscript-status edits; these
were reviewed before pin updates. Discovery listed 21 new research files and
the shared document/proof-build changes, with no missing files or branches.
No inventory exclusion policy is changed. The new record validates at
67 records and 215 pinned sources.

Exact route checks include S3,m4; S4,m4,6; nonidentity S3,m5,6 and S4,m5;
pointwise endpoint counts through S6; and 600 scan normalizations. Literal
instruction checks cover all 65 even nontrivial cycle types through S10 plus
the two phases of six monochromatic-word obstructions. All 48033 exposure
paths and one/two-position count identities pass across all small endpoints.
These are deterministic falsification checks; asymptotic claims have separate
universal proofs. Raw outputs retain Python 3.12.3, starting commit, commands,
parameters and seed null. There are no nonstandard Python dependencies.

The final manuscript builds to 43 pages with no LaTeX warnings or overfull/
underfull boxes. The new proof page 25 was visually inspected; the canonical
main.pdf is rebuilt. No compatibility PDF is changed.

Commands run from the repository root unless noted:

```sh
python3 -B experiments/20261203-endpoint-buffer-routing/check.py > experiments/20261203-endpoint-buffer-routing/results.jsonl
python3 -B experiments/20261203-endpoint-buffer-routing/drift_check.py > experiments/20261203-endpoint-buffer-routing/drift-results.jsonl
python3 -B experiments/20261203-endpoint-buffer-routing/exposure_check.py > experiments/20261203-endpoint-buffer-routing/exposure-results.jsonl
python3 /home/hadi98/.codex/skills/.system/skill-creator/scripts/quick_validate.py .codex/skills/reversible-circuit-sampler
# From papers/transposition_identity_samplers:
TEXMFVAR=/tmp/endpoint-buffer-tex-cache latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=/tmp/endpoint-buffer-paper-build main.tex
# From the root, after source/discovery review:
python3 -B notes/project-map/manage.py inventory --output notes/project-map/inventory.json --accept-reviewed --review-receipt notes/project-map/integration-2026-12-03-endpoint-buffer.md
python3 -B notes/project-map/manage.py render
python3 -B notes/project-map/manage.py validate
python3 -B notes/project-map/manage.py check-freshness
python3 -B notes/project-map/manage.py render --check
python3 -B -m unittest discover -s notes/project-map -p 'test_*.py'
python3 -B notes/project-map/manage.py find --query HB-ENDPOINT-BUFFER
git diff --check
git status --short --untracked-files=all
```

## Reviewed fingerprints

| Source | SHA256 |
|---|---|
| handoff | `f6c1bd84a4bec812ff0f615763df6381d416b3658cc096adb56268622731db49` |
| manuscript-status | `3ac424e216462942619de1030d4f5b6ef8c4a4ed44c818d8ae8a652fa3c4c691` |
| endpoint-buffer-proof | `9a3fdfba291aa855234e2ae414e94a431a18e0dd58fc693c057f108dd9df37db` |
| endpoint-buffer-plan | `8a80e2e35e22558eac853812048c3a92251b8666dee6277e7c8961ddb411eed1` |
| endpoint-buffer-manifest | `616d7879225afc5926d83e87e00f22e93f4c4f886ce53a37e30967b346c47591` |
| endpoint-buffer-report | `549b5954b9fb8d69682edf1ae3d96d1f045ae9075b10ed3309836cc08a379522` |
| endpoint-buffer-ledger | `6846a71d8d823c33bf69330c1be2812e442939bacfc49d719b7ae1151185cd62` |
| endpoint-buffer-check | `ec4b88936bf1a8c7670b51a0388de4747ab022994e0232970a4b8a9be9d756ce` |
| endpoint-buffer-results | `e9b766eb78214ab634d5dc729f31f6b44b4a5e27076e6d1e33f606e69de43138` |
| endpoint-buffer-drift-proof | `4258dfee9f9e6eb7b23609b83dceadc289bffb78b71f1de799c46da2a0308e80` |
| endpoint-buffer-drift-check | `32c1fcfbfc49969d4d2a4de2f5b2eb2e2ab04d2ff76d8bf200088439deff2319` |
| endpoint-buffer-drift-results | `43542274234523d9dccaf5f4c8a6071dee356cca9d35661cba62e1db645fb90f` |
| endpoint-buffer-exposure-check | `f1d09f68580ee97fcd7fbd1e3bf6c04ea937656cfb28618f201f99946af7d341` |
| endpoint-buffer-exposure-results | `d984315dcc078fc03ead35ac25288cb6409c1caf55d5c7603fd7b7d94fcf3a67` |
| endpoint-buffer-counting-review | `26e1f924cad4289d7e7ea56e494fdb9e29f971122cefbfbd886cb009afb826c3` |
| endpoint-buffer-transport-review | `f21989c8c0af3364c422a1112f121ae1483c64b421187fdb3b95c8f80cf30e6f` |
| endpoint-buffer-coupling-review | `9b834f6bc7771b10fc58e0c28387adfa01f7e2a672519dad2a983a0a5e39f311` |

## Final verification

All four map checks pass: 67 records, 215 sources, no discovery drift,
deterministic views and all 25 unit tests. The new retrieval contract and
direct record lookup pass. The skill validator, manuscript build and Git
diff whitespace check pass. All three analytic workers have completed.
The canonical PDF and all new research artifacts remain local and uncommitted.

## Complete changed-file inventory

- `.codex/skills/reversible-circuit-sampler/references/experiments.md`
- `HANDOFF.md`
- `PROJECT_MAP.md`
- `notes/project-map/COVERAGE.md`
- `notes/project-map/RESULTS.md`
- `notes/project-map/TARGETS.md`
- `notes/project-map/catalogue.json`
- `notes/project-map/inventory.json`
- `notes/project-map/retrieval_checks.json`
- `papers/transposition_identity_samplers/README.md`
- `papers/transposition_identity_samplers/main.pdf`
- `papers/transposition_identity_samplers/main.tex`
- `papers/transposition_identity_samplers/sections/internal_sources.tex`
- `papers/transposition_identity_samplers/sections/next_steps.tex`
- `papers/transposition_identity_samplers/sections/theoretical_status.tex`
- `experiments/20261203-endpoint-buffer-routing/check.py`
- `experiments/20261203-endpoint-buffer-routing/claim_ledger.md`
- `experiments/20261203-endpoint-buffer-routing/drift-results.jsonl`
- `experiments/20261203-endpoint-buffer-routing/drift_check.py`
- `experiments/20261203-endpoint-buffer-routing/exposure-results.jsonl`
- `experiments/20261203-endpoint-buffer-routing/exposure_check.py`
- `experiments/20261203-endpoint-buffer-routing/instruction_buffer_lemma.md`
- `experiments/20261203-endpoint-buffer-routing/plan.md`
- `experiments/20261203-endpoint-buffer-routing/report.md`
- `experiments/20261203-endpoint-buffer-routing/results.jsonl`
- `experiments/20261203-endpoint-buffer-routing/roles/r1-counting/checkpoint.md`
- `experiments/20261203-endpoint-buffer-routing/roles/r1-counting/plan.md`
- `experiments/20261203-endpoint-buffer-routing/roles/r1-counting/report.md`
- `experiments/20261203-endpoint-buffer-routing/roles/r2-local-transport/checkpoint.md`
- `experiments/20261203-endpoint-buffer-routing/roles/r2-local-transport/plan.md`
- `experiments/20261203-endpoint-buffer-routing/roles/r2-local-transport/report.md`
- `experiments/20261203-endpoint-buffer-routing/roles/r3-coupling-audit/checkpoint.md`
- `experiments/20261203-endpoint-buffer-routing/roles/r3-coupling-audit/plan.md`
- `experiments/20261203-endpoint-buffer-routing/roles/r3-coupling-audit/report.md`
- `experiments/20261203-endpoint-buffer-routing/run_manifest.md`
- `notes/project-map/integration-2026-12-03-endpoint-buffer.md`
- `papers/transposition_identity_samplers/sections/endpoint_buffer_routes.tex`
