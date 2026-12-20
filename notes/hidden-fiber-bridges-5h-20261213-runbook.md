# Hidden-fiber bridges: launch and monitoring

[Mission](hidden-fiber-bridges-5h-20261213.md). Started 2026-12-13 UTC.
Attempt 000002 is a separately authorized five-hour mathematical proof
review. No manager, automatic retries, quota guard or quota resumption.

The target is a fixed public library with a computational sampler for
exact identity words and no known unrestricted polynomial statistical
sampler for the same full law. A memory or streaming separation is not
enough. The primary checkout merged the Dec 13 controls in 1172f72 before
launch. The isolated worktree reads their pinned versions at 8aa18d0.

## Prepared state

- Four total gpt-6.3-astra / ultra contexts, default tier, one coordinator
  plus three workers. Auto-review for isolated checkpoints; search enabled.
- Five hours (18000 s) shared, including final 30 min. Stop new heavy work
  at +255 min, collect reports by +265 min, delivery from +270 min.
  Use the actual cap sidecar for absolute times and shutdown grace.
- Memory-aware harness v0.4.4, tmux runner v3, Codex CLI 0.177.3. 128 GiB
  aggregate; 16 GiB address-space cap per bounded math process.
- Branch campaign/hidden-fiber-bridges-20261213 from 5cc193d, isolated generation 1
  commit 181427da0bc20a7195613ccbaaaa954770f2d80f. The checkpoint contains
  MISSION.md, RECOVERY.md, CHECKPOINT.json, claims.json and tasks.json under
  research-campaigns/hidden-fiber-bridges-20261213/. The sealed mission copy, not
  later edits to the project note, is the input.
- Worktree: `/home/nico/projects/research_projects/reversible_circuits/.campaigns/hidden-fiber-bridges-20261213/worktree`.
- Reports: `experiments/20261213-hidden-fiber-bridges/` there.
- No push, merge, or changes to the primary checkout by the team.

## Proof review: attempt 000002

The original coordinator resumed on 2026-12-14 at 20:25:47 UTC from
checkpoint 08c7499 plus subsequent drafts. The pinned instruction in
`research-campaigns/hidden-fiber-bridges-20261213/operator-review-20261214.md`
in the isolated worktree limits this attempt to the S2 and S3 proofs
and existing evidence. No new experiments or reruns of interrupted jobs.
On December 15 UTC, stop major work at 00:40:47, collect reports by
00:50:47, begin delivery at 00:55:47, graceful shutdown 01:24:42,
outer deadline 01:25:47.

The existing supervisor started codex-harness-9ac9904d59c592d81d95f47a37058c54.service.
Run SHA-256: ebc99daf76bf145f2cdbad761b64d9a876e903329442663f31afd187411c3a3a.
The resumed coordinator and three new reviewers reported gpt-6.3-astra /
ultra. Default tier, auto-review, sandbox preflight and the original
time and memory limits were verified at startup.

| First review turn UTC, Dec 14 | Session (spawn order) |
|---|---|
| 20:25:49 | Coordinator 01a27178-41bf-7cc0-a355-9fbe8ee90219 |
| 20:26:10 | 01a2763b-f131-7823-a541-6ed4cf7d7529 |
| 20:26:20 | 01a2763c-182c-72d3-8ec2-6bdf0eea12ff |
| 20:26:30 | 01a2763c-3e9d-7902-a10e-3ceb97618233 |

## Original launch: attempt 000001

Attempt 000001 started 2026-12-13 at 22:13:55 UTC and ended at 22:50:12
UTC after a platform content flag. The precise trigger is unknown.
Cleanup was verified before operator review. Original records remain
in attempts/000001/.

Supervisor: research-campaign-9462e204a4bfc5eb3576f9b8.service.
Run SHA-256: 3cc52c300ca1e8a5d54abd683f1db1df5a48eb4a7d53b500081f776d24524248.
The adapter and coordinator shared codex-harness-ddbc5efef8ec3435431800d42978232f.service.
The sandbox preflight and kernel memory checks passed. RuntimeMax 17935 s
plus 60 s grace and 5 s reserve, control-group shutdown, no service restart.

All three fresh worker calls completed. Client turn records verified
gpt-6.3-astra / ultra in the isolated worktree for all four sessions.
The root requested default tier and three worker slots; the runtime
verified workspace-write with auto-review. These are launch checks, not
provider or billing receipts.

| First turn UTC, Dec 13 | Session (spawn order) |
|---|---|
| 22:13:57 | Coordinator 01a27178-41bf-7cc0-a355-9fbe8ee90219 |
| 22:14:22 | 01a27178-a45c-7713-87d1-7aebe0547c55 |
| 22:14:31 | 01a27178-c828-7883-a4f5-e800e86a2c9e |
| 22:14:41 | 01a27178-f0a3-7c91-bc08-7a64c1c480b9 |

## Observe or stop

```bash
/home/nico/.local/bin/codex-campaign status --manifest /home/nico/projects/research_projects/reversible_circuits/.campaigns/hidden-fiber-bridges-20261213/campaign.json
tail -F /home/nico/projects/research_projects/reversible_circuits/.campaigns/hidden-fiber-bridges-20261213/attempts/000002/attempt.log
```

Attach to this attempt:

```bash
tmux attach -t rh-9ac9904d59c592d81d95f47a37058c54
```

Detach with Ctrl-b then d. A tmux name is not a health check. After launch,
verify a fresh heartbeat, live Codex, cap and memory settings, actual
worker starts and model/effort. Configuration is not proof of capacity.
Check final report, claims and recovery state separately from process exit.

To stop the allocation rather than detach:

```bash
/home/nico/.local/bin/codex-campaign stop --manifest /home/nico/projects/research_projects/reversible_circuits/.campaigns/hidden-fiber-bridges-20261213/campaign.json
```
