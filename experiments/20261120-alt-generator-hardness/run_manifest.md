# Run manifest: alternative-generator hardness loop

Started 2026-11-20T13:59Z (host clock UTC).  The run brief is `plan.md`, saved
verbatim from the user's `/loop` goal.  This manifest records what the brief
does not fix.

## Source state

- Base commit: `733b2649eabe9a59af5a000a614245023680a704`, the head of
  `research/computational-moves-20261113`.
- Run branch: `research/alt-generator-hardness-20261120`, created from that
  head.  Only this directory is committed on it.
- The working tree had uncommitted changes at start.  They are not part of the
  base commit and are not committed by this run.  The run operates under these
  uncommitted versions:

  | File | SHA-256 |
  | --- | --- |
  | `GOAL_SPEC.md` | `1d20dd560dca6cf6c142957e3c3dbb583e16fa085e09e0eafdddd9cb011c3ee1` |
  | `AGENTS.md` | `f0e0c5cc2029518d3fc0fe54cb0fcd05db4217a6932e1b844ed6cb96efa62293` |
  | `HANDOFF.md` | `af9bc90a92bec13eee95f06ca8a65f6b306be104a2adf0b047d5b6b340e5d0e7` |
  | `notes/alternative-generator-hardness-20261114.md` | `f0f895ae949f25877675ecf327034cdfe252ddd916d377f3eec1664047dbc124` |

  Other uncommitted paths at start: three files and the `reviews/20261114-audit/`
  directory under `experiments/20261113-computational-moves/`, and four
  runbook notes under `notes/`.  This run does not modify them.

## Target and conventions

- Target distribution: for a declared library `(S, G, phi)` and length `m`,
  the global fixed-length uniform law `U_S(m;id)` on
  `Omega_S(m;id) = { w in S^m : phi(w_1) ... phi(w_m) = id }`.
- Products act rightmost first.
- Security parameter `lambda = ceil(log_2 N)`, `N` the permutation degree.
  Costs are stated in `lambda` and `m`.
- Claim labels: `proved | conditional | empirical | conjectured | refuted |
  unresolved`.  In this run `proved` requires the cross-model review of
  `plan.md`.

## Decisions fixed by the brief

1. Contract F (fixed public library) is primary; K only after a reviewed lemma
   obstructs F for that library, labeled separately.
2. Libraries generating `S_N` or `A_N` are primary; smaller groups are a
   labeled comparison track, entered after the primary libraries have reviewed
   verdicts.
3. A statistically samplable regime is a control, not the hardness-grounded
   result.

## Coordinator conventions not fixed by the brief

- **Firing.**  One complete work cycle on one unit: take the unit, write its
  success check, run workers, integrate their reports, audit, update the
  ledger and `STATE.md`, commit.  Wake-ups that only find workers still
  running, or that integrate one of several reports, belong to the current
  firing and do not advance the count.  The cap of 12 and the progress rule
  count firings in this sense.  Reason: otherwise idle heartbeats would
  consume the cap and trigger pivots.
- **Roles.**  Each worker writes only in `roles/<unit>-<role>/`.  Statements
  under test are frozen in `<unit>/statements.md` before workers start.
- **Blind boundary.**  A proof-blind referee receives the statements file and
  the standards in `AGENTS.md`, and nothing written by authors or the
  coordinator.  It records the SHA-256 of its blind report in `freeze.sha256`
  before any exact-version review.  Coordinator predictions are sealed outside
  the repository while a blind phase runs; the seal for U1 is
  `c8ca181795d4ef2fe49babb14decb9278eb92d032d55a9bb9d3a60356e3fe3c1`
  (file `coordinator/u1-preregistration.md` after the blind phase).
- **Cross-model review.**  Fable-authored proofs are reviewed by an Opus agent
  that did not author them, and conversely.  A passing script is not a review.
- **Imported lemmas.**  A project result used in a proof is cited by file and
  statement, or reproved.  A literature result is cited by source and theorem
  number and stays a dependency until an Opus source auditor has checked it
  against the PDF.

## Amendments by the user

- **2026-11-20T16:02Z: all workers are Opus 5.5.**  The user asked to switch
  every worker to Opus.  From this point no Fable worker is spawned.  This
  overrides the TEAM paragraph of `plan.md` as follows:
  - Per unit: at most five Opus 5.5 workers, each spawned with effort `max`,
    only as many as the unit needs, no descendants.  Authors, referees, source
    auditors and reference implementers are all Opus, always different agents
    with separate contexts; the referee stays proof-blind where the brief
    requires it.
  - Cross-model rule: the coordinator (Fable 5.2) is now the only agent of the
    other model family.  A claim becomes `proved` only when (1) an Opus
    reviewer that did not author it has certified the exact version, and
    (2) the coordinator has itself read the exact version of the statement and
    its load-bearing steps and rerun the smallest decisive check.  A claim
    with step (1) only is recorded as `proved (same-family review)`, which is
    not a terminal status for the progress rule.
  - U1 is unaffected: its proofs were written by Fable authors before the
    amendment and are under Opus review.

- **Shortly after 16:02Z: coordinator model switched to Opus 5.5.**  The user
  changed the session model with `/model`.  Coordinator actions up to then
  (setup, sealed predictions, the audits in `coordinator/`, ledger rows
  `U1-A*`) were by Fable 5.2; later ones are by Opus 5.5.  The U1
  cross-family reviews are unaffected: Fable authors, Opus reviewers.
- **16:10Z: run wound down at the user's request.**  The one worker still
  running (u1-reviewer-bc) was asked to wrap up, and the loop's pending
  wake-up was cancelled.  No unit after U1 was started.

## Team configuration

- Coordinator: Claude Fable 5.2 (`claude-fable-5-2`), session effort `max`.
- Workers per unit until 2026-11-20T16:02Z: at most two Fable 5.2 and at most
  three Opus 5.5, each spawned with effort `max`, no descendants.  After the
  amendment above: Opus 5.5 only.
- Same-family agreement is correlated evidence.  Nothing here is external
  certification.

## Environment

- `python3` is `/usr/bin/python3`, Python 3.14.4.  Standard library only.
- Magma: the `magma` MCP server failed to connect in this session; a CLI
  binary exists at `/usr/local/bin/magma`.  Spot checks only.
- The `cryptominisat` MCP server failed to connect.  No SAT work is planned.
- Host: 128 cores, about 1.5 TiB RAM.  Limit per computation: 10 minutes and
  16 GiB.
- Web access: only to fetch a named source; no project or user identifiers in
  outside requests.
