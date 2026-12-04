# Noisy NCT attack-pass integration receipt

Date: 2026-12-04. Starting commit `48a1e832deb161c7149af3f08755bc7e632b69bc`.
The prior noisy-circuits-fourier investigation and map integration were already
uncommitted and are preserved. The user required at least 20 minutes of careful
attacks before considering the computational assumption further. The dedicated
window ran 10:33:34.418--10:54:10.288 UTC (1235.87 seconds), excluding previous
work and this map maintenance. It includes implementation, live computation,
adaptive attacks and analytical falsification; it is not continuous CPU time.

## Review and disposition

Initial validation passed 71 records/245 sources. Freshness identified only
this new experiment family, with no old changed or missing evidence. Add
ALT-NCT-ATTACK-PASS v1, accepted-reviewed/experiment-reproduced only for its
scoped generic bounds and finite records, with a does-not-imply relation to
the unchanged open ALT-NCT-CODE. Preserve all prior record/source objects.
No accepted descendant is altered, no old source fingerprint is refreshed,
and no HANDOFF, manuscript, skill, campaign priority or research target changes.

The coordinator read final reports, core and attack implementations, rederived
the ball-counting and noise-mass upper bounds, checked the independent
bound audit, and reran smallest decisive scalar checks. All 62 JSONL files parse;
67 worker source/output hashes and reported key aggregates reconcile. A complete
expensive-job replay was not done. Internal reviews are correlated, not formal
or external certification. All live jobs are closed. Two explicitly partial
runs have observed exit 130; successful rows remain available, missing rows
are not filled in. Parser/startup errors and the visited-versus-selected
recovery correction are preserved in manifests/reports.

Retain strong finite attacks, absent heuristic gains, low-degree overfitting,
concrete low-error leakage, the unresolved labeled gradient shift, and every
untested solver/attack family. No security parameter or asymptotic hardness
claim is promoted. The finite random-code Fourier analogy is separately labeled.

## Source pins

| Source | SHA256 |
|---|---|
| nct-attack-plan | `52231e2f59e546f8129d8df2db70dcccf73273e0e47b5d2ebcae774c085ebdb0` |
| nct-attack-report | `a1451209d007dfe48986b3b3895d7acac804bc0236db42021b78bb3d6dc43e21` |
| nct-attack-ledger | `9eb451f8a3a6804c7d8e34c9b94c08f601c7a32ff9b82be4e45669a82d4ab457` |
| nct-attack-manifest | `a58d4950bbb87e5b6ec8120517de5edc34d7cccb642e9a3fc450ffb5dadb786f` |
| nct-attack-artifacts | `a75e9091e5d9f49d7a619e190e4d1dcecc8691a61e04345f076c38cf67677d30` |
| nct-attack-audit | `e345ee2545d8ec40082bd07a8dfdf2f9b93905175ec3e0adfda59a5f28c1fa7d` |
| nct-attack-audit-script | `703cce64a9dbf17b83ab99153d984d66f92d5e9d07c521504826cff17fd541e4` |
| nct-attack-core | `d69239aafc668db550681fb19c5c4025045636ccb6ccce797f6664dc64859f1d` |
| nct-attack-bounded-script | `d8f3ec8d31db48a7950c45128dfe20eecfd33dfad166d27ee60570411f940c91` |
| nct-attack-bounded-results | `5b7452491b95333eadc7c37325f6370d39296eb889432dfdd577e8d95ccd1f88` |
| nct-attack-radius3-results | `4305c7b2592ae50f2bfbff398e2c6895ecb045dd89ccb0e6c68c07524b1311d7` |
| nct-attack-quadratic-script | `8579510cf148b9d51fa9ec3fbbc51aadbeb66cf52b5fdc2969919b72d5e225d0` |
| nct-attack-quadratic-results | `23d332a3dbae615ff2bbe1fdf7acc663bcbe48b2641daaabe0001657a30b57e4` |
| nct-attack-complete-ranks | `b2b33bd47e8580b806b474b22cbd791895323a7b559cc27cb6cbc8dea816619d` |
| nct-attack-scalar-checks | `006d3e27cd4de16d9cf346ef0136b1ac977a99ff6d90ed0bd80ea2f0ad4a94af` |
| nct-attack-supervised-script | `bb4b48e98e84673835687340063f0a422ccf25e1f764fbd04b249115779413f5` |
| nct-attack-supervised-target | `702e81bf59a9d9056cde4467ae877ce4acfd4b28cc433e013e48e8a55210db5c` |
| nct-attack-supervised-control | `555cb9f55fbebc6b7d76040286c134a3352f5ac6b664d03ba2de0f6749eae21d` |
| nct-attack-statistics-report | `fd396681f15f145e79769b6558451e03098673db6a83eee5860c8e30cac67321` |
| nct-attack-statistics-manifest | `44410f0e398577728608fa2b7d78285a8c1864204d75497c0d87cb34e2e5e098` |
| nct-attack-statistics-summary | `5f987e43d0b9532a31d3ac81d33c90078e584db0c8bfd3c199c57561bb715d03` |
| nct-attack-statistics-intervals | `3a98b7fedfe20d115f937a45b5079a52b9a4bcf100a278aab3658b582d204963` |
| nct-attack-decoding-report | `4cb7af38648da590f6dae8c46443eb3a25c10f6488ff3537e64e0e79f3df50e1` |
| nct-attack-decoding-proof | `e96eb9bdf991e37642bc0c292b447d5407a04d3d32922790b0f88b907f5d7531` |
| nct-attack-decoding-manifest | `a64eab29b25496d1f60ba97b685240ab997e45f492524a111380bc4028e11542` |
| nct-attack-exact96a | `8d95400234f3fae200cc1f6f342a6c49b7482e184c35ab87ca33861f177521a6` |
| nct-attack-exact96b | `36423706d3dcb07e1143ade19443961c421be230a1c506a92c22f5d88385dd6b` |
| nct-attack-search-report | `cd831577b3f43ece06cba908dd01695a2e2e9624b559c1c1e8a607ed2fb497ce` |
| nct-attack-search-manifest | `a452263e2435919f5dd3e1b14eec93d2874e733d44336c5df4cbd431caa33cda` |
| nct-attack-search-summary | `311eac05a03d6dceeb1d8fb9131ad026639ef4b42b0a6702dddeb75f9d5c0fbf` |

## Validation and complete changed-file inventory

Final validation outputs and the entire dirty-tree inventory are appended after
reviewed discovery integration. The root artifact_manifest.json hashes the
experiment evidence; its deliberate self/parent exclusions avoid hash cycles.
No commit or push is performed in this research pass.

All checks passed: 72 records/275 pinned sources; no discovery drift;
deterministic generated views; 25 unit tests; git whitespace checks; new-record
retrieval; all 111 experiment artifact hashes and minimum-window/closed-job
manifest checks. The existing conjecture remains open. Small decisive scalar
reproduction and aggregate reconciliation passed before this map-only step.

The complete dirty-tree inventory, including the preserved earlier design
investigation, is:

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
?? experiments/20261204-noisy-code-attack-pass/artifact_manifest.json
?? experiments/20261204-noisy-code-attack-pass/audit-summary.json
?? experiments/20261204-noisy-code-attack-pass/audit_artifacts.py
?? experiments/20261204-noisy-code-attack-pass/bounded-error-radius3-results.jsonl
?? experiments/20261204-noisy-code-attack-pass/bounded-error-results.jsonl
?? experiments/20261204-noisy-code-attack-pass/bounded_error_attack.py
?? experiments/20261204-noisy-code-attack-pass/claim_ledger.md
?? experiments/20261204-noisy-code-attack-pass/coordinator-audit-results.jsonl
?? experiments/20261204-noisy-code-attack-pass/coordinator_audit.py
?? experiments/20261204-noisy-code-attack-pass/core.py
?? experiments/20261204-noisy-code-attack-pass/independent-worker-validation.jsonl
?? experiments/20261204-noisy-code-attack-pass/plan.md
?? experiments/20261204-noisy-code-attack-pass/quadratic-linear-results.jsonl
?? experiments/20261204-noisy-code-attack-pass/quadratic-target-results.jsonl
?? experiments/20261204-noisy-code-attack-pass/quadratic_constraints.py
?? experiments/20261204-noisy-code-attack-pass/report.md
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/analysis.md
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/analytic-rates.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/analytic_rates.py
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/birthday.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/birthday.py
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/bounded-large.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/bounded2.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/checkpoint.md
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/collision-calibration.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/collision_calibration.py
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/decode.py
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/exact.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/exact80.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/exact96-second.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/exact96.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/identity.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/manifest.py
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/plan.md
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/report.md
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/run_manifest.json
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/sampled.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/sampled.py
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/stream_exact.py
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/upper-bound-validation.json
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/upper_bound_validate.py
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/validate.py
?? experiments/20261204-noisy-code-attack-pass/roles/decoding/validation.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/anneal.py
?? experiments/20261204-noisy-code-attack-pass/roles/search/anneal_holdout.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/artifact_manifest.json
?? experiments/20261204-noisy-code-attack-pass/roles/search/checkpoint.md
?? experiments/20261204-noisy-code-attack-pass/roles/search/commands.md
?? experiments/20261204-noisy-code-attack-pass/roles/search/constraint_cold.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/constraint_deep.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/constraint_hot.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/constraint_long64.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/constraint_reverse_holdout.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/constraint_rounded_holdout.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/constraint_search.py
?? experiments/20261204-noisy-code-attack-pass/roles/search/constraint_shallow.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/control_check.py
?? experiments/20261204-noisy-code-attack-pass/roles/search/error_deep.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/error_deep_selected.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/error_gradient.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/error_gradient.py
?? experiments/20261204-noisy-code-attack-pass/roles/search/error_gradient_replication.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/error_holdout.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/error_identity.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/error_identity_selected.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/error_linear_selected.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/error_search.py
?? experiments/20261204-noisy-code-attack-pass/roles/search/error_search_visited_v1.py
?? experiments/20261204-noisy-code-attack-pass/roles/search/error_shallow_selected.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/greedy_deep.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/greedy_holdout.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/greedy_identity.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/greedy_linear.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/greedy_noiseless.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/greedy_shallow.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/inverse_controls.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/landscape_deep.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/landscape_identity.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/search/report.md
?? experiments/20261204-noisy-code-attack-pass/roles/search/run_manifest.json
?? experiments/20261204-noisy-code-attack-pass/roles/search/search.py
?? experiments/20261204-noisy-code-attack-pass/roles/search/summarize.py
?? experiments/20261204-noisy-code-attack-pass/roles/search/summary.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/allfeature_classifier_results.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/analysis_summary.json
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/analyze.py
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/checkpoint.md
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/classifier_placebo_results.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/conditional_suffix_analysis.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/fourier_classifier.py
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/highsample_classifier_results.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/identity_controls.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/intermediate_basis.py
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/intermediate_basis_results.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/intermediate_placebo_results.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/inverse_classifier_results.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/neighborhood_results.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/neighborhood_statistics.py
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/noiseless_controls.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/placebo_controls.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/plan.md
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/random_code_reference.json
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/raw_classifier_results.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/report.md
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/run_manifest.json
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/shallow_controls.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/simultaneous_analysis.jsonl
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/statistical_attacks.py
?? experiments/20261204-noisy-code-attack-pass/roles/statistics/target_results.jsonl
?? experiments/20261204-noisy-code-attack-pass/run_manifest.json
?? experiments/20261204-noisy-code-attack-pass/supervised-identity-results.jsonl
?? experiments/20261204-noisy-code-attack-pass/supervised-target-results.jsonl
?? experiments/20261204-noisy-code-attack-pass/supervised_attack.py
?? notes/project-map/integration-2026-12-04-noisy-circuits-fourier.md
?? notes/project-map/integration-2026-12-04-noisy-code-attacks.md
```
