# Hardness-First K144 Linear-Length Run

User authorized preparation and launch2026-11-29UTC.
[Frozen mission](k144-hardness-linear-5h-20261129.md).

Target: SAME fixed public K144, EXACTLY m=2lambda=36s. Four total Astra6.2
Ultra contexts: coordinator, two independent construction/reduction routes,
one adversarial reviewer/reference implementer. Native G2, no token budget.
Shorter lengths and negative results never satisfy this run's completion gate.

Single five-hour memory-contained tmux allocation; final30minutes delivery.
Default tier, workspace-write/auto-review,128GiB/high96GiB/swap0,16GiB job ceiling.
No quota guard, manager, automatic retry/refill resume or successor. Installed
v0.4.4 adapter wraps codex-tmux-runner v3; no harness modifications.

Source mainHEAD748d4f7. The completed positive packet at251c5e6 is copied into
immutable intake, including earlier K144 results and full nested audit sources.
No old goal is accepted or resumed. All results retain their prior review scope.
New research remains on its isolated branch, unmerged and unpushed.

Manifest:

```text
/home/nico/projects/research_projects/reversible_circuits/.campaigns/k144-hardness-linear-20261129/campaign.json
```

Monitor:

```bash
codex-campaign status --manifest /home/nico/projects/research_projects/reversible_circuits/.campaigns/k144-hardness-linear-20261129/campaign.json
```

```bash
tail -F /home/nico/projects/research_projects/reversible_circuits/.campaigns/k144-hardness-linear-20261129/attempts/000001/attempt.log
```

Stop only this allocation:

```bash
codex-campaign stop --manifest /home/nico/projects/research_projects/reversible_circuits/.campaigns/k144-hardness-linear-20261129/campaign.json
```

Actual runtime/goal/worker startup and current cap/service controls are checked
after launch. Supervisor heartbeat alone is not model activity. Provider-side
billing/execution attestation may be unavailable; do not substitute a requested
configuration for actual native context evidence.

## Launch Receipt: 2026-11-29 UTC

- Isolated setup checkpoint14239a4ca073e4d4b643fcc9860cef0231a53fb6 verified as
  generation2. All654 intake files/8,119,744bytes copied and byte-compared;
  settings, governing-file hashes and current model catalogue passed checks.
- Started13:39:42UTC; wrap-up18:09:42UTC.
- Graceful shutdown18:38:37UTC; hard deadline18:39:42UTC.
- Supervisor`research-campaign-ba464386f0d4b2dc62d0a692.service`.
- Research service`codex-harness-0eda575a891eccb2b6141841142e156e.service`.
- Tmux`rh-0eda575a891eccb2b6141841142e156e`.
- Native coordinator`01a22788-7016-75d0-b247-81e95de10dad`.
- Sealed run SHA256`d135440d914791e12234156b18ce79cb191c08a5f7c7f1cecfeadf041d135441`.
- Fresh runtime verifies`gpt-6.2-astra`, reasoning/collaboration`ultra`,
  workspace-write/auto_review and the current run identity. Default tier and
  three-spawn ceiling are explicit argv/config requests; worker contexts and
  native goal require separate observations.
- Read-only preflight and in-service sandbox exit0 verified; kernel controls
  enforce128GiB/high96GiB/swap0. Runtime17935seconds plus60second grace and
  5second reserve fit the18000second envelope; KillMode=control-group,
  SendSIGKILL=yes, Restart=no. No model fallback or restriction change.

Attach:

```bash
tmux attach -t rh-0eda575a891eccb2b6141841142e156e
```

Only this mission and runbook were added to the main checkout. The preceding
positive run's two untracked notes were preserved. No main commit/push, merge,
map/skill update, or old-run rearm/resume is part of this launch.

### Goal And Full Team Verified

Native G2 was created13:40:07UTC, active on the coordinator thread, with no
token budget. Its actual objective explicitly contains EXACTLY m=2lambda=36s
and the fixed public alphabet, positive construction and full security argument.

Successful worker spawns, all with explicit model/effort and clean fork settings:

- `/root/r1_established_reduction`,13:40:19UTC,
  thread`01a22789-0110-7a93-bc9a-10e4e0bff3e4`.
- `/root/r2_distributional_construction`,13:40:28UTC,
  thread`01a22789-23d5-7552-b6ef-7d012d7278fb`.
- `/root/r3_redteam_reference`,13:40:38UTC,
  thread`01a22789-4ab3-7050-bae4-a714725ca1e1`.

Fresh child turn contexts independently show`gpt-6.2-astra` and`ultra` for
each worker. Post-spawn status was RUNNING/HEALTHY, root settings verified.
No scientific conclusion follows from this startup evidence.

Actual-sandbox bounded smoke j001 passed13:41:20UTC, exit0 with stdout
`containment smoke ok`,10second/0.25GiB limits. Durable receipt:
`research-campaigns/k144-hardness-linear-20261129/evidence/j001-smoke.json`
inside the isolated worktree. This inert test contains no mathematics.
