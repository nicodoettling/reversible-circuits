# Noisy-circuit/Fourier integration receipt

Date: 2026-12-04 Europe/Berlin. Starting commit
`48a1e832deb161c7149af3f08755bc7e632b69bc`; starting tree clean.
The current user request authorizes assumption design and its FFT/butterfly
connection, separately from historical mixing campaigns. No goal or campaign
was launched. No commit/push is performed in this research turn.

## Review and delta

The coordinator read the project map, relevant HANDOFF/GOAL/skill references,
previous noise and compact-circuit audits, and primary-source pointers. Three
tool-enabled workers independently wrote owned checkpoints and final reports.
The coordinator reconstructed the reductions and negative claims, then executed
six deterministic exact checks. All assertions passed. No security experiment,
sampler change, or new nonlinear hardness proof is claimed.

Initial evidence validation passed at 69 records/236 sources; freshness showed
only the new audit artifacts, with no changed or missing prior source. Add
ALT-LPN-FOURIER v1, accepted-reviewed/proof-reviewed for elementary reductions
and attacks, and ALT-NCT-CODE v1, open for the new precisely specified
conjecture. Add nine source pins, a separate model, one coverage family, three
external contextual inputs, and a navigation route. Preserve every previous
record and source object unchanged; no old premise or descendant changes.
The baseline record depends on ALT-COMPACT-AUDIT only for its previously
proved clean equality advantage when deriving the noisy version.
No HANDOFF, manuscript, skill, campaign priority or research target is edited.

The full faulty gate list is not silently hidden: the proposed interface
exposes the full encoder and canonical received-data circuit. Literal fault
locations remain outside that different problem. Retain the Bernoulli any-tape
attack, half-budget repair, distance-two identity-code obstruction, constant
noise leakage, nonlinear error propagation, and shallow butterfly attacks.
The GL/LPN baseline is not a security reduction for the random-NCT ensemble.
All security statuses and source-review limitations remain explicit.

## Reviewed fingerprints

| Source | SHA256 |
|---|---|
| noisy-code-plan | `48857eca884d069e7b6004575eff0bf76eb8ed85e5251ad87b08839889f65fb5` |
| noisy-code-report | `af031c66fd033e32260c4ab01bbcd0f4c1c63b384b27bfaaecd92d1a49a8b882` |
| noisy-code-ledger | `079306756746178c71ed19642a7e97bd36ecdbb566e096d72bc5fc0b49447f18` |
| noisy-code-manifest | `3fc689e3d80c5f08199654d4ccf089bb2506d024d436de946d33910156e98a91` |
| noisy-code-check | `2fb4e5874b92addd4a1c8c6ec83df4690a05a1d1f8e4de6922e8cf2cf9ecab6b` |
| noisy-code-results | `58a3c4282121edc74281ffc5eb83669c4ba3d143b219593596abd0753d91ee26` |
| noisy-code-lpn | `8e14adfbd8db778117e89d726e8006ec2d5873d8a2ca37dd5ba279c2877f44d8` |
| noisy-code-noise | `1300bac52777f48a0b1adc179ed09063457f25ea79ae5f9056c27bbc3d755466` |
| noisy-code-fourier | `197400d9df6d8cfae9061ef1e36b1f5afc11442a14b22d70d7191eae2181374a` |

## Validation commands

```sh
python3 -B experiments/20261204-noisy-circuits-fourier/check.py > experiments/20261204-noisy-circuits-fourier/results.jsonl
python3 -B notes/project-map/manage.py inventory --output notes/project-map/inventory.json --accept-reviewed --review-receipt notes/project-map/integration-2026-12-04-noisy-circuits-fourier.md
python3 -B notes/project-map/manage.py render
python3 -B notes/project-map/manage.py validate
python3 -B notes/project-map/manage.py check-freshness
python3 -B notes/project-map/manage.py render --check
python3 -B -m unittest discover -s notes/project-map -p 'test_*.py'
python3 -B notes/project-map/manage.py find --query ALT-NCT-CODE
git diff --check
git status --short --untracked-files=all
```

The final check result and complete changed-file inventory follow below.

## Final verification and complete changed-file inventory

All four checks pass: 71 records, 245 pinned sources, no discovery drift,
deterministic generated views, and 25 unit tests. The new conjecture retrieval
resolves to its source artifacts. Git whitespace checking passes. The exact
algebra checks passed before the documentation-only integration. All three
workers completed, with no background computation or unresolved tooling issue.
The following is the complete dirty-tree inventory for this turn:

```text
 M PROJECT_MAP.md
 M notes/project-map/COVERAGE.md
 M notes/project-map/RESULTS.md
 M notes/project-map/catalogue.json
 M notes/project-map/inventory.json
?? experiments/20261204-noisy-circuits-fourier/check.py
?? experiments/20261204-noisy-circuits-fourier/claim_ledger.md
?? experiments/20261204-noisy-circuits-fourier/plan.md
?? experiments/20261204-noisy-circuits-fourier/report.md
?? experiments/20261204-noisy-circuits-fourier/results.jsonl
?? experiments/20261204-noisy-circuits-fourier/roles/fourier/checkpoint.md
?? experiments/20261204-noisy-circuits-fourier/roles/fourier/report.md
?? experiments/20261204-noisy-circuits-fourier/roles/lpn/checkpoint.md
?? experiments/20261204-noisy-circuits-fourier/roles/lpn/report.md
?? experiments/20261204-noisy-circuits-fourier/roles/noise/checkpoint.md
?? experiments/20261204-noisy-circuits-fourier/roles/noise/report.md
?? experiments/20261204-noisy-circuits-fourier/run_manifest.json
?? notes/project-map/integration-2026-12-04-noisy-circuits-fourier.md
```
