# Mixing-frontier run manifest

- Start: 2026-12-14 13:31:02 UTC / 14:31:02 Europe/Berlin.
- Starting commit: `4e17869e6d1be3dcad2eec4a6f9e53e19f75491b`.
- Budget: one hour without a substantial improvement; factor N interpreted as substantial. No token budget requested.
- Target and kernel: global uniform identity words; rightmost-first composition; exact lazy pair and K345 kernels as in plan.md and GOAL_SPEC.md.
- Configuration: coordinator and three inherited-model analytic workers, dense-sync, dense-preparation, sparse-extension. No model override.
- Worker limitation: all children reported unavailable tools. They received exact source excerpts and returned analytic reports; coordinator transcribes artifacts and runs every check. This is correlated internal review, not blind full-source review or human/formal certification.
- Python: 3.14.4. New checks use the standard library only. Deterministic enumeration uses no seed; illustrative common-map checks use seeds 20261214, 20261215, 20261216 and establish no stochastic theorem.
- No installs, commits, pushes, or external messages.

## Commands

```sh
python3 -B experiments/20261214-133155-mixing-frontier-push/check.py
python3 -B experiments/20261128-dense-mixing-audit/check.py
python3 -B experiments/20261203-dense-threshold/check.py
python3 -B experiments/20261203-dense-threshold/square_probe.py --max-n 8 --full
python3 -B notes/project-map/manage.py validate
python3 -B notes/project-map/manage.py check-freshness
python3 -B notes/project-map/manage.py render --check
python3 -B -m unittest discover -s notes/project-map -p 'test_*.py'
```

## Pre-existing repository state

Git had no tracked modifications. Ten pre-existing untracked experiment directories dated December 10--13 were present; their full listing is preserved in changed_files.txt at synthesis. They are outside this run and will not be edited or accepted as reviewed.

The map validation already failed on thirteen manuscript source fingerprints, including dense_local_mixing.tex and refreshed_square_mixing.tex. Its discovery baseline also predated many committed manuscript changes and the ten untracked experiment directories. These are pre-existing documentary discrepancies, not new mathematical refutations. This run records its own read scope and does not silently certify unrelated drift.
