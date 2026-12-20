# Adjacent pairs and conductance

December 17, 2026 in Berlin. Starting commit
`f6918c46e048339aa330fb67e978da69df5bcb6e`. Clean working tree.
[Proof](../../experiments/20261217-124821-local-cycle-cuts/proof.pdf) ·
[report](../../experiments/20261217-124821-local-cycle-cuts/report.md) ·
[claim ledger](../../experiments/20261217-124821-local-cycle-cuts/claim-ledger.md) ·
[verification](../../experiments/20261217-124821-local-cycle-cuts/run_manifest.md).

## Scope

All three new records are version 1. The source claims proofs.
The integration status is provisional pending independent review.
The audit covered the entire new Section 37. The proof and the
audit share an author. Finite checks are independent algorithms
where indicated in the ledger.

- HB-LOCAL-CYCLE-CUTS strengthens the small-length result
  HB-SPARSE-PAIR on the same pair kernel. Retain the earlier
  status and evidence. The proof does not depend on either
  the connected recurrence or a previous mixing claim.
  Check the exclusion of losing histories in (LCu.6), the path
  count and the inverse multiplicity bounds (LCu.7–8) first.
  The stack comparison of Section 27 can also use this range.
- HB-SLOT-CAPACITY bounds the ratios of stationary flows,
  including lifts with the same displayed move restrictions.
  It neither limits a display switch nor by itself proves the
  edit theorem. The latter remains separate in O-EARLY-EDIT.
- HB-PAIR-CUT-SCAN depends on S-LABEL-REMOVAL for the implementation
  of the large grid. Proposition 37.5 and the small exact
  counterexamples can be read independently of that dependency.
  Independent cycle-type arithmetic gives the counts for two
  nonthreshold examples. This search omits cuts inside a level.
- T-HEATBATH v14 retains rank six with the new audit and sharpening
  questions. No rank or historical campaign disposition changed.
  The earlier AGENTS.md mixing status predates both local ranges
  and the intermediate obstructions. Section 36 allows switching
  buffers and does not answer the literal pair question.

Compared the previously pinned bytes for HANDOFF.md and
theoretical_status.tex. Their changes add a dated note and replace
the short sufficient range in the summary, respectively. Prior
records using these sources directly are O-HUB, ALT-CRYPTO and
EXP-EARLY. There are no further descendants through the dependency
lists of those three records. The hub obstruction, old hardness
scope and historical finite experiments do not change. The old
manuscript results and documentary verdicts were checked for
interface changes only. No independent review of their proofs
is claimed.

## Verification

The five test streams contain 77 rows and matched on replay.
The CLI example and preliminary scan of 140 cases also matched.
Both distribution PDFs are identical. The full and standalone
builds have no unresolved references or overfull boxes. The
project skill validator passed after a procedural update on
stationary flow checks.

The 25 map tests and deterministic rendering pass. Retrieval
covers the three new identifiers, HB-SPARSE-PAIR and O-EARLY-EDIT.
Validation is compared to the prior output. Nine unrelated
evidence fingerprints already differed, affecting seven earlier
claims. Discovery before this update had 402 new paths and 31
changed paths. The review covers this delta only. Existing stale
pins and the historical inventory remain unchanged.

## Reviewed fingerprints

| Source | SHA-256 |
| --- | --- |
| [handoff](../../HANDOFF.md) | `784942b9598db321fa56d6391278a2da68b38be737b6181d1130f5506935d995` |
| [manuscript-status](../../papers/transposition_identity_samplers/sections/theoretical_status.tex) | `2ea6c51744d9c5e8149ff39a90a512a3cb31e5734028938e001bef85e886ad42` |
| [lcu-proof](../../papers/transposition_identity_samplers/sections/local_cycle_cuts.tex) | `cc2ecb2bfc6356b61cb2c6a213f7428055efa1e8a15097c9c8cb83b304a10ce0` |
| [lcu-report](../../experiments/20261217-124821-local-cycle-cuts/report.md) | `bc5ded416f45859ecdc0fc270834ef34a62363b3d19e5edc117dfe0dfa6cf13d` |
| [lcu-ledger](../../experiments/20261217-124821-local-cycle-cuts/claim-ledger.md) | `66cf4cabbdf937f4b0e01b8e1d79aec0fa25a44a4328735a7d67d65900a0e633` |
| [lcu-manifest](../../experiments/20261217-124821-local-cycle-cuts/run_manifest.md) | `057d5f822a47a465dbbcebe8d28fd67ee4a58c721448e2a6691ca62b0fcfdf29` |
| [lcu-replay](../../experiments/20261217-124821-local-cycle-cuts/replay.py) | `63010fa78d8bb0f4336cfc7fe86fc48f77fe26181c5c28df2c957f05e0f1de4a` |
| [lcu-local](../../experiments/20261217-124821-local-cycle-cuts/local.py) | `98ba188f62901b20e4537026564d7581efe8df242896a7433dd5481d771024e2` |
| [lcu-cuts](../../experiments/20261217-124821-local-cycle-cuts/cuts.py) | `26db65ee983f711cb87c93437d48adf2daa4978a5b094d6ddeaa8173b22cf413` |
| [lcu-test-local](../../experiments/20261217-124821-local-cycle-cuts/check_local.py) | `ef59934cfb8d233acc4841ad1d53d542702ecd7a6eaf642e516d824a13071a97` |
| [lcu-test-fold](../../experiments/20261217-124821-local-cycle-cuts/check_fold.py) | `e48a2c352080a07fef31d2d2e59753b5e5c0322c48cbc35285bd215629051695` |
| [lcu-test-cycle](../../experiments/20261217-124821-local-cycle-cuts/check_surgery.py) | `7231207045878c8bd69162f80879a116ae0e9f8d15fdfa4da062425f4458ac26` |
| [lcu-test-levels](../../experiments/20261217-124821-local-cycle-cuts/check_levels.py) | `5debd6186ca1e2ce415be0e72d70e1e29812a0b93b22d08fc850aaa3650cdf3e` |
| [lcu-test-scan](../../experiments/20261217-124821-local-cycle-cuts/cut_scan.py) | `21b17f9cfc7bd2cbda72ca60ae865253028a59b61f3682345e1ad6636f8860fe` |
| [lcu-probe](../../experiments/20261217-124821-local-cycle-cuts/probe.py) | `b54d46ddb95dbde9c4a5e498be7307ffdd0deb7f5a7136a601d1b776d003a4c3` |
| [lcu-local-data](../../experiments/20261217-124821-local-cycle-cuts/results.jsonl) | `c5cb8d94e746aa88c201e53a94a5a833dec7ec1c90fffad2d02a6b9bbfe3332a` |
| [lcu-fold-data](../../experiments/20261217-124821-local-cycle-cuts/fold.jsonl) | `3fbebd1dfec7f0f15cbce66692c341e7cd73be611cbe80d0a7b3c85ef5c3f2db` |
| [lcu-cycle-data](../../experiments/20261217-124821-local-cycle-cuts/surgery.jsonl) | `505b0c03704ee484e5ba20070edc2347dc24290ca456550de39c140c428a41ad` |
| [lcu-level-data](../../experiments/20261217-124821-local-cycle-cuts/levels.jsonl) | `ac8de4fca0ddf56ffd0a6882fd30ca46058025861cf5ccbcf30833af855f3247` |
| [lcu-scan-data](../../experiments/20261217-124821-local-cycle-cuts/scan.jsonl) | `e9429e086ad048f882dc579e9e126772930594f6bd13fe0863723b6b4edb6664` |
| [lcu-example](../../experiments/20261217-124821-local-cycle-cuts/example.jsonl) | `8d9f9d7bb3a7849e28ae6c3e963f6d03fcd1572e24749cbd6e9871d1cb8fc692` |
| [lcu-probe-data](../../experiments/20261217-124821-local-cycle-cuts/probe.jsonl) | `8794643423b96166f6d79db91d35cff38d843340cc28c46cf290c16c36308dce` |
