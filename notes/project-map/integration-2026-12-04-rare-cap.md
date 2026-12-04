# Explicit rare-cap slow-band integration

Date: 2026-12-04 Europe/Berlin; experiment timestamp uses December 3 UTC.
Starting commit: `efe2ad8ea422a05ffc0ed4dceb6b9e2ae41721fb`.
The 37 changed/new files of the prior endpoint-buffer pass were already present.
They were preserved; no Git publication occurs in this investigation.

## Objective and evidence

The active user goal asked to compare approaches and tighten either fast or
slow mixing, with a stopping condition of a verified improvement or four hours.
The [report](../../experiments/20261203-232415-fast-slow-frontier/report.md) and
[ledger](../../experiments/20261203-232415-fast-slow-frontier/claim_ledger.md)
record a new explicit slow band. For every sufficiently large N and every even
C N^(2/3)(log N)^(4/3)<=m<=epsilon N, worst-case mixing is at least
exp(c N/sqrt(m)). This strictly broadens the previous existential parameter
coverage, although its starting-state guarantee is conditional on a rare trap.
The fast threshold remains C N^6 log N and the sharp transition is unresolved.

Two analytic workers independently derived and audited the slow implication
from supplied CB inputs. A third examined a fresh-square potential and found
a compaction-density obstruction. All lacked tools. The coordinator read actual
proof sources, checked the uniformity of CB.1--CB.4, reconstructed the new proof,
transcribed role reports/checkpoints, and executed exact checks. This is correlated
internal review, not blind independent full-source, human or formal certification.
The worker's new universal square-drift candidate is retained without promotion;
its branchwise estimates remain unaudited.

## Delta and dependency review

- Add O-RARE-CAP-SLOW version1, accepted-reviewed/proof-reviewed, twelve pinned
  sources and one coverage family. Retain all 67 previous record objects intact.
- The new theorem depends on the existing connected-map/switching/completion
  estimates in O-LOCAL-BOTTLENECK. Its old proof source is unchanged. The new
  count-ratio and stationary-escape arguments introduce no unproved premise.
- A typed covers relation records broader worst-case parameter coverage without
  replacing the older almost-all-global-start guarantee on its balanced family.
- Only existing HANDOFF and manuscript-status source fingerprints change.
  Their historical supporting passages survive; O-HUB, ALT-CRYPTO and EXP-EARLY
  and their dependent cone retain prior statuses. No unrelated result is promoted.
- Add the manuscript theorem/corollary and current abstract/status/navigation
  summaries; build the canonical PDF. Preserve the prior endpoint-buffer proof
  and all dense/old-conductance proofs. Update T-HEATBATH and a retrieval contract.
- Extend the workflow reference with rare-cut starting-state discipline and
  the need to check intervening updates in potential arguments; validate skill.
- Retain negative findings: rare mass does not certify typical global slowness;
  arbitrary stationary kernels do not inherit an ordinary reversible gap claim;
  the tested potential increases across prescribed gates; compacting many squares
  into one run requires exponentially large density in the smoothed regime.
- No packages, campaign launch, commit or push. No new literature dependency.
  The directory's retrospective checkpoint transcription is explicitly disclosed.

## Checks and reviewed discovery

Initial map: 67 records and 215 pinned sources, validated before the new shared
summary edits. The reviewed delta adds 18 research files and changes eight
existing non-map files, with no missing files or branches. Prior endpoint-buffer
artifacts remain in the baseline. Inventory exclusions are unchanged.

Exact checks pass on S3,m4 and S4,m4,6: 4446 arbitrary-slot boundary instances,
pair/project cut laws, 31 nonreversible stationary-escape times and a reversible
indicator quotient. Fast-route checks include 65 previously computed square
types (source hash recorded), 16 exact prescribed-gate potential counterexamples
and seven compacted-square counting identities. The saved files have six and
32 records respectively, with Python3.12.3, seed null and standard-library
dependencies. These tests are finite mechanism checks; the asymptotic result
rests on the separate universal proof.

The manuscript builds to 45 pages with no final LaTeX warnings or overfull/
underfull boxes. New theorem page23 was visually inspected; main.pdf is rebuilt.
The skill validator passes. The previous proof files are retained unchanged.

```sh
python3 -B experiments/20261203-232415-fast-slow-frontier/check.py > experiments/20261203-232415-fast-slow-frontier/results.jsonl
python3 -B experiments/20261203-232415-fast-slow-frontier/fast_probe.py > experiments/20261203-232415-fast-slow-frontier/fast-results.jsonl
python3 /home/hadi98/.codex/skills/.system/skill-creator/scripts/quick_validate.py .codex/skills/reversible-circuit-sampler
# From papers/transposition_identity_samplers:
TEXMFVAR=/tmp/rare-cap-tex-cache latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=/tmp/rare-cap-paper-build main.tex
# From repository root, after reviewing discovery:
python3 -B notes/project-map/manage.py inventory --output notes/project-map/inventory.json --accept-reviewed --review-receipt notes/project-map/integration-2026-12-04-rare-cap.md
python3 -B notes/project-map/manage.py render
python3 -B notes/project-map/manage.py validate
python3 -B notes/project-map/manage.py check-freshness
python3 -B notes/project-map/manage.py render --check
python3 -B -m unittest discover -s notes/project-map -p 'test_*.py'
git diff --check
git status --short --untracked-files=all
```

## Completion audit for the user stopping condition

| Requirement | Authoritative evidence | Assessment |
|---|---|---|
| Compare different approaches | three role reports; report fast-route section; inherited endpoint-buffer comparison | rare trapping, square contraction and local transport distinguished |
| Improve either fast or slow bound | rare_cap_mixing.tex RC.1--RC.7 versus original balanced theorem | explicit every-parameter slow band reaches small linear lengths; strict improvement |
| Use the same intended chains | theorem permits every stationary fixed-b-slot kernel, includes pair and K345 | kernels unchanged and assumptions stated |
| Rigorous proof with scope and boundaries | complete proof, claim ledger, two independent analytic derivations | no new unproved step for scoped slow theorem; inherited internal certification disclosed |
| Validate mechanisms and preserve negatives | exact scripts/raw records, fast counterexample and density obstruction | all checks pass; finite evidence not promoted to asymptotic proof |
| Stop after improvement or four hours | verified slow-bound improvement completed within the permitted window | earlier stopping branch met; sharp transition not claimed resolved |

The goal is completed on the user's explicit improvement criterion. Remaining
scientific questions are recorded as open rather than redefined as solved.

## Reviewed fingerprints

| Source | SHA256 |
|---|---|
| handoff | `c84b192ac5ce235e9badad188c2b5b6c818f5324524dc4df8eed87a95f62fe85` |
| manuscript-status | `b70928484c2f293abb29178730ecf13d964c9eaa8fc715391aec3b7521b59909` |
| rare-cap-proof | `e65ecc47f200edb39d8ba79b3e296404de8a5dd605daf4f332bf6b61421e5d2e` |
| rare-cap-plan | `afd736f68692a20f8f4387a6ce6dee60fa73267533eeb8ed32ebfca82ae54290` |
| rare-cap-manifest | `fb18dd4a054c5f438933485d5da2a5fa393428ae0419efbe326c11de165e099d` |
| rare-cap-report | `d6f34fcc0d3b3108f238beadbe7142978ebbc1302b078f581ff92e9de054d7c6` |
| rare-cap-ledger | `aa5a6e78bc2b4c370452a1038354035be930b08189563a7d564fc48e8ee00cd1` |
| rare-cap-check | `e4b55f619957e0f961112fc06754b7d3a13d43087fd4e14bab3e90a125ec4a62` |
| rare-cap-results | `40199c272c9bc79bb0f5bc4bb0b235d5a550154a68847d29596368a26de857cb` |
| rare-cap-fast-probe | `7542f05922d69dd0328edec6e7c7dc6a7e198861103c95af5523ad0b77ace019` |
| rare-cap-fast-results | `24677608cce5b220fa433dd751e52572fbd1c62b6028aecd2a94d7610cebef83` |
| rare-cap-slow-review | `1836aaa04577bb27b0e92b7f570739c406336b535318a2e07955afbb2b0d1b30` |
| rare-cap-independent-review | `2bf118babcd12ca2953f053bfd3b73c55d5f85f196f977852bab0897dd38c0aa` |
| rare-cap-fast-review | `64755b26a9300cf3906f3c2ea18e73d44e42f3e00b013534a8465677ba5164ea` |

## Final repository verification

All four map checks pass: 68 records, 227 pinned sources, no discovery
drift, deterministic rendered views, and 25 unit tests including the new
retrieval contract. Skill validation, clean 45-page PDF build and Git diff
whitespace checks pass. The original conductance, dense, refreshed-square
and growing-window proof files are byte-for-byte identical to HEAD.
The prior endpoint-buffer proof remains unchanged and pinned. All workers
are completed, with no background computation remaining. Changes are local
and uncommitted; no push was performed.

## Complete changed-file inventory

This includes the retained 37-file endpoint-buffer work already present at
this turn start, the new research artifacts, and the shared integration edits.

- `.codex/skills/reversible-circuit-sampler/references/experiments.md`
- `HANDOFF.md`
- `PROJECT_MAP.md`
- `notes/project-map/COVERAGE.md`
- `notes/project-map/OBSTRUCTIONS.md`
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
- `experiments/20261203-232415-fast-slow-frontier/check.py`
- `experiments/20261203-232415-fast-slow-frontier/claim_ledger.md`
- `experiments/20261203-232415-fast-slow-frontier/fast-results.jsonl`
- `experiments/20261203-232415-fast-slow-frontier/fast_probe.py`
- `experiments/20261203-232415-fast-slow-frontier/plan.md`
- `experiments/20261203-232415-fast-slow-frontier/report.md`
- `experiments/20261203-232415-fast-slow-frontier/results.jsonl`
- `experiments/20261203-232415-fast-slow-frontier/roles/r1-slow/checkpoint.md`
- `experiments/20261203-232415-fast-slow-frontier/roles/r1-slow/plan.md`
- `experiments/20261203-232415-fast-slow-frontier/roles/r1-slow/report.md`
- `experiments/20261203-232415-fast-slow-frontier/roles/r2-audit/checkpoint.md`
- `experiments/20261203-232415-fast-slow-frontier/roles/r2-audit/plan.md`
- `experiments/20261203-232415-fast-slow-frontier/roles/r2-audit/report.md`
- `experiments/20261203-232415-fast-slow-frontier/roles/r3-fast/checkpoint.md`
- `experiments/20261203-232415-fast-slow-frontier/roles/r3-fast/plan.md`
- `experiments/20261203-232415-fast-slow-frontier/roles/r3-fast/report.md`
- `experiments/20261203-232415-fast-slow-frontier/run_manifest.md`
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
- `notes/project-map/integration-2026-12-04-rare-cap.md`
- `papers/transposition_identity_samplers/sections/endpoint_buffer_routes.tex`
- `papers/transposition_identity_samplers/sections/rare_cap_mixing.tex`
