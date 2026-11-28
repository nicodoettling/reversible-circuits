# Alternative-Generator Hardness: Prepared Five-Hour Run

Prepared2026-11-28UTC; **launched after explicit user approval**. See verified
launch details below; preparation sections retain the pre-launch record.
Mission: [five-hour brief](alternative-generator-hardness-5h-20261128.md).

Four total contexts (coordinator plus three workers), `gpt-6.2-astra`, `ultra`,
default tier. The local model catalogue fetched2026-11-28 explicitly lists
this model and effort. This is metadata, not an inference/startup test.

User confirmed fixed public S_N/A_N as primary for this run. The completed
November20 U1 calibration at65affe4 is mandatory intake, not a task to repeat.
The run starts at U2/H1-H2 and proceeds to short-law/construction/hardness work.

## Early Completion

An early success requires a reviewed growing-parameter construction with a
non-circular security reduction, or a new quantitative obstruction covering a
predeclared broad construction class plus analysis of a class-escaping route.
Model specifications, one failed padding recipe and finite diagnostics alone
do not qualify. A five-hour timeout leaves the native goal unresolved.

## Prepared Backend

Uses the installed resilient harness solely as a single-attempt adapter around
codex-tmux-runner v3, to retain128GiB aggregate memory containment and bounded
jobs. It is not an ongoing recovery campaign. No manager, retries/refill resume,
quota guard or successor research. Model execution remains in tmux under the
five-hour service cap; final30minutes are delivery. Native goal is created by
the coordinator only after launch; no native goal is created during setup.

Manifest:

```text
/home/nico/projects/research_projects/reversible_circuits/.campaigns/alt-hardness-5h-20261128/campaign.json
```

After separate launch approval:

```bash
codex-campaign start --manifest /home/nico/projects/research_projects/reversible_circuits/.campaigns/alt-hardness-5h-20261128/campaign.json
```

Then verify immediately:

```bash
codex-campaign status --manifest /home/nico/projects/research_projects/reversible_circuits/.campaigns/alt-hardness-5h-20261128/campaign.json
```

After attempt000001 exists, its log is:

```bash
tail -F /home/nico/projects/research_projects/reversible_circuits/.campaigns/alt-hardness-5h-20261128/attempts/000001/attempt.log
```

Read actual run.json/runtime.json/cap.json for current service/tmux/session
identity and UTC deadlines. Do not infer inference activity from supervisor
heartbeat alone. Verify model/effort, actual three worker spawns and native
goal creation before claiming the full requested startup succeeded. If any
runtime control differs, do not silently downgrade or restart with old defaults.

Only stop this allocation:

```bash
codex-campaign stop --manifest /home/nico/projects/research_projects/reversible_circuits/.campaigns/alt-hardness-5h-20261128/campaign.json
```

Research is in this campaign's separate `worktree/`, under the two output roots
named in the brief. Existing primary dirty files and all old allocations remain
unchanged. New results stay unmerged and unpushed until separately requested.

## Preparation Verification

- SourceHEAD65affe4317e348c8d82ee4f1d0d7627e6ce85748 includes the completed U1
  run; setup checkpoint72ff6e626d0b10815459607c0e87a0bd163f15c9 saves the new
  mission, experiment scaffold,492 intake files and preparation receipts.
- Checkpoint generation2 was independently verified by the installed harness.
  This is an isolated setup commit, not a primary checkout commit or proof.
- Current CLI0.172.0, exact path recorded in campaign.json. Local model
  catalogue lists `gpt-6.2-astra` with `ultra`; no model inference has run.
- Read-only backend preflight passed: requested CLI controls, installed helper
  hashes, group-gated Bubblewrap and existing tmux groups, sandbox no-op,
  user-systemd support and host memory controller. In-service kernel controls,
  fresh runtime metadata, workers, native goal and bounded sandbox smoke still
  need actual launch verification. Published harness test results are inherited;
  its entire test suite was not rerun during this preparation.
- Campaign settings checked:18000second cap,1800second delivery reserve,
  four contexts, auto-review, default tier,128GiB/16GiB job ceiling, no quota,
  auto_restart=false and auto_resume_quota=false. No manager enabled.
- The four current governing files match their November20 handover hashes.
  They are copied into the worktree as frozen UNCOMMITTED overlays and also
  saved in committed intake. Never stage/edit/revert these overlays; their
  known dirty state is not new research or a failed checkpoint. The new run
  therefore starts with an explicitly documented dirty governance baseline.
- No research service, attempt, worker or native goal has been created.
  No old campaign was rearmed. An unrelated host campaign was left untouched.

## Primary Checkout Accounting

Only these two new files were written in the primary checkout by this setup:

```text
notes/alternative-generator-hardness-5h-20261128.md
notes/alternative-generator-hardness-5h-20261128-runbook.md
```

Pre-existing modified/untracked paths were preserved, without staging or edits:

```text
AGENTS.md
GOAL_SPEC.md
HANDOFF.md
experiments/20261113-computational-moves/STATE.md
experiments/20261113-computational-moves/claim-ledger.md
experiments/20261113-computational-moves/report.md
experiments/20261113-computational-moves/reviews/20261114-audit/
notes/alternative-generator-hardness-20261114.md
notes/computational-sampler-candidates-90m-run.md
notes/computational-sampler-candidates-90m-runbook.md
notes/f2-convergence-30m-run.md
notes/f2-convergence-30m-runbook.md
```

All new isolated artifacts can be inventoried with
`git diff --name-only 65affe4..72ff6e6` in the prepared worktree. Runtime
configuration remains Git-excluded under `.campaigns/`, not research evidence.

## Verified Launch: 2026-11-28 UTC

- Started16:06:27UTC; wrap-up20:36:27UTC.
- Graceful shutdown21:05:22UTC; hard deadline21:06:27UTC.
- Supervisor`research-campaign-1f3271f85f0232efda0545c7.service`.
- Research service`codex-harness-48b028a7ea9d4329eff2e256113513fb.service`.
- Tmux`rh-48b028a7ea9d4329eff2e256113513fb`.
- Native coordinator`01a222e8-70c7-7c10-a64b-483b6c8600f4`.
- Sealed run SHA256`d4c6d10c7044ea9bfa690bd36d18868e0c990d4c6e7a0c13c4827f3ad0fc19e1`.
- Fresh runtime verifies`gpt-6.2-astra`, effort and collaboration`ultra`,
  workspace-write and auto_review, bound to this current run.
- Actual argv requests default tier and at most three spawned workers. Root
  metadata/argv are client-side evidence, not provider billing attestation.
- Service kernel controls verified128GiB/high96GiB/swap0, runtime17935seconds
  plus60seconds grace and5seconds reserve inside the18000second envelope;
  KillMode=control-group, SendSIGKILL=yes, Restart=no. Sandbox preflight exit0.
- Native `create_goal` succeeded at16:06:56UTC with the frozen G0 objective,
  status active, no token budget. The goal is tied to the coordinator thread.
- Coordinator model output and source-reading activity observed. A bounded
  sandbox smoke command completed successfully; its durable receipt and actual
  worker creation are checked separately, not inferred from configured slots.

Attach for observation:

```bash
tmux attach -t rh-48b028a7ea9d4329eff2e256113513fb
```

The setup checkpoint remains72ff6e6 until a new coordinator research checkpoint.
No primary commit, push, merge, old-run resume or configuration change occurred
at launch. This runbook is the only primary file edited during launch.

### Observed Workers And Smoke

Successful native spawn responses: `/root/r1_model` at16:07:22UTC, thread
`01a222e9-42cf-7872-9b9c-81e49d0f31cd`, and `/root/r2_construction`
at16:07:28UTC, thread`01a222e9-5d9f-7932-b723-c099b2fd9e1d`. Both child
turn contexts explicitly verify`gpt-6.2-astra` and`ultra`, inherited from root.
The third worker was not yet observed at launch inspection; the brief schedules
proof-blind review after the concrete model is released. Four total is the
authorized/configured ceiling, not a claim that all slots were already active.

The current sealed bounded helper ran`/usr/bin/true` inside the actual tool
sandbox at16:07:11UTC with timeout10seconds and memory0.25GiB. Native tool
output records exit0 in0.2seconds; no mathematics was done. A separate durable
receipt had not yet been published at inspection. The native root log is
`~/.codex/sessions/2026/11/28/rollout-2026-11-28T16-06-28-01a222e8-70c7-7c10-a64b-483b6c8600f4.jsonl`.
