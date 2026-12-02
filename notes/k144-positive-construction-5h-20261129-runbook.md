# K144 Positive Construction: Runbook

Authorized2026-11-29UTC; preparation and launch tracked below.
[Mission](k144-positive-construction-5h-20261129.md).

Settings: four total research contexts (coordinator plus three workers),
`gpt-6.2-astra`, `ultra`, default tier; workspace-write/auto-review; five-hour
team cap, final30minutes delivery;128GiB/high96GiB/swap0; bounded jobs<=16GiB.
No quota guard, manager, retry/refill resume or automatic successor. Native G1
is created by the coordinator after launch, no token budget. Negative results
are NONTERMINAL; there is no previous criterion-B early exit in this mission.

Primary target is the fixed public K144 library and uniform literal bridges
at an explicit growing m=poly(log N). Only a fully reviewed positive sampler
and non-circular security argument, or a stronger unconditional solution of
that exact target, permits scientific early success. Genuine operational
blockers and hard stops remain distinct and override this research schedule.

The stopped November28 run at0148aee is copied into immutable intake; the new
run does not accept its goal, resume its session or alter its history. Existing
main-checkout HEAD748d4f7 already contains the governing documents and November
audit. New results remain on a separate campaign branch, not merged or pushed.

Manifest:

```text
/home/nico/projects/research_projects/reversible_circuits/.campaigns/k144-positive-20261129/campaign.json
```

Monitor:

```bash
codex-campaign status --manifest /home/nico/projects/research_projects/reversible_circuits/.campaigns/k144-positive-20261129/campaign.json
```

```bash
tail -F /home/nico/projects/research_projects/reversible_circuits/.campaigns/k144-positive-20261129/attempts/000001/attempt.log
```

Stop only this allocation:

```bash
codex-campaign stop --manifest /home/nico/projects/research_projects/reversible_circuits/.campaigns/k144-positive-20261129/campaign.json
```

This reuses the installed v0.4.4 harness as a single-attempt memory/bounded-job
adapter around codex-tmux-runner v3, not a persistent multi-attempt campaign.
Inspect actual run/cap/runtime files for current identity, deadlines and model.
Supervisor heartbeat alone is not research activity. Native goal creation,
worker starts and actual-sandbox smoke require separate startup evidence.

## Launch Receipt: 2026-11-29 UTC

- Source main checkout748d4f7; isolated setup checkpoint1269d47cee9d32bfbba447c8879a735b0f77126c,
  verified as generation2. Intake575 files/7,596,798bytes was copied and
  byte-compared; settings and current governing files matched preparation checks.
- Read-only backend preflight passed with CLI0.172.0 and installed v0.4.4
  adapter; this does not replace actual model/worker/experiment checks.
- Started11:28:27UTC; wrap-up15:58:27UTC.
- Graceful shutdown16:27:22UTC; hard deadline16:28:27UTC.
- Supervisor`research-campaign-31c095e60060ac0603c35f5c.service`.
- Research service`codex-harness-e529770ee2174ab6a8704909c4fffebf.service`.
- Tmux`rh-e529770ee2174ab6a8704909c4fffebf`.
- Native coordinator`01a22710-458b-7c03-bfb3-6b123ef8bfc3`.
- Sealed run SHA256`77ea21902fbf53f47a51feb7d84ec155bc8df996fdac6a8a85d3824bc7e768e2`.
- Fresh runtime verifies`gpt-6.2-astra`, reasoning/collaboration`ultra`,
  workspace-write and auto_review. Default tier is explicit in actual argv;
  provider-side execution/billing attestation is unavailable.
- Kernel memory controls verified128GiB/high96GiB/swap0. Runtime17935seconds,
  grace60seconds and reserve5seconds fit the18000second envelope. Verified
  KillMode=control-group, SendSIGKILL=yes, Restart=no; sandbox preflight exit0.
- Four contexts are configured; actual workers and native G1 must be checked
  separately. Coordinator model output and initial file-reading work observed.

Attach:

```bash
tmux attach -t rh-e529770ee2174ab6a8704909c4fffebf
```

Only the new mission and this runbook were added in the main checkout. No
primary commit/push, old-run resume, map update or model fallback occurred.

### Native Goal And Worker Verification

Native G1 creation succeeded11:28:49UTC, active on the coordinator thread with
no token budget. Its objective requires the positive construction and reviewed
security argument; no negative-result completion branch was introduced.

All three native spawn calls succeeded:

- `/root/r3_independent`,11:29:03UTC,
  thread`01a22710-d058-7b42-9704-2c4bb7c73afb`.
- `/root/r1_construction`,11:29:12UTC,
  thread`01a22710-f38b-7680-8cd7-003344d4481a`.
- `/root/r2_adversarial`,11:29:19UTC,
  thread`01a22711-106d-72a1-8be5-358ef33ee8b2`.

Each child's fresh turn context explicitly verifies`gpt-6.2-astra` and`ultra`.
This verifies requested four-context startup, not scientific completion or
provider-side execution. The current bounded helper's actual-sandbox smoke
passed11:30:08UTC with timeout10seconds/memory0.25GiB, exit0 and stdout
`bounded-smoke-ok`. It was an inert job, not a mathematical experiment.
Post-spawn host status was RUNNING/HEALTHY with fresh root runtime metadata.
