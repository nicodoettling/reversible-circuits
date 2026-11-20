# Loop state

Brief: `plan.md`.  Conventions: `run_manifest.md`.  Ledger: `claim-ledger.md`.

## Counters

- Firings completed: 0.  Cap: 12.
- Firing in progress: 1 (unit U1).
- Consecutive firings that did not count: 0.
- U2 firings used: 0 of 2.

## Unit queue

| Unit | State | Notes |
| --- | --- | --- |
| U1 Calibration | in progress (firing 1) | statements frozen in `u1/statements.md` |
| U2 Model: Kassabov (H1, H2) | open | at most two firings |
| U3 Comparison law | open | |
| U4 Candidate | open | |
| U5 Attack | open | |
| U6 Residual assumption (H4) | open | |
| U7 Next library: 3-bit gates on `n` wires; then comparison track `PSL_2(F_q)` | open | |
| U8 Synthesis | open | |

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

Workers (all spawned 2026-11-20, effort `max`):

| Role | Model | Directory | Agent ID | State |
| --- | --- | --- | --- | --- |
| u1-author-a | Fable 5.2 | `roles/u1-author-a/` | pending | to spawn |
| u1-author-bc | Fable 5.2 | `roles/u1-author-bc/` | pending | to spawn |
| u1-blind-referee | Opus 5.5 | `roles/u1-blind-referee/` | pending | to spawn |
| u1-exact-reference | Opus 5.5 | `roles/u1-exact-reference/` | pending | to spawn |

## On each wake-up

1. Read this file.  Check which workers have reported (`report.md` in each
   role directory, and task notifications).
2. If some are still running: integrate finished reports, run coordinator-only
   checks, do not spawn duplicates.
3. When both authors and the blind referee have reported and the blind report
   is frozen: copy the sealed pre-registration into
   `coordinator/u1-preregistration.md` and verify its hash; resume the blind
   referee with the authors' proof files for an exact-version review; compare
   the exact-reference tables with the authors' bounds; rerun the smallest
   decisive checks in `coordinator/`.
4. Update `claim-ledger.md`, this file, `results.jsonl`; commit this directory.
5. Then take U2.

## Open decisions for the user

None blocking.

## Blockers and environment notes

- Magma and CryptoMiniSat MCP servers are not connected; a `magma` CLI exists.
- The governing files `GOAL_SPEC.md`, `AGENTS.md`, `HANDOFF.md` and the brief
  are uncommitted; their hashes are in `run_manifest.md`.
