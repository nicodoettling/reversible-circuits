# Computational Sampler Candidates: Runbook

Authorized2026-11-14: fresh Astra Ultra, four total agents,90-minute whole-team
cap and final15minutes for delivery. Prompt:
[computational-sampler-candidates-90m-run.md](computational-sampler-candidates-90m-run.md).

Goal: concrete fixed-library and separately generated-library sampler recipes
or checked model-specific obstructions, with exact small-case references and
adversarial review. No assumption is grounded by restating pseudorandomness.
The old campaign remains paused; this is not a resumed longrun.

Uses the installedv0.4.4 harness solely as a single-attempt memory/time backend.
No strategic manager, automatic retry/refill resume, native goal or quota guard.
Permission profile:auto-review/workspace-write. Modelgpt-6-astra/ultra/default
tier for every context. Aggregate128GiB, high96GiB,swap0; bounded jobs<=16GiB.
No push, publication or main merge. Only coordinator checkpoint commits inside
the isolated run's authorized roots; primary dirty audit files stay untouched.

Manifest:

```text
/home/nico/projects/research_projects/reversible_circuits/.campaigns/computational-candidates-20261114/campaign.json
```

Isolated worktree:.campaigns/computational-candidates-20261114/worktree/.
Branch:campaign/computational-candidates-20261114. Source733b264;
bootstrap001efa2. The source experiment with its complete newer uncommitted
audit is copied and byte-compared under research-campaigns/
computational-candidates-20261114/intake/computational-moves/.

Scientific outputs are in that worktree:

```text
experiments/20261114-computational-sampler-candidates/
research-campaigns/computational-candidates-20261114/
```

Status:

```bash
codex-campaign status --manifest /home/nico/projects/research_projects/reversible_circuits/.campaigns/computational-candidates-20261114/campaign.json
```

Log:

```bash
tail -F /home/nico/projects/research_projects/reversible_circuits/.campaigns/computational-candidates-20261114/attempts/000001/attempt.log
```

Stop only this allocation:

```bash
codex-campaign stop --manifest /home/nico/projects/research_projects/reversible_circuits/.campaigns/computational-candidates-20261114/campaign.json
```

The current attempt's run.json/status.json/cap.json/runtime.json provide exact
service/tmux/native session IDs and deadlines. A live metadata supervisor is
not evidence of research or worker activity. The time cap applies to the model
team; its no-inference supervisor may remain awaiting review after termination.
Read actual coordinator commits and full reports before accepting results.

## Verified Launch: 2026-11-14

- Research activation19:56:34UTC (20:56:34CET).
- Wrap-up21:11:34UTC (22:11:34CET); hard deadline21:26:34UTC (22:26:34CET).
- Coordinator session01a1dba2-139e-7cb0-8bd1-b87fd10a6256.
- Tmuxrh-823369401567e94dc0843c4e1bfbd88e.
- Research servicecodex-harness-823369401567e94dc0843c4e1bfbd88e.service.
- Metadata supervisorresearch-campaign-526770c9c5665c4e3e901f88.service.
- Fresh runtime receipt verifiesgpt-6-astra/ultra, collaborationultra,
  workspace-write/auto_review and the actual current run hash.
- Default tier is explicit in the actual argv; independent provider billing
  attestation is unavailable. Four total contexts are requested/configured;
  actual worker starts and sandboxed job admission are checked separately.
- Kernel memory controls verified128GiB/96GiB/swap0; RuntimeMax5335seconds
  plus60secondstopgrace and5secondreserve inside the5400second envelope,
  KillModecontrol-group, SendSIGKILLyes, Restartno.
- Actual coordinator output and file-reading activity observed. Local MCP
  servers are disabled by the backend. The previous identity-bridge-next run
  remains STOPPED without an attempt; no old STOP was removed.

Attach for observation:

```bash
tmux attach -t rh-823369401567e94dc0843c4e1bfbd88e
```

## Worker And Sandbox Verification

The native coordinator log records successful `spawn_agent` responses for all
three workers, each explicitly requested with `gpt-6-astra` and `ultra`:

- 19:58:59 UTC: `/root/r1_fixed_candidate`.
- 19:59:07 UTC: `/root/r2_generated_candidate`.
- 19:59:15 UTC: `/root/r3_adversarial_reference`.

This verifies worker creation, not completion or mathematical correctness.
The coordinator subsequently sent messages to all three workers. The native
log is under `~/.codex/sessions/2026/11/14/`, with coordinator session ID above.

The actual-sandbox bounded-helper smoke completed at 19:57:43 UTC with exit
code 0 and `inert bounded smoke ok`. Its receipt is in the isolated worktree at
`research-campaigns/computational-candidates-20261114/evidence/bounded-smoke-v1.json`.
The inert test requested a 10-second timeout and 0.25 GiB; it is not a research
experiment or a claim that later jobs have completed.

Post-start inspection confirmed `RUNNING` / `HEALTHY`, a live research service,
verified Astra Ultra runtime, and no quota guard. Research results remain
unreviewed until the final artifacts are inspected.
