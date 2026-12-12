# Orbit LWE bridge runbook

[Mission](orbit-lwe-bridges-4h-20261212.md). One four-hour research attempt,
12 December 2026 UTC. Six total gpt-6.3-astra / ultra contexts including
the coordinator. Fixed public finite reversible library preferred. The goal
is a construction where hidden correlations help, not just new random coins.
The other project's P3 statement is provisional evidence, not an accepted
premise. No writes or run control in that project.

Local isolated branch: campaign/orbit-lwe-bridges-20261212 from ed29aed.
Mission checkpoint 07eaa0d82d7f4ad3d3389669fc13c7a042b5907d (verified
generation 1). Results are not merged or certified. The primary checkout
only contains this runbook and the corresponding mission as new notes.
Coordinator may commit only within the isolated artifact roots.

- Worktree: `/home/nico/projects/research_projects/reversible_circuits/.campaigns/orbit-lwe-bridges-20261212/worktree`
- Research: `experiments/20261212-orbit-lwe-bridges/` there.
- Checkpoints and handoff: `research-campaigns/orbit-lwe-bridges-20261212/` there.
- Coordinator: `01a26790-c731-7951-ac8a-99164382bae6`.
- Supervisor: `research-campaign-681dd4ed8dec814cd5f890f8.service`.
- Research service: `codex-harness-969e67e482f810a574451652c3f78c18.service`.
- Sealed attempt SHA256: `a14d721124f9791390523ae006aabb28a3c91f3ba745cd5a996b95e4dfa2a06b`.

## Monitor

```bash
/home/nico/.local/bin/codex-campaign status --manifest /home/nico/projects/research_projects/reversible_circuits/.campaigns/orbit-lwe-bridges-20261212/campaign.json
tmux attach -t rh-969e67e482f810a574451652c3f78c18
tail -F /home/nico/projects/research_projects/reversible_circuits/.campaigns/orbit-lwe-bridges-20261212/attempts/000001/attempt.log
```

Detach with Ctrl-b then d. To stop only this allocation, not to detach:

```bash
/home/nico/.local/bin/codex-campaign stop --manifest /home/nico/projects/research_projects/reversible_circuits/.campaigns/orbit-lwe-bridges-20261212/campaign.json
```

## Verified startup

- Start 00:04:30 UTC, heavy work cutoff 03:19:30, worker reports 03:29:30,
  delivery from 03:34:30, graceful shutdown 04:03:25, deadline 04:04:30.
- Installed harness v0.4.4 single-attempt memory backend with tmux runner v3,
  pinned CLI 0.177.3. No auto-restart, quota guard, manager or successor.
  Host and service sandbox tests passed; gated bubblewrap 0.11.1, group
  codex-bwrap, mode 0750. Both checked tmux server 3251171.
- Live coordinator and worker adapter in the expected control group.
  RuntimeMax 14335 seconds, 60s grace and 5s reserve. KillMode=control-group,
  SendSIGKILL=yes, Restart=no, 128 GiB max, high 96 GiB, swap disabled.
  Bounded math jobs use up to 16 GiB address space per process, not per
  agent. One reserved experiment at a time.
- Root runtime receipt: gpt-6.3-astra, ultra, workspace-write, auto_review.
  Live argv requested default service tier and five worker slots. These
  are client observations, not server billing attestation.

## Team receipt

All five fresh native spawn calls succeeded. Each worker's own turn context
confirmed gpt-6.3-astra, ultra and the isolated worktree. No separate tier
field was exposed in those contexts. The harness reported HEALTHY with
zero failures after all six contexts had started.

| UTC | Assignment | Native thread |
| --- | --- | --- |
| 00:05:26 | W5 blind reference and review | 01a26791-9dfe-7231-8f44-739873a0637b |
| 00:05:31 | W1 finite gate construction | 01a26791-b06e-7051-ad13-7b54977d228c |
| 00:05:36 | W2 direct LWE construction | 01a26791-c455-7ac3-8df7-7124d9727b5c |
| 00:05:41 | W3 two-view control | 01a26791-d90f-70a1-9495-05fa1a8ec582 |
| 00:05:46 | W4 source reduction audit | 01a26791-ec46-7bd3-9826-d7d7897ac2f5 |
