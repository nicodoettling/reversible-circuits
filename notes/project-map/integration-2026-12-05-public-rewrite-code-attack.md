# Public noisy local-rewrite code hardness audit integration

Date: 2026-12-05. Prior commit `b96b214f636af3e865bf3eb3bbf44859205d1a13`.
The 83 pre-existing changed/untracked files were preserved. The user explicitly
requested hardness testing of the newly proposed computational assumption.

## Review and delta

Add ALT-PUBLIC-REWRITE-ATTACK v1. Its acceptance covers finite attacks and scoped
elementary proofs, not an asymptotic refutation or positive security theorem.
All earlier claim objects and non-HANDOFF source objects remain unchanged.
HANDOFF receives one new leading section; all earlier text is preserved. Its
direct ALT-CRYPTO record remains open, with no affected accepted descendant.
No manuscript or skill changed. No programme priority change or follow-on run
is authorized by this receipt.

Before integration validation passed at 84 records/411 sources. Freshness found
only the new experiment directory. After review, discovery baseline is accepted
for the artifacts listed below and the explicit HANDOFF addition.

All role reports and implementations were read. Root rederived odd-count null
and bounded-difference proofs, the semantic zero-return argument and decoder
defect identity. Saved raw samples/relations were inspected programmatically:
128,768 scalar endpoint evaluations,191,856 local relation checks, 608 decoder
semantic checks. Twelve confirmation examples and two longer-T programs were
replayed; replay shares the encoder backend. Full stochastic generation was
not independently reimplemented. Exact null recurrence was independently
written and exhaustively checked on 6,681 words; zero-input laws were checked
with a separate full-state recurrence. Whole-program and fiber limitations
are retained explicitly in the report.

Negative findings retained: inconclusive NOT/CNOT parity tests, failure of
monotone inverse-palindrome repair, absence of any growing planted bound, and
finite/full-table scope of the successful decoder. n=6 cutoff 22 is the trained
test; 24 is an earlier diagnostic. Larger-T experiments remain separate variants.
No source-level disagreement requires an unresolved map adjudication.

## Reviewed fingerprints

Previous HANDOFF hash: `c13f40cc66f0478441ef9fb82ff4c072aa10d55bf90abd9c8b89c47015d0fbc7`.
New HANDOFF hash: `3d25451fe9dd2489cf7a62b9982bb76b258d7ada37f934c113e7f696270cea80`.

| Artifact | SHA256 |
|---|---|
| experiments/20261205-public-rewrite-code-attack/audit-results.json | `ec4cce0effe21a28fe844f5543df1ce2df17064dc0faff4c4fe96e25324c5d5a` |
| experiments/20261205-public-rewrite-code-attack/audit.py | `d521d80105e0d71ba2aa1e6b475a3865be6e6f86cf29d4db14648ed962a5e510` |
| experiments/20261205-public-rewrite-code-attack/claim-ledger.md | `1c44e47d782313d0dae19f139abbeea630bca58fd5067d6047a055e433037b80` |
| experiments/20261205-public-rewrite-code-attack/null-results.json | `89a7a7475efcfc596d4870e55652a0cbeb3105866a23d95f909ea01e2e66c345` |
| experiments/20261205-public-rewrite-code-attack/null_statistics.py | `c8b4eb465dd3f85b2c28c72f3c4b24fad79b8ccc9a29c41987474fa164ace3aa` |
| experiments/20261205-public-rewrite-code-attack/plan.md | `1642c051b286840eea1cae47c1753fb69fced8f2645b576a594432541532255f` |
| experiments/20261205-public-rewrite-code-attack/replay-results.json | `ee0cc8e32655c495dc9699a36b86438b3635b31d46929e15e7f6837dc729b62b` |
| experiments/20261205-public-rewrite-code-attack/replay.py | `ee3660c2112777be666c81cd9e304cf9f98e7828f536db04e82888f83e12f4e1` |
| experiments/20261205-public-rewrite-code-attack/report.md | `32ba2676ca68b13cd7c678f74baa03529e265e1b51b714f037239655de3c9d47` |
| experiments/20261205-public-rewrite-code-attack/roles/decoder/attack.py | `bc03a37f7440ba64107dd303b96e5d185f776bb4c7c259190692b62165c5231c` |
| experiments/20261205-public-rewrite-code-attack/roles/decoder/audit-results.json | `1a8d851ae02e7bb6a4c94eee9c3aa496e63cd390de9832edd87736d7bd31facd` |
| experiments/20261205-public-rewrite-code-attack/roles/decoder/audit.py | `863e33eeb894180aba04db5ac295e0b935072ec42c60ffc5f2b8c935b22159a2` |
| experiments/20261205-public-rewrite-code-attack/roles/decoder/checkpoint.md | `83ea437608578296fbad401d767532ca0d346f2dd0308c5cf85d1ef231477986` |
| experiments/20261205-public-rewrite-code-attack/roles/decoder/plan.md | `58cff2fae5ec57c373a0ce3935e0150ebee9fea8b7c24167f7c7d2a498beab11` |
| experiments/20261205-public-rewrite-code-attack/roles/decoder/report.md | `249c89f8425f6dad367fd2502d90743f3af7f139dfb8d8e4b9a802aa9ef016b2` |
| experiments/20261205-public-rewrite-code-attack/roles/decoder/results-n4.jsonl | `e9abe8257b78db49f1a881c052035ccb06cb1910876878ba80033c1c0bd8e9b0` |
| experiments/20261205-public-rewrite-code-attack/roles/decoder/results-n5-heldout.jsonl | `ec4d30bdb59427f9df1bdba388af228b76af9462fc17830ffadf9f95a18e7e5d` |
| experiments/20261205-public-rewrite-code-attack/roles/decoder/results-n5.jsonl | `3d3e670ba9b6cf399ec250ee6bf360f6ccec6a47b54a3a03cbf5521938fa1dfe` |
| experiments/20261205-public-rewrite-code-attack/roles/decoder/runtime-probe-results.jsonl | `aacd4feac551e7b6067837e9278634476e00fe152f9d715279e80e353b51ccf1` |
| experiments/20261205-public-rewrite-code-attack/roles/decoder/runtime-probe-summary.json | `50dc6cdbb0a812daa7f760ceec450d2d186a510f034f742af930933ef8739817` |
| experiments/20261205-public-rewrite-code-attack/roles/decoder/runtime-probe.md | `316c7f702fa5f0f950e65023fbe92500e75590a952e44a5223df5cc2ef5c6ccf` |
| experiments/20261205-public-rewrite-code-attack/roles/decoder/runtime_probe.py | `9978cc717f91bc10c44a7040a6de26d64ee2a19b3a7ae8c9fd1dac1e692ccd05` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/attack.py | `8c7ea192a3481ef5f129729f0989b272d0d7ba8c319e9c715b322c39ce5dc034` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/checkpoint.md | `5b116de6f1eaff03483767c7167e52f2c11c56b08fcee63cfc356c030a85b397` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/confirm-n4-models.json | `9eed6f83786948f9cb7479167b43086d41b96bd49f41eedd0e7c32c447335211` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/confirm-n4-summary.json | `a1f8c722a1625ea09b99b20f40872b4e555ced65fd6cc99eab8ccbc61df1cf9e` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/confirm-n4.jsonl | `73399a14a5923291db52a41980c2da50eb95983ff44c51a65206dac6cd382ec2` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/confirm-n5-models.json | `c19816fe4bf3816d55ccce32e4ceb9072673bbf1d42f88a31a2a77bfd449f454` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/confirm-n5-summary.json | `a651827e1f859e10822910eac75e6d95f0855b914309aa174ce431af9a6e1bc7` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/confirm-n5.jsonl | `a4cb8e1230844150d335a87a707726bc251a190809391bddc1107cdec5216e58` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/confirm-n6-models.json | `4ab0e04c44cbe18134707e376a1ccdd0816c329b75111c9091a3c280e2d9c000` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/confirm-n6-summary.json | `5ef6c95d9e5be9b20d367a5b13db8ec73c720b953e1e1e2142d4e55442c112c6` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/confirm-n6.jsonl | `9c3866468b7942ae410db72f81e84390714168659b22118aa4a75d91b0ed504a` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/diagnose.py | `5e72e6431d1c62e03c25e2633ee39cbda8cdfbf501f89fd7328b9e07022b8d10` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/diagnostic-summary.json | `c2024cfd5ae31c600d3649a2cc79e252208d6059714684464467b55cd9ee203e` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/diagnostics-n4.jsonl | `953cefe6442033065f6674a3701a1c754f080bd95139973dd3d80216d1c2ff9d` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/diagnostics-n5.jsonl | `c8e3c598cc1800b2522f72147739b83c76e28e2ebbf52414f0e26674716fa7a8` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/diagnostics-n6.jsonl | `9abbb785f37770c00809a33f8d68d7eb3a6ad87bc702457312189241865a9f17` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/main-n4-models.json | `9eed6f83786948f9cb7479167b43086d41b96bd49f41eedd0e7c32c447335211` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/main-n4-summary.json | `9ab509c5621188cb538994a97c6988eae75ec426e4e2c86b8f8b7b30441d8e59` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/main-n4.jsonl | `fe7042a45031f457dc532de52e556e2b216d5133999664a42c5a9001d92ca003` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/main-n5-models.json | `c19816fe4bf3816d55ccce32e4ceb9072673bbf1d42f88a31a2a77bfd449f454` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/main-n5-summary.json | `f6148e0ea5d288268671a0b0282ad22491ccc11e08afbd1c5ebdd9b98960c867` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/main-n5.jsonl | `7dcf29e6aa1e77eab7db17dfa6d141ec0850d4c9dc88be7b21ecc3b3e1b6b4cf` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/pilot-n6-models.json | `4ab0e04c44cbe18134707e376a1ccdd0816c329b75111c9091a3c280e2d9c000` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/pilot-n6-summary.json | `c66ef9315e23b14915513f44d01ca7554d3723536e61faeb708cf2f27f987dee` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/pilot-n6.jsonl | `96017d8ec2b522e25edbf34471282297d7db82d33ba6aedc16274d950b2bcbb2` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/plan.md | `536f36a0368bc08d7b8208ceb076e7d555fd594f8d3322989c9b308404d6d8db` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/report.md | `9663e1d5474f99939ea6aac412a0c1056cc91b4696574c8baeaebe3cfdb8171b` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/summarize.py | `0b29e49f741a7ab24b5edd1bdc17415c3830f04c196559ada171d48898f406ad` |
| experiments/20261205-public-rewrite-code-attack/roles/empirical/validation.json | `4476efb322cbb4dd9bb0286c487cd7060daf6e93178dfba5a5dff7cf2752252a` |
| experiments/20261205-public-rewrite-code-attack/roles/theory/checkpoint.md | `2645f56d81b14f5b9bdf5636f6b16ad7c4b5b11d101110252d1aa142fab1bd38` |
| experiments/20261205-public-rewrite-code-attack/roles/theory/null-odd-count.json | `3494d65ba20f399ffd5d3ae8e92aa284cef8b4a2cbb1447388ee6ed39255cb2e` |
| experiments/20261205-public-rewrite-code-attack/roles/theory/null_odd_count.py | `d8888fb1d3da92b9b51b2783643d673cfd073864a2a86511f365dd4ee10093e1` |
| experiments/20261205-public-rewrite-code-attack/roles/theory/plan.md | `6ee4f45473159c7d4d358b4d5e5203990b677afdfe75bae3df9135c00c664020` |
| experiments/20261205-public-rewrite-code-attack/roles/theory/report.md | `7c9eed7b5cb6e3b60dbea582f12e5ac6b04f0cf2ba0e79938d767511ea009571` |

## Verification

Final commands, checks and complete changed-file inventory appended after integration.

All four map checks passed: 85 records, 467 pinned sources, no discovery drift,
deterministic views, and 25 unit tests. Git whitespace check passed. Lookup of
the new attack record resolves the exact evidence and scoped limits. Earlier
records and all non-HANDOFF source objects were compared and remain unchanged.
Generated decoder and imported-core bytecode caches were removed; they were not research evidence.

Commands:

```sh
python3 -B experiments/20261205-public-rewrite-code-attack/audit.py
python3 -B experiments/20261205-public-rewrite-code-attack/null_statistics.py
python3 -B experiments/20261205-public-rewrite-code-attack/replay.py
python3 -B experiments/20261205-public-rewrite-code-attack/roles/decoder/audit.py
python3 -B notes/project-map/manage.py validate
python3 -B notes/project-map/manage.py check-freshness
python3 -B notes/project-map/manage.py render --check
python3 -B -m unittest discover -s notes/project-map -p 'test_*.py'
python3 -B notes/project-map/manage.py find --query ALT-PUBLIC-REWRITE-ATTACK
git diff --check
git status --short --untracked-files=all
```

## Complete changed-file inventory

Includes 83 files already changed before this turn and 57 new files from this
turn (56 scientific artifacts plus this receipt). HANDOFF and shared map views
were already modified and received the new integration. No commit or push was
performed. All prior uncommitted research was preserved.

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
?? experiments/20261205-public-rewrite-code-attack/audit-results.json
?? experiments/20261205-public-rewrite-code-attack/audit.py
?? experiments/20261205-public-rewrite-code-attack/claim-ledger.md
?? experiments/20261205-public-rewrite-code-attack/null-results.json
?? experiments/20261205-public-rewrite-code-attack/null_statistics.py
?? experiments/20261205-public-rewrite-code-attack/plan.md
?? experiments/20261205-public-rewrite-code-attack/replay-results.json
?? experiments/20261205-public-rewrite-code-attack/replay.py
?? experiments/20261205-public-rewrite-code-attack/report.md
?? experiments/20261205-public-rewrite-code-attack/roles/decoder/attack.py
?? experiments/20261205-public-rewrite-code-attack/roles/decoder/audit-results.json
?? experiments/20261205-public-rewrite-code-attack/roles/decoder/audit.py
?? experiments/20261205-public-rewrite-code-attack/roles/decoder/checkpoint.md
?? experiments/20261205-public-rewrite-code-attack/roles/decoder/plan.md
?? experiments/20261205-public-rewrite-code-attack/roles/decoder/report.md
?? experiments/20261205-public-rewrite-code-attack/roles/decoder/results-n4.jsonl
?? experiments/20261205-public-rewrite-code-attack/roles/decoder/results-n5-heldout.jsonl
?? experiments/20261205-public-rewrite-code-attack/roles/decoder/results-n5.jsonl
?? experiments/20261205-public-rewrite-code-attack/roles/decoder/runtime-probe-results.jsonl
?? experiments/20261205-public-rewrite-code-attack/roles/decoder/runtime-probe-summary.json
?? experiments/20261205-public-rewrite-code-attack/roles/decoder/runtime-probe.md
?? experiments/20261205-public-rewrite-code-attack/roles/decoder/runtime_probe.py
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/attack.py
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/checkpoint.md
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/confirm-n4-models.json
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/confirm-n4-summary.json
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/confirm-n4.jsonl
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/confirm-n5-models.json
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/confirm-n5-summary.json
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/confirm-n5.jsonl
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/confirm-n6-models.json
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/confirm-n6-summary.json
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/confirm-n6.jsonl
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/diagnose.py
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/diagnostic-summary.json
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/diagnostics-n4.jsonl
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/diagnostics-n5.jsonl
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/diagnostics-n6.jsonl
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/main-n4-models.json
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/main-n4-summary.json
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/main-n4.jsonl
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/main-n5-models.json
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/main-n5-summary.json
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/main-n5.jsonl
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/pilot-n6-models.json
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/pilot-n6-summary.json
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/pilot-n6.jsonl
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/plan.md
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/report.md
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/summarize.py
?? experiments/20261205-public-rewrite-code-attack/roles/empirical/validation.json
?? experiments/20261205-public-rewrite-code-attack/roles/theory/checkpoint.md
?? experiments/20261205-public-rewrite-code-attack/roles/theory/null-odd-count.json
?? experiments/20261205-public-rewrite-code-attack/roles/theory/null_odd_count.py
?? experiments/20261205-public-rewrite-code-attack/roles/theory/plan.md
?? experiments/20261205-public-rewrite-code-attack/roles/theory/report.md
?? notes/project-map/integration-2026-12-04-computational-local-mixing.md
?? notes/project-map/integration-2026-12-04-local-hiding-test.md
?? notes/project-map/integration-2026-12-04-mixing-crypto-building-blocks.md
?? notes/project-map/integration-2026-12-05-public-rewrite-code-attack.md
```

## Push preparation

The staged whitespace check detected one extra EOF blank line in the theory
report. Only that blank line was removed; mathematical text and all claim
objects are unchanged. The reviewed source fingerprint and discovery baseline
were refreshed for this formatting-only edit before committing. The inventory
above records the pre-staging state of the same 140 paths.
