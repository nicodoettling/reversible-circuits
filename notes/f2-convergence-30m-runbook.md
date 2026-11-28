# F2 Convergence Follow-up

Launched 2026-11-14 with six total Astra Ultra contexts: coordinator plus five
workers. Single attempt, enforced 1800-second team cap, no quota guard,
automatic retries, manager, native goal or successor. Default service tier;
workspace-write/auto-review; aggregate128GiB/high96GiB/swap0 verified.

Mission: [f2-convergence-30m-run.md](f2-convergence-30m-run.md).
Five roles: connectivity, quantitative convergence, obstructions, finite
falsification, and blind review followed by exact-version audit.

The previous completed run's full experiment and campaign roots were copied
and byte-compared into immutable intake in the new worktree. No old campaign
was resumed. Source checkpoint3dab9e5 is evidence, not proof certification.

## Timing And Identity

- Activated20:45:36UTC (21:45:36CET).
- Wrap-up21:08:36UTC (22:08:36CET).
- Graceful shutdown21:14:31UTC (22:14:31CET).
- Hard deadline21:15:36UTC (22:15:36CET).
- Coordinator01a1dbce-f894-7472-8772-6c5d3482e9a4.
- Tmuxrh-f89f6e2589594043f19c49a119215f5d.
- Research servicecodex-harness-f89f6e2589594043f19c49a119215f5d.service.
- Supervisorresearch-campaign-39997791b2d7849ae3c607f1.service.
- Sealed run SHA256471374075fd2e082f1791ff8ccf693b47c99b6c304471a1181bdca523275e56d.

Startup status was RUNNING/HEALTHY with fresh Astra Ultra runtime verification,
working sandbox preflight and kernel memory/time controls. Configured team
size is not evidence of worker creation; check actual spawn responses and role
artifacts. Provider-side billing telemetry is not independently available.

## Monitor

```bash
codex-campaign status --manifest /home/nico/projects/research_projects/reversible_circuits/.campaigns/f2-convergence-20261114/campaign.json
```

```bash
tail -F /home/nico/projects/research_projects/reversible_circuits/.campaigns/f2-convergence-20261114/attempts/000001/attempt.log
```

```bash
tmux attach -t rh-f89f6e2589594043f19c49a119215f5d
```

Stop only this allocation:

```bash
codex-campaign stop --manifest /home/nico/projects/research_projects/reversible_circuits/.campaigns/f2-convergence-20261114/campaign.json
```

Scientific outputs are in `.campaigns/f2-convergence-20261114/worktree/` under
`experiments/20261114-f2-convergence/` and
`research-campaigns/f2-convergence-20261114/`. Only coordinator may checkpoint
those roots on branch`campaign/f2-convergence-20261114`; no merge or push.
Primary audit edits and previous run artifacts remain untouched. The metadata
supervisor may stay idle awaiting review after research exits; that is not
ongoing inference. Inspect full proofs/reviews before accepting a result.

## Verified Worker Starts

Native coordinator log records successful spawn responses for all five workers:
`/root/r1_connectivity` at20:46:39UTC, `/root/r2_quantitative` at20:46:56UTC,
`/root/r3_obstructions` at20:47:12UTC, `/root/r4_finite` at20:47:26UTC and
`/root/r5_blind` at20:47:44UTC. Explicit Astra Ultra requests and six-total
configuration are recorded; creation does not certify research completion.
Post-spawn status remains RUNNING/HEALTHY with verified coordinator runtime.
