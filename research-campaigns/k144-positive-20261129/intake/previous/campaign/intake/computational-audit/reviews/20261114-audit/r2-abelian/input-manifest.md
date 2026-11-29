# R2 Input Manifest

Date: 2026-11-14. Intake/HEAD: `733b2649eabe9a59af5a000a614245023680a704`.
Role: complete abelian proof and implementation audit, no descendants.
This is a nonblind, correlated same-model review, not independent statistical
confirmation, a blind review, a fresh repair recheck, or final certification.

## Frozen Target T0

Audit the exact A1-A10 statements, including A2', A6', A7', and their prose
consequences, in `proofs/l0-abelian.md`, cross-referenced to the A* ledger
rows (there is no separate A4 row; A5 incorporates it). Parameters are integers
`n >= 0`, `M >= 1`, `m >= 0` unless the statement explicitly restricts them;
evenness is not silently supplied to statements that omit it. Empty fibers
have no uniform law. The empty alphabet `M=0` is excluded from ratios involving
`M^m` and cube transitions and is separately discussed as a boundary case.
Symbols, including duplicate and zero columns, are labeled and equally weighted.
Evaluation uses rightmost-factor-first permutation products and XOR in L0.

Targets: fixed-public-A `U_A(m;g)`; joint uniform-A/null-word law; and
joint word-first/generated-A planted law are distinct targets. All reductions
are checked with the public library supplied, including its distribution and
whether the factorizer sees B or only its syndrome. No LCS/LPN hardness
assumption is established by its name or by a finite experiment.

Resource model: explicit n-by-M binary input, m-symbol output, integer bit
operations and independent unbiased random bits. Exact rejection samplers
have expected, not bounded worst-case, cost. Seeded `random.Random` runs are
implementation smoke tests, not a source of certified exact randomness.
Python 3.12.3; standard library only; no installed packages or network access.

## Exposure

Read root AGENTS; complete mathematical-proof-audit skill, audit protocol and
probability regressions; project sampler skill and sampling/experiment
references; PROJECT_MAP, HANDOFF and GOAL_SPEC. Read complete definitions.md,
l0-abelian.md (422 lines), check_l0.py (490 lines), and c-dense.md (the latter
only as an inherited dependency, not recertified). Read complete claim-ledger.md
and all 57 WP1b records in frozen results.jsonl, including old seeds, bounds,
and degenerate tests. Read the current audit plan. No new sibling reviewer
report was read. The historical ledger exposes R1's S4 mirror-law and
exchangeability corrections; these are inherited mandatory regressions.

Coordinator's additional focus was received before new test completion:
n=1, n=2, m=0 cube bounds, augmented-parity reachability, and the claimed
sharp sample budget. It supplies no desired verdict but does reduce blindness.
No primary literature is needed for the elementary checks here; literature
hardness claims remain dependencies/unresolved rather than newly verified.

## SHA-256 At Intake

All package paths below are relative to `experiments/20261113-computational-moves/`.

| Input | SHA-256 |
| --- | --- |
| definitions.md | 6abcb4b74f0c065578508862dc3c5a1ec9ffc4dfe0c998f54bd9f4ef4850875a |
| proofs/l0-abelian.md | c9893ef3555867ead3a1f30bd237d7b5f34e4be5bc6d6e906a8ce252374f72c2 |
| proofs/c-dense.md | e10366fd88456ad7f3e7c42c5c13882f5e9eb4586a2fd8a2ae61556a07aa5f6d |
| scripts/check_l0.py | 7a4804a6d6c1896171678a5159d906d9e1254616496f23533814336b68a8c7a7 |
| results.jsonl | cdee2ab4a9023be9009f897e777281d6de961099eeadd8a647a2093562d47888 |
| claim-ledger.md | b9b059bc06c96544ac7cbc87ae0926626a921f73bf9d3d6fd2ced2ad45b78f3f |
| reviews/20261114-audit/plan.md | c356389885702b1884f5a45c52a44a3f7284b77385b8647ec5326206ab680beb |

| Instructions / background | SHA-256 |
| --- | --- |
| /AGENTS.md (repository root) | f3bc0c4f29f570578c03e9d239c9e88e236cef41074ff764481c4fd034afa88d |
| /HANDOFF.md (repository root) | 196b93147dbbb788d76f0be0d65dd81376a49edbf4ae71798f057c540eefada2 |
| /GOAL_SPEC.md (repository root) | 1525b2ddfee0eb4a07dcfbd8106717a137fdeb972cfb099ecaee156c6d399653 |
| /PROJECT_MAP.md (repository root) | 94e9406b3edd6b2d804d3c3186561d427569282d34c7a814a41535d5a1dd4c87 |
| project sampler SKILL.md | 893372219d7641e133e4bef7615d62b0d0d1d449157f2ca6cfcb54df76b9c153 |
| project sampling-problem.md | 2a0e03083d02e56f54e642308c32b2f19da9fe803b16389adb4700fb1cb67a03 |
| project experiments.md | e075cf6c3417927473d6f48e1be23176c4f81f9490d3f08cec4caa266902f647 |
| mathematical-proof-audit/SKILL.md | 9350ffeb5aebe0b126710786586f94ef5d990be35b8b9defc8004136dae40318 |
| mathematical-proof-audit/references/audit-protocol.md | 2d076ba631c340d71f6259757c6207dbe230872810e9bad3188b215f46d095f4 |
| mathematical-proof-audit/references/probability-regressions.md | ad7eecf93ed02e5b2957243a9bbb2cac8e8eeeb991971f4d77d0818cd04a4fa4 |

The project references are under `.codex/skills/reversible-circuit-sampler/`;
the mathematical skill is under `/home/nico/.codex/skills/`.
`git diff 733b264 --` the six frozen package inputs was empty before testing.
Initial `git status --short` showed only the shared untracked audit directory.

## Commands

Read-only intake commands: `cat`, `sed -n`, `rg`, `rg --files`, `wc -l`,
`sha256sum`, `git rev-parse HEAD`, `git diff 733b264 -- <frozen inputs>`,
`git status --short`, and `python3 --version`. Exact reproduction commands
for the checks are recorded in report.md and in generated regression metadata.
All manual artifacts are created with apply_patch. Only this R2 directory is
written; frozen results.jsonl is never appended.
