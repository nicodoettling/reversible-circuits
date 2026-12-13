# Quadratic LWE bridges: launch and monitoring

[Mission](quadratic-lwe-bridges-5h-20261213.md). One five-hour team allocation.
GQ asks for L = Theta(n^2) with n = ceil(log2 N) for the actual domain.
Prior inputs: campaign/orbit-lwe-bridges-20261212 at dea2475, via git show.
No prior run or goal resumed. Results are not merged or certified by launch.

- New branch campaign/quadratic-lwe-bridges-20261213 from 5cc193d, mission
  snapshot 4b5cb79bf83783255d84557a24dc89490fa559d1 (verified generation 1).
- Worktree: `/home/nico/projects/research_projects/reversible_circuits/.campaigns/quadratic-lwe-bridges-20261213/worktree`.
- Research: `experiments/20261213-quadratic-lwe-bridges/` there.
- Handoff: `research-campaigns/quadratic-lwe-bridges-20261213/RECOVERY.md` there.
- Supervisor: `research-campaign-0de4111efa5f0a2948d36c89.service`.
- Capped service: `codex-harness-573aea82b25314c274e01dc9a08c0fd4.service`.
- Sealed attempt SHA256: 826d9a4b4cea0341272b3d86e3bfa34b8e7ff6d8335ce9177c521df0399acbf4.

## Monitor

```bash
/home/nico/.local/bin/codex-campaign status --manifest /home/nico/projects/research_projects/reversible_circuits/.campaigns/quadratic-lwe-bridges-20261213/campaign.json
tmux attach -t rh-573aea82b25314c274e01dc9a08c0fd4
tail -F /home/nico/projects/research_projects/reversible_circuits/.campaigns/quadratic-lwe-bridges-20261213/attempts/000001/attempt.log
```

Detach with Ctrl-b then d. To stop this allocation, not just detach:

```bash
/home/nico/.local/bin/codex-campaign stop --manifest /home/nico/projects/research_projects/reversible_circuits/.campaigns/quadratic-lwe-bridges-20261213/campaign.json
```

## Verified startup

Start 2026-12-13 20:31:03 UTC. On December 14 UTC stop new heavy work
00:46:03, collect final reports 00:56:03, begin delivery 01:01:03,
graceful cutoff 01:29:58, outer deadline 01:31:03. No automatic retry,
quota guard, manager or successor. No push, merge or shared-file edits by
the background team. Isolated coordinator checkpoints only.

Native GQ created at 20:31:27 UTC on the new coordinator thread without
token budget. All three native spawn calls succeeded with no forked turns.
Each fresh session verified gpt-6.3-astra and ultra in this worktree.
Root argv requests three worker slots, default tier and auto-review.
Runtime verifies workspace-write and auto_review. These are client records,
not individual provider tier or billing receipts.

| Started Dec 13 UTC | Role | Session |
| --- | --- | --- |
| 20:31:04 | Coordinator, C1 LWE and resource bounds | 01a2711a-1440-7223-a331-8aba61c3844d |
| 20:31:47 | W1 long C1 bridge law | 01a2711a-b91f-71d3-9958-1debc6639764 |
| 20:31:57 | W2 signed rotations | 01a2711a-e1d2-7b43-bda1-2d18467aa008 |
| 20:32:18 | W3 independent reference and review | 01a2711b-31c5-7073-993d-89e1ada8c1cd |

Installed harness v0.4.4 single-attempt memory backend, tmux runner v3,
CLI 0.177.3. Service and host sandbox preflight and inert check S0 passed.
Coordinator and adapter share the verified cgroup. RuntimeMax 17935 seconds,
60s grace and 5s reserve; KillMode control-group, SendSIGKILL yes, Restart no.
128 GiB max, high 96 GiB and swap disabled. One bounded math job at a time,
up to 16 GiB address space per process, not per-agent RSS.
