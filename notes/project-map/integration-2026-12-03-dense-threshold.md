# Refreshed-square dense threshold integration

Date: 2026-12-03 (Europe/Berlin).
Starting commit: `64993b2c3d68f3db14afc11f652c01f4cf521488`.
Initial checkout: main, clean. No commit or push performed in this run.

## Authorization and scope

The user asked to advance the dense fast-mixing result and seek a tighter
separation from slow mixing. This bounded investigation interprets “push the
result” as mathematical progress. No historical campaign was launched.
The coordinator used the reversible-circuit-sampler skill and assigned three
analytic roles: square progress, preparation, and an adversarial frontier
audit. All workers reported that they lacked callable tools. The coordinator
provided explicit mathematical excerpts, transcribed their returned
checkpoints and final reports, read the actual proof dependencies, and ran
all calculations. These are correlated internal analytic reviews, not blind
full-source audits or independent human/formal certification.

The [report](../../experiments/20261203-dense-threshold/report.md) and
[claim ledger](../../experiments/20261203-dense-threshold/claim_ledger.md)
promote the scoped sufficient threshold `m>=C N^6 log N`, for N>=3 and even m,
with the existing polynomial gap/conductance exponents. The original physical
pair and project kernels are unchanged. The proof uses fresh-square progress
and jointly conditions preparation, labels, root and instructions per original
input. Averaged success is not asserted pointwise for each refreshed word.

## Evidence and catalogue delta

- Add HB-DENSE-REFRESHED version 1, accepted-reviewed/proof-reviewed,
  with report, ledger and adversarial analytic report as scoped adjudications.
- Preserve HB-DENSE-PAIR-MIXING version 1 and the entire November 28 proof
  byte-for-byte. The new record depends on its structural lemmas, not on its
  old sufficient length assumption. A typed covers relation records the
  improvement without erasing its provenance.
- Add thirteen pinned sources and a narrow dense-threshold coverage family.
  The coordinator read the complete new proof, all role outputs, new exact
  scripts/raw records, and the inherited route. Earlier external dependencies
  retain their previous audit scope; no new literature theorem is invoked.
- Refresh exactly two existing source fingerprints: HANDOFF gains a dated
  result; theoretical_status cites the improved threshold. Original supporting
  passages survive. The affected records O-HUB, ALT-CRYPTO and EXP-EARLY and
  their dependent cone retain prior statuses: no unrelated normal-form,
  cryptographic or finite-spectrum claim is promoted.
- Update current frontier navigation, rank-6 T-HEATBATH, and a new retrieval
  question. Preserve historical dated statements and the old retrieval record.
- Record a reusable joint-conditioning and full-instruction lesson in the
  project's experiment reference; its skill validator passes. AGENTS,
  GOAL_SPEC and campaign launch/state files are unchanged.
- Retain negative findings: the naive union-bound removal estimate is wrong;
  the tested shape potential is not a supermartingale; nonexpansion alone
  cannot give a small test certificate; square-rich bounded-density
  preparation retains its dK abundance cost. None is a chain lower bound.
- Keep the existential slow-family quantifier, quadratic mixing and the
  all-endpoint base premise unresolved. K345 is already fast at m=4, so a
  monotone global slow-below/fast-above statement is not inferred.

## Discovery and checks before baseline acceptance

The initial catalogue validated at 65 records and 187 sources. After the
reviewed delta it validates at 66 records and 200 sources. Discovery found
19 new research files and 9 changed files after rebuilding the canonical PDF,
with no missing files or branch changes. These are the new experiment,
new proof, shared manuscript summaries, workflow reference and canonical PDF.
Ignored build caches and the self-referential map tree retain existing policy.

The deterministic checks passed: all 65 even nontrivial cycle types through
S10; 324 literal-versus-aggregated instruction cases; exact stationary refresh
on S3,m4, S4,m4 and S4,m6; unequal-input joint acceptance; boundary cases and
the shape-potential counterexample. The full November 28 checker rerun also
passed, including 10260 splices, 8208 triple comparisons and 97 scan geometries.
These are falsification checks of finite mechanisms, not experimental proof
of asymptotic mixing. The universal claims have separate counting arguments.

The manuscript builds to 40 pages with no final LaTeX warnings or overfull/
underfull boxes. Page 32, containing the new theorem and progress lemma, was
visually inspected. The rebuilt PDF replaces the tracked canonical main.pdf;
no compatibility PDF is modified. The skill validator and git diff check pass.

Commands (from the repository root unless noted):

```sh
python3 -B experiments/20261203-dense-threshold/square_probe.py --max-n 10 --full > experiments/20261203-dense-threshold/square-results.jsonl
python3 -B experiments/20261203-dense-threshold/check.py > experiments/20261203-dense-threshold/results.jsonl
python3 -B experiments/20261128-dense-mixing-audit/check.py > experiments/20261203-dense-threshold/inherited-check-results.jsonl
python3 /home/hadi98/.codex/skills/.system/skill-creator/scripts/quick_validate.py .codex/skills/reversible-circuit-sampler
# From papers/transposition_identity_samplers:
TEXMFVAR=/tmp/refreshed-square-tex-cache latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=/tmp/refreshed-square-paper-build main.tex
# From repository root, after reviewing the discovery delta:
python3 -B notes/project-map/manage.py inventory --output notes/project-map/inventory.json --accept-reviewed --review-receipt notes/project-map/integration-2026-12-03-dense-threshold.md
python3 -B notes/project-map/manage.py render
python3 -B notes/project-map/manage.py validate
python3 -B notes/project-map/manage.py check-freshness
python3 -B notes/project-map/manage.py render --check
python3 -B -m unittest discover -s notes/project-map -p 'test_*.py'
python3 -B notes/project-map/manage.py find --query HB-DENSE-REFRESHED
git diff --check
git status --short --untracked-files=all
```

## Reviewed fingerprints

| Source | SHA256 |
|---|---|
| handoff | `9bed73cd34737f6497d18f07ed5c545dc603983cdb06a74e3cf26317ffc173e1` |
| manuscript-status | `9a1063ff475828d5c378c576eb1d11447ba2d3bf2f96c9e9b0efb0393ff87b33` |
| refreshed-proof | `d67829ed374bb059604b18340907cc40a1b0d22fe5c501c9864b3129855c73db` |
| refreshed-plan | `4bcfaad5087c57c59b2ae037190d07846b4f4f89b68cfbbecb4f08c12148f5b1` |
| refreshed-manifest | `d2b8e173e4e7e5cf970d16768e967b0b378782528f35e6117f9cd3628af00a20` |
| refreshed-report | `127ba3a0be7e99d585fa44f33ec4897bcd75848baa256004f7c8eb2d06ea29a9` |
| refreshed-ledger | `7429e9385767d4aa8e2fc923fcfe1f7ee0c833c973f4453bcb2c260c3adac0ad` |
| refreshed-probe | `1d10be03df89469f8194085aae4edfb1ba84e385e37d37315b2901388abf6c90` |
| refreshed-check | `007e52b2a5f7017799cff01916455d00008d3e9d03c5ccbe744fb9aec8078cf1` |
| refreshed-square-results | `cd94e9c34030ccb7f3896f8535417d1ab751330cac0a2ab4c93ed7af91d99340` |
| refreshed-results | `594db8dbd19f4f63a06861a3418bded7305a38fe9895f52270a248946d51ed3f` |
| refreshed-inherited-results | `c01852a55aeae45d37b713d674155ed061ea1639cfd69f7344651d3af59004d7` |
| refreshed-progress | `a85a4145eb3f340c00ea25084f3fd2872f2a84d7d2d8f9db047abdb3399d2170` |
| refreshed-preparation | `d133a2524ec782f9a71506a19f278d1ef78907279fb7094b3a153ee48b1fcf60` |
| refreshed-frontier | `80f21560fbef93f05e4ece8bbbcc90c081e1730543fa994c64ee37718fce9edb` |

## Final verification

All four map checks pass: 66 records, 200 pinned sources, no discovery drift,
deterministic views, and all 25 unit tests. The new retrieval contract passes
and direct lookup resolves the new theorem and its sources. All 65 previous
record objects and the original dense proof are unchanged. Git diff --check
passes. The three workers are completed; no research process remains running.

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
- `papers/transposition_identity_samplers/sections/implications.tex`
- `papers/transposition_identity_samplers/sections/internal_sources.tex`
- `papers/transposition_identity_samplers/sections/next_steps.tex`
- `papers/transposition_identity_samplers/sections/theoretical_status.tex`
- `experiments/20261203-dense-threshold/check.py`
- `experiments/20261203-dense-threshold/claim_ledger.md`
- `experiments/20261203-dense-threshold/inherited-check-results.jsonl`
- `experiments/20261203-dense-threshold/plan.md`
- `experiments/20261203-dense-threshold/report.md`
- `experiments/20261203-dense-threshold/results.jsonl`
- `experiments/20261203-dense-threshold/roles/r1-progress/checkpoint.md`
- `experiments/20261203-dense-threshold/roles/r1-progress/plan.md`
- `experiments/20261203-dense-threshold/roles/r1-progress/report.md`
- `experiments/20261203-dense-threshold/roles/r2-preparation/checkpoint.md`
- `experiments/20261203-dense-threshold/roles/r2-preparation/plan.md`
- `experiments/20261203-dense-threshold/roles/r2-preparation/report.md`
- `experiments/20261203-dense-threshold/roles/r3-frontier/checkpoint.md`
- `experiments/20261203-dense-threshold/roles/r3-frontier/plan.md`
- `experiments/20261203-dense-threshold/roles/r3-frontier/report.md`
- `experiments/20261203-dense-threshold/run_manifest.md`
- `experiments/20261203-dense-threshold/square-results.jsonl`
- `experiments/20261203-dense-threshold/square_probe.py`
- `notes/project-map/integration-2026-12-03-dense-threshold.md`
- `papers/transposition_identity_samplers/sections/refreshed_square_mixing.tex`
