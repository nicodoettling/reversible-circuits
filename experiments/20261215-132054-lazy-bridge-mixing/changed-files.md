# Files changed in the lazy placement run

The initial status was clean. All paths are relative to the repository root.
No commit or push was made.

- The four exact and seeded check scripts passed twice with identical output hashes.
- The two tracked PDF copies agree. The manuscript compiled to 85 pages.
- Deterministic map rendering and all 25 map unit tests passed.
- Map validation printed the same nine stale source hashes and affected claims
  as before this work. Discovery freshness remains pending, with 213 pre-existing
  new entries, 30 pre-existing changed entries, and the 16 new research files
  in this run. The map tree is excluded from discovery by project policy.
- The skill validator and whitespace checks passed.

## Modified (17)

- [.codex/skills/reversible-circuit-sampler/references/experiments.md](../../.codex/skills/reversible-circuit-sampler/references/experiments.md)
- [HANDOFF.md](../../HANDOFF.md)
- [PROJECT_MAP.md](../../PROJECT_MAP.md)
- [notes/project-map/COVERAGE.md](../../notes/project-map/COVERAGE.md)
- [notes/project-map/OBSTRUCTIONS.md](../../notes/project-map/OBSTRUCTIONS.md)
- [notes/project-map/RESULTS.md](../../notes/project-map/RESULTS.md)
- [notes/project-map/TARGETS.md](../../notes/project-map/TARGETS.md)
- [notes/project-map/catalogue.json](../../notes/project-map/catalogue.json)
- [papers/transposition_identity_samplers/identity_transposition_samplers.pdf](../../papers/transposition_identity_samplers/identity_transposition_samplers.pdf)
- [papers/transposition_identity_samplers/main.pdf](../../papers/transposition_identity_samplers/main.pdf)
- [papers/transposition_identity_samplers/main.tex](../../papers/transposition_identity_samplers/main.tex)
- [papers/transposition_identity_samplers/sections/introduction.tex](../../papers/transposition_identity_samplers/sections/introduction.tex)
- [papers/transposition_identity_samplers/sections/next_steps.tex](../../papers/transposition_identity_samplers/sections/next_steps.tex)
- [papers/transposition_identity_samplers/sections/quadratic_diagnostics.tex](../../papers/transposition_identity_samplers/sections/quadratic_diagnostics.tex)
- [papers/transposition_identity_samplers/sections/refreshed_square_mixing.tex](../../papers/transposition_identity_samplers/sections/refreshed_square_mixing.tex)
- [papers/transposition_identity_samplers/sections/staged_square_mixing.tex](../../papers/transposition_identity_samplers/sections/staged_square_mixing.tex)
- [papers/transposition_identity_samplers/sections/theoretical_status.tex](../../papers/transposition_identity_samplers/sections/theoretical_status.tex)

## Added (17)

- [experiments/20261215-132054-lazy-bridge-mixing/carry.json](../../experiments/20261215-132054-lazy-bridge-mixing/carry.json)
- [experiments/20261215-132054-lazy-bridge-mixing/changed-files.md](../../experiments/20261215-132054-lazy-bridge-mixing/changed-files.md)
- [experiments/20261215-132054-lazy-bridge-mixing/check_carry.py](../../experiments/20261215-132054-lazy-bridge-mixing/check_carry.py)
- [experiments/20261215-132054-lazy-bridge-mixing/check_clock.py](../../experiments/20261215-132054-lazy-bridge-mixing/check_clock.py)
- [experiments/20261215-132054-lazy-bridge-mixing/check_interpolation.py](../../experiments/20261215-132054-lazy-bridge-mixing/check_interpolation.py)
- [experiments/20261215-132054-lazy-bridge-mixing/check_supply.py](../../experiments/20261215-132054-lazy-bridge-mixing/check_supply.py)
- [experiments/20261215-132054-lazy-bridge-mixing/checkpoint.md](../../experiments/20261215-132054-lazy-bridge-mixing/checkpoint.md)
- [experiments/20261215-132054-lazy-bridge-mixing/claim-ledger.md](../../experiments/20261215-132054-lazy-bridge-mixing/claim-ledger.md)
- [experiments/20261215-132054-lazy-bridge-mixing/clock.json](../../experiments/20261215-132054-lazy-bridge-mixing/clock.json)
- [experiments/20261215-132054-lazy-bridge-mixing/interpolation.json](../../experiments/20261215-132054-lazy-bridge-mixing/interpolation.json)
- [experiments/20261215-132054-lazy-bridge-mixing/plan.md](../../experiments/20261215-132054-lazy-bridge-mixing/plan.md)
- [experiments/20261215-132054-lazy-bridge-mixing/report.md](../../experiments/20261215-132054-lazy-bridge-mixing/report.md)
- [experiments/20261215-132054-lazy-bridge-mixing/results.jsonl](../../experiments/20261215-132054-lazy-bridge-mixing/results.jsonl)
- [experiments/20261215-132054-lazy-bridge-mixing/run_manifest.md](../../experiments/20261215-132054-lazy-bridge-mixing/run_manifest.md)
- [experiments/20261215-132054-lazy-bridge-mixing/supply.json](../../experiments/20261215-132054-lazy-bridge-mixing/supply.json)
- [notes/project-map/integration-2026-12-15-lazy-clock.md](../../notes/project-map/integration-2026-12-15-lazy-clock.md)
- [papers/transposition_identity_samplers/sections/lazy_clock_mixing.tex](../../papers/transposition_identity_samplers/sections/lazy_clock_mixing.tex)
