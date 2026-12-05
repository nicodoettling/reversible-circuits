# Computational local-rewrite code integration receipt

Date: 2026-12-04. Prior commit `b96b214f636af3e865bf3eb3bbf44859205d1a13`.
The two preceding uncommitted audits are preserved. User explicitly redirected
research to a natural computational assumption tied to local moves.

## Review and delta

Add ALT-PUBLIC-REWRITE-CODE, ALT-PUBLIC-REWRITE-NOISE and ALT-POINT-HISTORY-ATTACK v1.
The first and third are scoped proved statements; the decision assumption remains open.
All 18 new research artifacts were read. Both worker finite scripts were rerun;
the coordinator independently implemented the transposition bijection audit and
rederived bijection/coupling, code volume, decoder/OWF, linear benchmark, inverse
propagation and point-sweep proofs. No cryptographic attack campaign was run.

Before integration validation passed at81 records/393 sources. Freshness reported
only18 new research artifacts and the intentional HANDOFF addition. All earlier
claim objects remain unchanged. The only old source changed is HANDOFF, through
a new leading section; all previous text is preserved. Its direct ALT-CRYPTO
record remains open, with no affected accepted descendant. No manuscript or skill edit.

The coarse map status does not certify security. Exact/dyadic offset laws remain
distinct, minority/negative attacks retained, and the optional hidden-point
proposal remains unpromoted in its role report. No programme priority change
or automatic new research run is authorized by this receipt.

## Reviewed fingerprints

Previous HANDOFF hash: `40d462c5323cf41c2adeb53c27243c905dce57f15f68be0fa78452db4d4d4ebb`.
New HANDOFF hash: `c13f40cc66f0478441ef9fb82ff4c072aa10d55bf90abd9c8b89c47015d0fbc7`.

| Artifact | SHA256 |
|---|---|
| experiments/20261204-computational-local-mixing/audit-results.json | `ed7c5784f34315cd401d393a082bf0ec3ef04be500c4437ff0553d5218c9766c` |
| experiments/20261204-computational-local-mixing/audit.py | `22d8a137a417d88c5e859e1c444d31603eb9a77182b815ae4c479de7a4969161` |
| experiments/20261204-computational-local-mixing/claim-ledger.md | `3c1f1f340f58aad7239eee34c2100a43107e6d6472f293c9703509d2854c0f5e` |
| experiments/20261204-computational-local-mixing/plan.md | `4a9ed891d32f71c01746e6eae81cf4247ad39205dc3fdf4461cba5921f0639de` |
| experiments/20261204-computational-local-mixing/report.md | `e97f4b8731b4ba164964bba94ca80760b3c13007a80eadfadc19cb93b16d015a` |
| experiments/20261204-computational-local-mixing/roles/candidate/checkpoint.md | `5e9b926f7cc1564c9b2a92ab70df5ae43b3d89ef7735cc07938b2e3730ad03c9` |
| experiments/20261204-computational-local-mixing/roles/candidate/plan.md | `47fee22d41e1c92ac0cea98670bc3bcdbdd70bbd00d2ad5e5f7ed98d96564067` |
| experiments/20261204-computational-local-mixing/roles/candidate/report.md | `592687a97abd6b89c1e07902440754f8604216a3dcc81ab06c9ddc311e6302be` |
| experiments/20261204-computational-local-mixing/roles/decision/check.py | `1a7dfe8212f749e69c0d31145429e0de06edf228ba04f465854ffa34e3711735` |
| experiments/20261204-computational-local-mixing/roles/decision/checkpoint.md | `8837fdaf0004249b674ca82aa3e71eed8e27be74b60e944517c8d72126429996` |
| experiments/20261204-computational-local-mixing/roles/decision/plan.md | `0a5edd2596d367b9815b73ef242b3588ab11214ea4ad7f5e821726a849cde984` |
| experiments/20261204-computational-local-mixing/roles/decision/report.md | `406c34120970c80ab712b7e967b7841449a2e060b54e5237f514363eeafce82d` |
| experiments/20261204-computational-local-mixing/roles/decision/results.json | `5369e487a65f135aa1e4ed73a9beb3eb2623ee9bfe377c7e4f664dd8a8568662` |
| experiments/20261204-computational-local-mixing/roles/search/checkpoint.md | `5155ab602d779c20c31a9e0a35f5d84bab7cedb1c6d1ebd9aae8d5ef177c606d` |
| experiments/20261204-computational-local-mixing/roles/search/plan.md | `f3eed4038f69beac5d75a80eaac712b9d3c0de50ac27e8f3de70fae6a7c72384` |
| experiments/20261204-computational-local-mixing/roles/search/point-results.json | `dd8882404da5dad437e38e0150e9f6b1fa894c9fa130a7f78a4af96a72a47138` |
| experiments/20261204-computational-local-mixing/roles/search/point_normalize.py | `2291e0f45d2c85daf5a98e381afb981de9acfdcff520d08b412417cf1e505389` |
| experiments/20261204-computational-local-mixing/roles/search/report.md | `1884d0b67d8bbe55b6a3e913e751109ea558410ccde5a667640bdaee060d3fcd` |

## Verification

Commands and final status are appended after baseline acceptance and checks.
All four map checks passed:84 records,411 pinned sources, no discovery drift, deterministic views and25 unit tests. Git whitespace check passed. All old records and all old non-HANDOFF source objects were compared and remain unchanged. Lookup of ALT-PUBLIC-REWRITE-NOISE resolves the frozen definition. The initial validation complaint about missing source locators was corrected with exact titles or full-JSON locators before baseline acceptance. A generated import bytecode cache was removed; it is not research evidence.

Commands:

```sh
python3 -B experiments/20261204-computational-local-mixing/audit.py
python3 -B experiments/20261204-computational-local-mixing/roles/decision/check.py
python3 -B experiments/20261204-computational-local-mixing/roles/search/point_normalize.py
python3 -B notes/project-map/manage.py validate
python3 -B notes/project-map/manage.py check-freshness
python3 -B notes/project-map/manage.py render --check
python3 -B -m unittest discover -s notes/project-map -p 'test_*.py'
python3 -B notes/project-map/manage.py find --query ALT-PUBLIC-REWRITE-NOISE
git diff --check
git status --short --untracked-files=all
```

## Complete changed-file inventory

Includes64 preserved files from the preceding turns and19 new files from this turn; modified shared map/HANDOFF files overlap those earlier changes. No commit or push was performed.

```text
 M HANDOFF.md
 M PROJECT_MAP.md
 M notes/project-map/COVERAGE.md
 M notes/project-map/OBSTRUCTIONS.md
 M notes/project-map/RESULTS.md
 M notes/project-map/catalogue.json
 M notes/project-map/inventory.json
?? experiments/20261204-computational-local-mixing/audit-results.json
?? experiments/20261204-computational-local-mixing/audit.py
?? experiments/20261204-computational-local-mixing/claim-ledger.md
?? experiments/20261204-computational-local-mixing/plan.md
?? experiments/20261204-computational-local-mixing/report.md
?? experiments/20261204-computational-local-mixing/roles/candidate/checkpoint.md
?? experiments/20261204-computational-local-mixing/roles/candidate/plan.md
?? experiments/20261204-computational-local-mixing/roles/candidate/report.md
?? experiments/20261204-computational-local-mixing/roles/decision/check.py
?? experiments/20261204-computational-local-mixing/roles/decision/checkpoint.md
?? experiments/20261204-computational-local-mixing/roles/decision/plan.md
?? experiments/20261204-computational-local-mixing/roles/decision/report.md
?? experiments/20261204-computational-local-mixing/roles/decision/results.json
?? experiments/20261204-computational-local-mixing/roles/search/checkpoint.md
?? experiments/20261204-computational-local-mixing/roles/search/plan.md
?? experiments/20261204-computational-local-mixing/roles/search/point-results.json
?? experiments/20261204-computational-local-mixing/roles/search/point_normalize.py
?? experiments/20261204-computational-local-mixing/roles/search/report.md
?? experiments/20261204-local-hiding-test/artifact-manifest.json
?? experiments/20261204-local-hiding-test/audit-results.json
?? experiments/20261204-local-hiding-test/audit.py
?? experiments/20261204-local-hiding-test/canonical-raw.jsonl
?? experiments/20261204-local-hiding-test/canonical-replication-raw.jsonl
?? experiments/20261204-local-hiding-test/canonical-replication-results.json
?? experiments/20261204-local-hiding-test/canonical-results.json
?? experiments/20261204-local-hiding-test/canonical_replication.py
?? experiments/20261204-local-hiding-test/canonical_test.py
?? experiments/20261204-local-hiding-test/claim-ledger.md
?? experiments/20261204-local-hiding-test/plan.md
?? experiments/20261204-local-hiding-test/proof.md
?? experiments/20261204-local-hiding-test/report.md
?? experiments/20261204-local-hiding-test/roles/empirical/additional.py
?? experiments/20261204-local-hiding-test/roles/empirical/checkpoint.md
?? experiments/20261204-local-hiding-test/roles/empirical/confirm-results.json
?? experiments/20261204-local-hiding-test/roles/empirical/confirm-samples.jsonl.gz
?? experiments/20261204-local-hiding-test/roles/empirical/n4-results.json
?? experiments/20261204-local-hiding-test/roles/empirical/n4-samples.jsonl.gz
?? experiments/20261204-local-hiding-test/roles/empirical/pack_samples.py
?? experiments/20261204-local-hiding-test/roles/empirical/plan.md
?? experiments/20261204-local-hiding-test/roles/empirical/raw-manifest.json
?? experiments/20261204-local-hiding-test/roles/empirical/report.md
?? experiments/20261204-local-hiding-test/roles/empirical/results.json
?? experiments/20261204-local-hiding-test/roles/empirical/samples.jsonl.gz
?? experiments/20261204-local-hiding-test/roles/empirical/test_hiding.py
?? experiments/20261204-local-hiding-test/roles/invariants/certificate-results.json
?? experiments/20261204-local-hiding-test/roles/invariants/certificate.py
?? experiments/20261204-local-hiding-test/roles/invariants/checkpoint.md
?? experiments/20261204-local-hiding-test/roles/invariants/components-n2-m8.json
?? experiments/20261204-local-hiding-test/roles/invariants/components-n3-m6.json
?? experiments/20261204-local-hiding-test/roles/invariants/components.py
?? experiments/20261204-local-hiding-test/roles/invariants/frozen-results.json
?? experiments/20261204-local-hiding-test/roles/invariants/frozen.py
?? experiments/20261204-local-hiding-test/roles/invariants/invariants.py
?? experiments/20261204-local-hiding-test/roles/invariants/plan.md
?? experiments/20261204-local-hiding-test/roles/invariants/report.md
?? experiments/20261204-local-hiding-test/roles/invariants/results-n3-r5.json
?? experiments/20261204-local-hiding-test/roles/invariants/results-n4-r5.json
?? experiments/20261204-local-hiding-test/roles/theory/checkpoint.md
?? experiments/20261204-local-hiding-test/roles/theory/plan.md
?? experiments/20261204-local-hiding-test/roles/theory/report.md
?? experiments/20261204-mixing-crypto-building-blocks/check_compiler.py
?? experiments/20261204-mixing-crypto-building-blocks/claim-ledger.md
?? experiments/20261204-mixing-crypto-building-blocks/compiler-check-results.json
?? experiments/20261204-mixing-crypto-building-blocks/plan.md
?? experiments/20261204-mixing-crypto-building-blocks/report.md
?? experiments/20261204-mixing-crypto-building-blocks/roles/compiler/checkpoint.md
?? experiments/20261204-mixing-crypto-building-blocks/roles/compiler/report.md
?? experiments/20261204-mixing-crypto-building-blocks/roles/delay/checkpoint.md
?? experiments/20261204-mixing-crypto-building-blocks/roles/delay/plan.md
?? experiments/20261204-mixing-crypto-building-blocks/roles/delay/report.md
?? experiments/20261204-mixing-crypto-building-blocks/roles/watermark/checkpoint.md
?? experiments/20261204-mixing-crypto-building-blocks/roles/watermark/plan.md
?? experiments/20261204-mixing-crypto-building-blocks/roles/watermark/report.md
?? notes/project-map/integration-2026-12-04-computational-local-mixing.md
?? notes/project-map/integration-2026-12-04-local-hiding-test.md
?? notes/project-map/integration-2026-12-04-mixing-crypto-building-blocks.md
```
