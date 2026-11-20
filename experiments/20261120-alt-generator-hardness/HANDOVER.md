# Handover to a Codex agent

Written 2026-11-20 by the Claude coordinator of this run, for a Codex agent
continuing the investigation.  It points to files; the files are
authoritative.  The run was stopped by the user after unit U1.

## 0. Check these two things first

1. **The governing files are not committed.**  In the main checkout
   (`/home/nico/projects/research_projects/reversible_circuits`),
   `AGENTS.md`, `GOAL_SPEC.md` and `HANDOFF.md` are modified and
   `notes/alternative-generator-hardness-20261114.md` is untracked.  They are
   on no branch.  The run branch `research/alt-generator-hardness-20261120`
   still carries the old versions, and its `GOAL_SPEC.md` is the August
   heat-bath mixing goal, which is no longer the target.  Work in the main
   checkout, or ask the user to commit those four files first.  Verify the
   versions before reading them:

   | File | SHA-256 prefix |
   | --- | --- |
   | `AGENTS.md` | `f0e0c5cc` |
   | `GOAL_SPEC.md` | `1d20dd56` |
   | `HANDOFF.md` | `af9bc90a` |
   | `notes/alternative-generator-hardness-20261114.md` | `f0f895ae` |

   Full hashes are in `run_manifest.md`.
2. **The run is stopped.**  Do not resume it, start unit U2 or launch workers
   unless the user asks you to.  Section 4 says what the next step would be;
   it is not an authorization.

## 1. Read, in this order

1. `AGENTS.md`: research rules and the experiment, proof and hardness
   standards.
2. `GOAL_SPEC.md`: the goal (obligations H1-H4), the target contract with
   libraries F and K, parameter facts, and the open user decisions.
3. `notes/alternative-generator-hardness-20261114.md`: the user's direction.
4. In this directory: `plan.md` (the user's brief, verbatim; units U1-U8,
   fixed decisions, team, progress rule, stop conditions, guardrails),
   `run_manifest.md` (conventions the brief left open and three user
   amendments), `claim-ledger.md`, `report.md`.
5. For any U1 result you use: `u1/statements.md`, then the proof file and its
   review as listed in the ledger row.

## 2. The question

Find a gate library `S` with succinct gates, generating `S_N` or `A_N`, and
an efficient sampler of exact identity words of length `m = poly(lambda)`,
`lambda = ceil(log2 N)`, whose output is computationally indistinguishable
from the uniform law `U_S(m;id)` under a named assumption that is not a
restatement of the sampler's security.  The brief fixes three decisions: a
fixed public library (contract F) is primary; libraries generating `S_N` or
`A_N` are primary, smaller groups are a later comparison track; a regime whose
target law is statistically samplable is a control, not a result.

## 3. What U1 established

All rows below are `proved` in the ledger: written by Fable 5.2 authors,
certified in their exact versions by Opus 5.5 reviewers, with coordinator
reruns of the decisive checks.  Use the corrected forms named in the ledger.

- **Transposition control (`U1-A`, `U1-A-S`).**  For `N >= 4m^2`,
  `TV(U(N,m), D(N,m)) < (2/3) m^2/N`, sharp, where `D` is uniform on words of
  `m/2` disjoint transpositions each used twice.  `D` is samplable in time
  `poly(m, lambda)`.  So transpositions at `m = poly(lambda)` are a
  statistical control.  This confirms the user's suspicion that literal
  transpositions are unsuited to the goal, in the precise sense that their
  short identity words are almost all trivial.
- **Locality (`U1-B`).**  At length `m` only relations of length at most `m`
  matter.  If `G` is a marked quotient of an explicit group `Gamma` and no
  nontrivial kernel element has length at most `m`, the laws agree up to
  length `m`; otherwise their distance is the mass of kernel words.  Distance
  in the Cayley graph must be undirected (a directed counterexample is in the
  ledger).
- **Sampler implies finder (`U1-C`).**  Under contract F, with an efficiently
  decidable declared-trivial set `T`, a sampler that is indistinguishable from
  `U` outputs identity words outside `T` with probability at least
  `delta - (advantage) - (error)`.  So hardness of finding such words, which
  must be assumed against uniform adversaries, rules out good samplers.

`report.md` ("Coordinator's reading for the next units") turns these into a
three-way split for any library, by the mass `delta(m)` of identity words
that are nontrivial in the group the construction presents.  That split is
the coordinator's synthesis and is not separately reviewed; check it before
relying on it.

Not done or not verified: rows `U1-A-C2` (partly conjectured), `U1-B-e` and
`U1-C-e` (evidence tables not cross-checked), `U1-C-open` (unresolved).

## 4. Next step, if the user authorizes it

1. **U2, the Kassabov model (H1, H2), at most two firings.**  Follow
   `plan.md` U2.  Download arXiv `math/0503204` and `math/0505624` into
   `Literature/`; check their titles, since the user's note may list them in
   the other order.  Extract text with `mutool draw -F txt <pdf>`
   (`pdftotext` is not installed).  Pin one explicit generating set: its
   generators, inverses, symbol multiplicities, admissible `N`, theorem
   numbers, hypotheses, conventions and constants.  Decide whether every
   generator can be evaluated and inverted on a `log N`-bit point label in
   `poly(log N)` time.  Implement the smallest instance and test it.
   Literature claims stay dependencies until a reviewer has checked them
   against the PDF.
2. **U3, the comparison law.**  For the pinned library, list the relations
   of length at most `m` that the construction provides, compute exact
   return counts at small radius, and classify each length regime as
   SAMPLABLE, FACTORIZATION or OPEN (`plan.md` U3).  `delta(m)`, or a
   kernel-length bound for the presented group, is the quantity to get.
3. Then U4-U8 as in `plan.md`.

Keep using this directory and branch.  Add roles as `roles/u2-<role>/`, freeze
each unit's statements in `<unit>/statements.md` before workers start, update
`STATE.md`, the ledger and `results.jsonl`, and commit only this directory to
the run branch.

## 5. Rules that carry over

- **Guardrails** (`plan.md`): heat-bath mixing, F2 convergence, the
  transposition all-length gap and surveys are out of scope.  Do not edit
  `HANDOFF.md`, `AGENTS.md`, `GOAL_SPEC.md`, the manuscript, the project
  skill, the project map or other experiments.  Do not push, merge or resume
  any campaign.  Python standard library first; Magma only for spot checks;
  each computation under 10 minutes and 16 GiB.  Web access only to fetch a
  named source, with no project or user identifiers in requests.
- **Review rule.**  A claim becomes `proved` only after an exact-version
  review by an agent of another model family that did not author it, plus
  the coordinator's rerun of the smallest decisive check (`plan.md` TEAM;
  amendments in `run_manifest.md`).  With Codex continuing, read this
  directly: a Codex reviewer certifies Claude-authored work, and
  Codex-authored claims need a non-Codex reviewer.  Without one, record
  "proved (same-family review)", which does not count for the progress rule.
  Confirm this mapping with the user if your team setup differs.
- **Blind protocol used in U1.**  The referee saw only the frozen statements,
  froze its report with a hash before any review, and was then resumed for
  the exact-version review.  The coordinator sealed its own predictions
  outside the repository and recorded their hash first.
- **Firings and progress** (`run_manifest.md`): a firing is one complete
  cycle on a unit.  It counts only if a ledger row reaches `proved`
  (cross-reviewed), `refuted` (checked witness) or `rejected` (scoped
  reason).  Two non-counting firings in a row force a pivot.  The cap is 12;
  one is used.

## 6. Environment

- `python3` is Python 3.14.4 (`/usr/bin/python3`); 3.12 is also installed.
  Run scripts as `python3 -B`.
- Magma CLI: `/usr/local/bin/magma -b` works.  The Magma and CryptoMiniSat
  MCP servers for Claude were repaired on 2026-11-20; Codex has its own tool
  configuration.
- Host: 128 cores, about 1.5 TiB RAM.  The per-computation limit still
  applies.
- Earlier Codex campaigns in this repository ran under a bounded-job harness
  (`/home/nico/projects/harnesses/codex-research-harness-releases/`), with
  launch notes under `notes/*-runbook.md`.  Use whatever launch instructions
  the user gives.
- The Claude harness did not let subagents write files named `report.md`, so
  each U1 worker's final message is stored verbatim in
  `coordinator/handbacks/` and its `checkpoint.md` holds the same content.

## 7. Files in this directory

| Path | Content |
| --- | --- |
| `plan.md` | the user's brief, verbatim |
| `run_manifest.md` | base commit, governing-file hashes, conventions, amendments |
| `STATE.md` | state at the stop |
| `claim-ledger.md` | every claim with status, evidence and review |
| `report.md` | outcome, sampler and library tables, first missing step |
| `map-delta-proposal.md` | proposed project-map changes; not integrated |
| `results.jsonl` | coordinator check records with commands |
| `u1/statements.md` | the frozen U1 statements |
| `roles/u1-author-a/` | proof of the transposition control (`proof-a.md`), scripts, data |
| `roles/u1-author-bc/` | proofs of locality and sampler-implies-finder (`proof-b.md`, `proof-c.md`), scripts, data |
| `roles/u1-blind-referee/` | frozen blind report, review of proof A (`review-a.md`) |
| `roles/u1-exact-reference/` | exact tables E1-E5; `python3 -B make_tables.py {e1,e2,e2s,e3,e4,e5,e5ab}` |
| `roles/u1-reviewer-bc/` | partial review of proofs B and C (`review-bc.md`) |
| `coordinator/` | sealed predictions, coordinator checks with JSON, worker hand-backs |

## 8. Open user decisions

1. Commit the governing files (section 0).
2. Whether and how to continue, and whether the review mapping in section 5
   is acceptable.
3. The two open decisions in `GOAL_SPEC.md` (library contract; group
   coverage).  The brief fixed them for this run only.
4. Whether C2 with a computed non-negligible `delta(m)` counts as "a reviewed
   lemma obstructs F" under decision (1), which would admit contract K for
   that library.

## 9. Starter prompt

The user can paste this, replacing the last paragraph with the actual task.

```text
Read AGENTS.md, GOAL_SPEC.md and notes/alternative-generator-hardness-20261114.md
in the main checkout. Then read experiments/20261120-alt-generator-hardness/HANDOVER.md
and, in that directory, plan.md, run_manifest.md, claim-ledger.md and report.md.
Before anything else, verify the governing-file hashes listed in HANDOVER.md
section 0 and stop if they differ. The run branch is
research/alt-generator-hardness-20261120; the run stopped after unit U1.

Task: carry out unit U2 (the Kassabov model, obligations H1 and H2) as specified
in plan.md, with at most two firings, following the guardrails and the review
rule in HANDOVER.md section 5. Stop after U2 and report. Do not push, merge, or
edit AGENTS.md, GOAL_SPEC.md, HANDOFF.md, the project map or the manuscript.
```
