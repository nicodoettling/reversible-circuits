# Run manifest

- Date: 2026-12-03, Europe/Berlin; work began 12:57 UTC (13:57 CET).
- Starting commit: `64993b2c3d68f3db14afc11f652c01f4cf521488`.
- Starting checkout: main, clean.
- Authorization: strengthen the dense fast-mixing result and investigate a
  tighter distinction from slow mixing. Interpreted as mathematical progress;
  no Git publication or historical campaign restart is part of this run.
- Team: coordinator plus three subagents, inherited model/reasoning settings;
  no model overrides. Exact backend identity was not independently attested.
- Roles: square_progress, preparation, frontier, with assigned directories
  under `roles/`. Workers reported no callable tools. They received explicit
  mathematical excerpts, returned analytic reports, and did not inspect the
  filesystem or run checks. Coordinator transcribed their results into role
  artifacts, performed all filesystem work, and ran all calculations.
- Review scope: independent analytic contexts with coordinator-supplied
  excerpts and later cross-review. This is correlated internal review, not a
  blind full-source review or independent human certification.
- Python: 3.12.3, standard library only. Deterministic calculations, seed null.
- No packages installed, machine settings changed, commits or pushes made.

## Commands

```sh
python3 -B experiments/20261203-dense-threshold/square_probe.py --max-n 10 --full > experiments/20261203-dense-threshold/square-results.jsonl
python3 -B experiments/20261203-dense-threshold/check.py > experiments/20261203-dense-threshold/results.jsonl
python3 -B experiments/20261128-dense-mixing-audit/check.py > experiments/20261203-dense-threshold/inherited-check-results.jsonl
```

Exploratory in-memory checks additionally evaluated the 3-cycle and two-2-cycle
representatives at N=10,12,16,24. They motivated a rejected Hamming-potential
shortcut; no theorem rests on those unarchived numerical values. The general
counterexample to that shortcut is retained in the progress role report.

The named skill scaffold `scripts/start_experiment.py` is absent in this
checkout; the coordinator created the required plan and manifest directly.

## Terminal conditions

A route stops at a complete checkable improvement, a decisive obstruction, or
a precisely identified unproved lemma. Synthesis follows final role reports,
with independent decisive checks and preservation of negative findings.
No persistent background research loop was started.
