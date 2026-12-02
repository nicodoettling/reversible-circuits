# K144 Excursion Audit Runbook

User authorized preparation and launch on 29 November 2026 UTC.
[Mission](k144-excursion-audit-4h-20261129.md).

Four hours, four total gpt-6.2-astra/ultra contexts (coordinator plus three
workers), default tier. Isolated branch campaign/k144-excursion-audit-20261129.
Native G3; no token budget. Two frozen prior candidates and adaptive audit
queue; individual negative results are not completion.

Installed harness v0.4.4 is used only as the memory-capable single-attempt
backend around codex-tmux-runner v3. No manager, retries, quota guard, quota
resume or successor. Workspace-write/auto-review is needed for scoped Git
checkpoints and legitimate containment inspection, not a sandbox workaround.
128 GiB aggregate, high 96 GiB, swap 0; 16 GiB per-process bounded-job ceiling.

Manifest:
`/home/nico/projects/research_projects/reversible_circuits/.campaigns/k144-excursion-audit-20261129/campaign.json`

Monitor:

```bash
/home/nico/.local/bin/codex-campaign status --manifest /home/nico/projects/research_projects/reversible_circuits/.campaigns/k144-excursion-audit-20261129/campaign.json
```

Log:

```bash
tail -F /home/nico/projects/research_projects/reversible_circuits/.campaigns/k144-excursion-audit-20261129/attempts/000001/attempt.log
```

Stop only this allocation:

```bash
/home/nico/.local/bin/codex-campaign stop --manifest /home/nico/projects/research_projects/reversible_circuits/.campaigns/k144-excursion-audit-20261129/campaign.json
```

Source packet: campaign/k144-hardness-linear-20261129 at
9fe399aa9a10ca84731e617faaec75327538c72e. It stays unmerged and its goals and
operational state are untouched. Preparation copies exact committed Git blobs,
not an arbitrary mutable worktree. Receipt and full hashes live in the new
campaign evidence directory. Startup/model/worker/deadline verification will
be appended after launch; requested settings alone are not runtime evidence.

## Launch Receipt

- Preparation checkpoint: 61efeb114225a615e69c1a68be23c5b598247088,
  verified generation 2. Snapshot: 1,573 files, 11,796,645 bytes, each copied
  file checked against its original Git blob. Inherited whitespace warnings
  are retained in immutable evidence; new-file whitespace checks passed.
- Start: 2026-11-29 20:25:59 UTC.
- Expensive-job cutoff: 23:40:59 UTC; worker reports: 23:50:59 UTC.
- Delivery phase: 23:55:59 UTC on November 29.
- Graceful shutdown: 2026-11-30 00:24:54 UTC.
- Hard deadline: 2026-11-30 00:25:59 UTC.
- Supervisor: research-campaign-eeb4e791d12612e2e7888a73.service.
- Research service: codex-harness-1c7c7f8ec5b645dafbe0541fec266df8.service.
- Tmux: rh-1c7c7f8ec5b645dafbe0541fec266df8.
- Coordinator session: 01a228fc-68e0-77c2-8b6b-806382ce07ea.
- Sealed run SHA256:
  7d5882a90fb9e864ced9d80b8aff2dc9cb4d8aab08b53a151c8c10bc013daa72.
- Fresh coordinator runtime verifies gpt-6.2-astra, ultra reasoning and
  collaboration, workspace-write and auto_review. Explicit argv requests
  default tier and three spawned contexts; provider billing attestation is
  not available and is not inferred.
- Live kernel controls: MemoryMax 137438953472, MemoryHigh 103079215104,
  MemorySwapMax 0, RuntimeMax 14335 seconds, 60-second stop grace,
  KillMode=control-group, SendSIGKILL=yes, Restart=no.
- Host and in-service sandbox preflight passed with group-gated Bubblewrap
  0.11.1, root:codex-bwrap mode 0750 and tmux server 13311 inheriting the group.
- Native G3 objective was created at 20:26:26 UTC, with no token budget.
  It contains both frozen candidates and the strategy-level completion gate.

All three successful worker starts used explicit model/effort and no forked
turns. Fresh child turn contexts separately confirm gpt-6.2-astra and ultra:

| Role | Start UTC | Native thread |
| --- | --- | --- |
| Reference, initial blind assessment | 20:26:36 | 01a228fc-f838-7533-b412-f6771664fa34 |
| R1.AI analyst | 20:26:45 | 01a228fd-197f-7ef0-95a8-864c8143cf4a |
| V4 analyst | 20:26:54 | 01a228fd-3bc5-7e31-bf0e-798ac3de1150 |

Attach:

```bash
tmux attach -t rh-1c7c7f8ec5b645dafbe0541fec266df8
```

Main checkout additions from this launch are this runbook and its mission.
Pre-existing untracked notes preserved unchanged:

- notes/k144-hardness-linear-5h-20261129-runbook.md
- notes/k144-hardness-linear-5h-20261129.md
- notes/k144-positive-construction-5h-20261129-runbook.md
- notes/k144-positive-construction-5h-20261129.md

No primary commit, push, merge, shared-map/manuscript/skill change, or old-run
resume/rearm is part of this launch. Bounded-job smoke and research evidence
belong to the live coordinator's current campaign root.
