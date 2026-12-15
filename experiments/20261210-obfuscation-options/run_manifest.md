# Run manifest

- Date: 2026-12-10 (Europe/Berlin).
- Start commit: 4e17869e6d1be3dcad2eec4a6f9e53e19f75491b.
- Initial `git status --short`: clean.
- Authorization: current user request to explore computational assumptions
  for function-preserving, locally verifiable circuit hiding.
- Configuration: coordinator and three role workers; inherited model settings.
- No package installation, commits, pushes, or external messages authorized.
- Planned work: source inspection, scoped primary-literature verification,
  analytic audit, and a repository research report. No Monte Carlo run.
- Environment/tool commands and validation are recorded in the final report.

## Actual review and execution

- User clarified the target as full-circuit iO during the investigation.
- All three role workers reported no executable tools. Their analytical replies
  were saved by the coordinator, with no claim of independent file/web checks.
  Missing halfway delivery is explicitly recorded in each checkpoint artifact.
- The coordinator performed repository inspection, primary web-source checks,
  proof reconstruction and deterministic computation. The attack role also
  reviewed the root/hybrid/macro proposals in a follow-up.
- Python: 3.12.3. Dependencies: standard library only. Random seeds: not
  applicable; every new computational check is deterministic exhaustive work.
- Exact check command:
  `python3 -B experiments/20261210-obfuscation-options/check.py > experiments/20261210-obfuscation-options/results.jsonl`.
- All exact assertions passed. The raw metadata pins the script SHA256.
- `git diff --check` passes. A separate local-link/trailing-whitespace check
  includes the new untracked text artifacts.
- Map `render --check` passes and all 25 map unit tests pass.
- Map `validate` fails on 13 pre-existing manuscript evidence fingerprints;
  `check-freshness` reports 28 pre-existing changed manuscript/build artifacts
  plus the new exploration files. The initial Git tree was clean, so the
  pre-existing discrepancies are against the map baseline, not this turn's edits.
- No manuscript, HANDOFF, map baseline, sampler, project skill, commit or push
  was changed. Research promotion remains pending; no source hashes were
  refreshed to conceal the existing drift.
- Complete raw verification receipts: `validation.json`.
- Every changed file: `changed_files.txt` (all new files in this directory).
