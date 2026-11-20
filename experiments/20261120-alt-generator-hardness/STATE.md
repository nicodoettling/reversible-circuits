# Loop state

Brief: `plan.md`.  Conventions and amendments: `run_manifest.md`.  Ledger:
`claim-ledger.md`.  Outcome: `report.md`.  Continuation: `HANDOVER.md`.

## Run status: stopped

Wound down at the user's request on 2026-11-20 at 16:10Z, after unit U1.  The
last worker reported at 16:17Z.  No worker is running and no wake-up is
scheduled.  Units U2-U8 were not started.  Resuming needs the user's go-ahead.

## Counters

- Firings completed: 1 (U1).  Cap: 12.
- Firing 1 counts under the progress rule: rows `U1-A`, `U1-A-Q`, `U1-A-S`,
  `U1-A-C1`, `U1-B`, `U1-C` reached `proved` (cross-reviewed), and `U1-B-x`
  reached `refuted` with a checked witness.
- Consecutive firings that did not count: 0.
- U2 firings used: 0 of 2.

## Unit queue

| Unit | State | Notes |
| --- | --- | --- |
| U1 Calibration | done | all three statements proved after corrections; see ledger |
| U2 Model: Kassabov (H1, H2) | not started | at most two firings |
| U3 Comparison law | not started | |
| U4 Candidate | not started | |
| U5 Attack | not started | |
| U6 Residual assumption (H4) | not started | |
| U7 Next library: 3-bit gates on `n` wires; then comparison track `PSL_2(F_q)` | not started | |
| U8 Synthesis | partial | `report.md` and `map-delta-proposal.md` cover U1 only |

## Firing 1: U1

Success check, written before workers started:

1. U1-A: a theorem with explicit constants and stated range covering all
   `m <= N^(1/4)`, a complete proof, an exact sampler for `D(N,m)` with its
   bit cost, and exact rational TV tables that satisfy the bound at every
   tabulated `(N,m)` in range.  The regression counts `|Omega(3,4)| = 27`,
   `|Omega(4,4)| = 120`, `|Omega(4,6)| = 3936` reproduce in two independent
   implementations.
2. U1-B and U1-C: precise statements with hypotheses, proofs, and the exact
   checks E4, E5.  Any statement false as written is reported with a checked
   witness and a repaired form.
3. The blind referee's frozen report agrees with the authors on truth values,
   or each disagreement is resolved by a checked computation.
4. Opus review of the authors' exact versions, and coordinator rerun of the
   smallest decisive checks against the sealed pre-registration.

Result: items 1-4 met.  The review of proofs B and C was cut short by the
wind-down; its unverified items are evidence tables only (ledger rows
`U1-B-e`, `U1-C-e`).

Workers (all at effort `max`; all finished):

| Role | Model | Directory | Agent ID | Outcome |
| --- | --- | --- | --- | --- |
| u1-author-a | Fable 5.2 | `roles/u1-author-a/` | `aa5eb279eefc5784a` | `proof-a.md` (SHA-256 `742bf08e...0a4340`), certified |
| u1-author-bc | Fable 5.2 | `roles/u1-author-bc/` | `a14c2fa8917251a2a` | `proof-b.md` (`b3a9f6a8...69cbf7`), `proof-c.md` (`1247409e...0f3f76`), certified with corrections |
| u1-blind-referee | Opus 5.5 | `roles/u1-blind-referee/` | `ad1b89288e4c0a01e` | `blind-report.md` frozen (`88bbf28d...5577`); `review-a.md` (`ce74f66e...7776`) |
| u1-exact-reference | Opus 5.5 | `roles/u1-exact-reference/` | `ae0012e73081c01a8` | exact tables E1-E5 |
| u1-reviewer-bc | Opus 5.5 | `roles/u1-reviewer-bc/` | `a72caaa32d549a595` | `review-bc.md` (`74a78d6d...30aff`), partial |

The final message of every worker is stored verbatim in
`coordinator/handbacks/`.

## Coordinator notes

- The Claude harness refuses to let a subagent write a file named `report.md`
  ("return findings as text").  Each worker's final message is therefore its
  report; `checkpoint.md` in each role directory holds the same content.
  Future briefs should name the final write-up differently, for example
  `findings.md`.
- The coordinator was Fable 5.2 until shortly after 16:02Z and Opus 5.5 after
  (user's `/model` switch).  See `run_manifest.md`.

## Open decisions for the user

1. Whether, when and with which team to continue (see `HANDOVER.md`).
2. Commit the governing files: `GOAL_SPEC.md`, `AGENTS.md` and `HANDOFF.md`
   are modified and `notes/alternative-generator-hardness-20261114.md` is
   untracked in the main checkout.  The run branch still carries the old
   versions, including the August heat-bath `GOAL_SPEC.md`.  Hashes of the
   versions this run used are in `run_manifest.md`.

## Environment notes

- The Magma and CryptoMiniSat MCP servers (pipx environments) failed because
  their interpreter link resolved to Python 3.14 instead of 3.12.  Repaired on
  2026-11-20 at 14:40Z at the user's request by repointing
  `<env>/bin/python3` to `/usr/bin/python3.12` (undo:
  `ln -sfn /usr/bin/python3 <env>/bin/python3`); both answer an MCP
  `initialize` request.  The Magma CLI `/usr/local/bin/magma -b` works.
