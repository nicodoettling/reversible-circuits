# Computational hiding in Section 53

19 December 2026, Europe/Berlin. Starting revision
`f6918c46e048339aa330fb67e978da69df5bcb6e`. This is a manuscript
integration with a finite replay. Independent mathematical review is pending.

[Main paper, page 197](../../papers/transposition_identity_samplers/main.pdf#page=197)
· [Section source](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex)
· [Claim ledger and tests](../../experiments/20261219-092532-b-padding-lift/report.md)

## Sources and branch check

The live remote listed six heads. The November computational-moves work
is present in the history of `research/alt-generator-hardness-20261120`
and the four campaign branches. It is absent from the checked-out main
branch. The local tracking ref for the research branch ended at
`ed29aed`. Its live tip was one commit later at `5cc193d`, a research
mission and launch record. That commit was available locally. No branch
was merged, checked out or pushed. The other local branch, worktree list,
stashes, reflogs and locally unreferenced commits identified no additional
unpublished work by Nico on this question. A private checkout on another
computer is outside this search.

Read the definitions, relevant proofs and corrected verdicts of the
November study at revision
[`748d4f7`](https://github.com/nicodoettling/reversible-circuits/tree/748d4f77d28ea9659b2ed50a3ebe0d913e6c216d/experiments/20261113-computational-moves).
Section 53.1 uses Lemma H, Proposition C2 and the corrected equal-product
pair law. Uniform pairing weights products by the square of the fiber
size. Resampling from an iid start weights them by the fiber size.
The audit's four-point discrepancy of 2/15 is retained. The historical
handoff predates the November reconciliation. Neither the reconciliation
nor the later alternative-generator calibration proves B. The November
abelian studies and the other campaigns are outside this integration.

| Reviewed object | SHA-256 |
|---|---|
| November definitions | `6abcb4b74f0c065578508862dc3c5a1ec9ffc4dfe0c998f54bd9f4ef4850875a` |
| November proofs/c-dense.md | `e10366fd88456ad7f3e7c42c5c13882f5e9eb4586a2fd8a2ae61556a07aa5f6d` |
| November reconciliation v1 | `f2546888be98420ac88ed9b3b2814a2413bb16904ea5a5033c6aec5842c5434b` |
| Section 53 | `9168750529493c9f3415dacf74d60796e28781aa99a09faf59b642840f962bda` |
| December 19 report and claim ledger | `26bb4386b452878d2f55e2b9682cce23fcad3a1b025fb06f7a20627c3a583f5c` |
| Bibliography | `1c34dc91d72a429631ddc3c85d170ac065aaab37b58ae5b8b610c7ba48870b4f` |

## Disposition

- ALT-STATIONARY-B v1 remains open. The reduction and prediction comparison are algebraic. The public stationary path bound follows by exposing one indexed step, simulating its two sides by reversibility and averaging the lazy coin.
- ALT-TOFFOLI-IO v1 is conditional on B and the author argument for the Boolean paths. The actual statement allows polynomially increasing the wire count after fixing the inserted length. A general negligible bound does not suffice.
- ALT-GUARDED-SWAPS v1 is provisional. The integrated argument includes the earlier temporary rules, the guarded coding, logical moves, finite-time simulation and the uniform-orbit midpoint obstruction. Finite tests verify semantic identities and selected local operations. The full derivation was not generated.
- T-ALTERNATIVES v4 retains rank 7 with the three new records. The older fault model, statistical overlap result and original sampler targets keep their status and stop conditions. No campaign was launched. The earlier agenda in GOAL_SPEC remains about the transposition mixing question.
- The bibliography was compared with the pinned file at `2d2f9d3`. All previous entries remain. Eight additions before this integration and the two new entries are bibliographic material. The new references identify the November source and [Shmueli and Zhandry, Definition 38](https://opencryptology.org/2025/486/versions/20250716T143701Z.pdf#page=54). Their definition motivates the prefix analogy. No security reduction from a permutable PRP is claimed. No older logical descendant depends on the bibliography as a proof.

## Verification and coverage

Both Python streams from the December 19 experiment reproduced byte for
byte with Python 3.14.4. The main and compatibility PDFs are identical.
All new labels, citations and linked local evidence were checked. The
older problem formulation has a loose line in its typesetting. The map
inventory stays frozen. The opening comparison showed 634 new paths and
31 changed paths. Of nine pre-existing evidence mismatches, the reviewed
bibliography is reconciled. The eight other mismatches affect the same
seven claims. Unrelated material remains pending.

## Files for this integration

The opening checkout had 249 entries, listed in the [previous study's
inventory](../../experiments/20261219-092532-b-padding-lift/changed-files.md).
No experiment, handoff, skill or branch contents were edited.

- Paper source and navigation in `papers/transposition_identity_samplers/` include `README.md`, `main.tex`, `sections/introduction.tex`, `sections/stationary_rewrites.tex` (new), `sections/next_steps.tex` and `sections/references.tex`.
- Paper outputs in that directory are `main.pdf` and `identity_transposition_samplers.pdf`.
- Research navigation includes `PROJECT_MAP.md`, `notes/project-map/catalogue.json`, `notes/project-map/RESULTS.md`, `notes/project-map/TARGETS.md`, `notes/project-map/COVERAGE.md` and this new `notes/project-map/integration-2026-12-19-stationary-rewrites.md`.
