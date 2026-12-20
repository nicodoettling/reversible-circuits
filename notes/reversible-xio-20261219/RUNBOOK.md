# Reversible xiO runs: launch records

## Team B follow-up: pairing-free, 19 December 2026 UTC

[Scientific mandate](PAIRING-FREE.md). New run, not a resume. The target is
comparison B for all short reversible circuits, without pairing-based
dependencies. Early success requires a complete construction, two nonauthor
reviews of the integrated proof and coordinator acceptance. No automatic
retries. This is a maximum duration, not a guaranteed minimum.

| Start | Begin wrap-up | Graceful shutdown | Outer deadline |
| --- | --- | --- | --- |
| 15:02:29 | 19:32:29 | 20:01:24 | 20:02:29 |

Branch `campaign/xio-pairing-free-20261219`, base `1172f72`.
Service `codex-harness-974b464e765b3868a8818c0cece8a28a.service`.
Local results: `/home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-pairing-free-20261219/worktree/experiments/20261219-xio-pairing-free/`.
Sibling `inputs/prior/` snapshots the Team B round 2 experiment. All 15
manifest checks passed before launch; this verifies the copy, not the proof.
No automatic integration into the primary checkout.

Startup checks: native goal text and four session contexts verified,
`gpt-6.3-astra`, `ultra`, workspace-write, approval never. Default tier
requested. Kernel limits confirmed: 128 GiB max, 96 GiB high, no swap.
Initial coordinator, then workers in launch order:

- `01a28ed3-6b2e-7fc1-b106-02510fdc218e`
- `01a28ed3-cf9e-7503-af57-afa810cf0726`
- `01a28ed3-f68e-7d03-ab9a-a1f3eb9964d3`
- `01a28ed4-1e3d-7d12-bbc7-e121d8842c16`

Run separately from the main checkout. Ctrl-C leaves the tail; Ctrl-b d
detaches tmux. The attempt's `cap.json` holds exact UTC timestamps.

```bash
/usr/bin/python3 -B /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/attempt_adapter.py status --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-pairing-free-20261219/attempts/000001/run.json --tail 0
tail -f .campaigns/xio-pairing-free-20261219/attempts/000001/attempt.log
tmux attach-session -t rh-974b464e765b3868a8818c0cece8a28a
```

## Round 2: 19 December 2026 UTC

Both first-round services ended normally. These are new five-hour goals,
not resumes. Their native goals require an end-to-end general solution
reviewed by at least two nonauthors for early scientific completion.
Partial results lead to further work and reassessment every 30 minutes.
If unresolved, wrap up as time-limited, not solved. Safety and operational
stops always apply. No automatic retries or extensions. The runtime
cap is enforced; the scientific continuation rule is an instruction,
not an enforced minimum or a guarantee of five hours of activity.

| Team | Start | Begin wrap-up | Graceful shutdown | Outer deadline |
| --- | --- | --- | --- | --- |
| A | 12:55:09 | 17:25:09 | 17:54:04 | 17:55:09 |
| B | 12:55:25 | 17:25:25 | 17:54:20 | 17:55:25 |

Both worktrees started on separate branches from `1172f72`. Each
worktree's sibling `inputs/prior/` contains a copy of its own team's
first-round results, not a dependency on live peer work. The exact
round-two instructions are in the sibling `mission.md`. These local
files and the uncommitted outputs are outside the primary Git history.
No autonomous commits, push or merge. Each service runs with 128 GiB
memory and swap off. Capped status and memory checks passed at startup.
The two native goal texts and all eight session startup records were
verified: gpt-6.3-astra, ultra effort, workspace-write, approval never.
Default tier requested. Times are truncated; `cap.json` is authoritative.

Use each command separately; Ctrl-C leaves the tail, Ctrl-b d detaches
tmux. Session IDs below are the initial coordinator and three workers
in launch order.

### Round 2: Team A

Branch `campaign/xio-a-round2-20261219`. Service `codex-harness-81e98e7a1e526eb731400a39989df7d2.service`.
Output: `/home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-a-round2-20261219/worktree/experiments/20261219-xio-A-round2/`.

```bash
/usr/bin/python3 -B /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/attempt_adapter.py status --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-a-round2-20261219/attempts/000001/run.json --tail 0
tail -F /home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-a-round2-20261219/worktree/experiments/20261219-xio-A-round2/progress.md
tmux attach-session -t rh-81e98e7a1e526eb731400a39989df7d2
```

- Coordinator: `01a28e5e-d631-71a3-8c3d-5c68052ded22`
- Worker 1: `01a28e5f-37a0-7d42-9cfe-5692ab4f1350`
- Worker 2: `01a28e5f-63b1-7bc3-b16a-04ed5411d2ab`
- Worker 3: `01a28e5f-8ed0-7a91-8656-3b5b80d2ef2c`

### Round 2: Team B

Branch `campaign/xio-b-round2-20261219`. Service `codex-harness-8808eb5611f05cad4f908bca64f21101.service`.
Output: `/home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-b-round2-20261219/worktree/experiments/20261219-xio-B-round2/`.

```bash
/usr/bin/python3 -B /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/attempt_adapter.py status --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-b-round2-20261219/attempts/000001/run.json --tail 0
tail -F /home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-b-round2-20261219/worktree/experiments/20261219-xio-B-round2/progress.md
tmux attach-session -t rh-8808eb5611f05cad4f908bca64f21101
```

- Coordinator: `01a28e5f-157b-7f30-8d28-ce36ae509208`
- Worker 1: `01a28e5f-7bd1-77e1-b3d0-4b7e4c44858e`
- Worker 2: `01a28e5f-a797-7e00-978b-9dc03b11a864`
- Worker 3: `01a28e5f-d156-7731-8338-b0dc2cca7e2d`

## Round 1: original launch record

[Research contract](README.md). Launched on 19 December 2026 UTC, one
attempt per team. This records startup, not current process health or
acceptance of any result. Times below are truncated to seconds; the
absolute timestamps in each attempt's `cap.json` govern.

| Team | Start | Begin wrap-up | Graceful shutdown | Outer deadline |
| --- | --- | --- | --- | --- |
| A | 12:15:55 | 16:45:55 | 17:14:50 | 17:15:55 |
| B | 12:16:11 | 16:46:11 | 17:15:06 | 17:16:11 |

Both worktrees started at `1172f728be6dc00b0588a6f7540a22a2a9962d60`.
Each has a sibling `inputs/` snapshot of the current goal, handoff,
companion sources and relevant brief, and a frozen `mission.md`. These
inputs and the attempt logs are private local files, not tracked artifacts.
The coordinator and workers write results only in their team's experiment
directory. No automatic commits, merge, push or publication. Preserve those
worktrees, including untracked files, until the results have been integrated.

Run the commands below separately. Use Ctrl-C to leave a log tail, or
Ctrl-b then d to detach tmux without stopping research. The status command
uses the installed memory adapter around the v3 capped tmux runner, not a
persistent campaign supervisor. See `attempt.log` for CLI events and
`status.json` for the latest heartbeat. Team exchange is limited to
released, reviewed notes after the first independent drafts.

## Team A: endpoint bridges

[Brief](A-bridges.md). Branch `campaign/xio-a-20261219`.
Local worktree: `/home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-a-20261219/worktree`.
Research artifacts: `experiments/20261219-xio-A/` in that worktree.
Service: `codex-harness-d4e3cc900fd31277cc1fb161746bb904.service`. Runtime files are alongside
`/home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-a-20261219/attempts/000001/run.json`.

```bash
/usr/bin/python3 -B /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/attempt_adapter.py status --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-a-20261219/attempts/000001/run.json --tail 0
tail -F /home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-a-20261219/worktree/experiments/20261219-xio-A/progress.md
tmux attach-session -t rh-d4e3cc900fd31277cc1fb161746bb904
```

| Context | Session |
| --- | --- |
| Coordinator | `01a28e3a-ec89-78a2-85ba-71517546593b` |
| A1 | `01a28e3b-7438-7a51-a29b-f942fbb148e7` |
| A2 | `01a28e3b-a87b-7871-9046-8a8c39d1c4a4` |
| A3 | `01a28e3b-d65b-7e31-9646-2ae13ad294c8` |

## Team B: direct reversible xiO

[Brief](B-compiler.md). Branch `campaign/xio-b-20261219`.
Local worktree: `/home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-b-20261219/worktree`.
Research artifacts: `experiments/20261219-xio-B/` in that worktree.
Service: `codex-harness-37826cce31294b82e29ac38fa5730233.service`. Runtime files are alongside
`/home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-b-20261219/attempts/000001/run.json`.

```bash
/usr/bin/python3 -B /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/attempt_adapter.py status --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-b-20261219/attempts/000001/run.json --tail 0
tail -F /home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-b-20261219/worktree/experiments/20261219-xio-B/progress.md
tmux attach-session -t rh-37826cce31294b82e29ac38fa5730233
```

| Context | Session |
| --- | --- |
| Coordinator | `01a28e3b-2a1a-7861-854a-5a4c0cbef5d2` |
| B1 | `01a28e3b-c741-7c71-94d1-8c66323d5bae` |
| B2 | `01a28e3b-fbcd-7802-bee0-59ef700b6032` |
| B3 | `01a28e3c-2f7d-78e2-8c13-f9992acfda46` |

## Startup verification

Both capped status checks returned HEALTHY with live services, fresh
heartbeats and populated cgroups. Each coordinator created a native goal,
without a token budget, and confirmed three running nonforked workers.
All eight client turn records show `gpt-6.3-astra`, `ultra`,
workspace-write and approval policy never. The launch command pins the
default tier; that is not provider billing telemetry.

Codex CLI 0.177.3, harness v0.4.4 single-attempt backend, capped tmux v3.
No manager, recovery loop, quota guard, automatic restart or resumption.
Each service has an enforced 128 GiB maximum, 96 GiB high threshold, no
swap, RuntimeMax 17935 seconds, 60 seconds of shutdown grace, 5 seconds
of scheduling reserve, control-group shutdown and no restart. Coordinators
are instructed to serialize small checks and limit their address space to
16 GiB or less per job. This is not a separate memory allocation per agent.
