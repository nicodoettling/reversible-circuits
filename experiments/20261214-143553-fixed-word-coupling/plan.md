# Fixed-word coupling continuation

- Authorization: user explicitly requested pushing the fixed-gate N^3 lead after the preceding 40-minute search stopped, 2026-12-14 around 14:35 UTC.
- Objective: prove a uniform fixed-gate bound, test arbitrary deterministic reference sequences, and identify the higher-distance estimate sufficient for the desired dense threshold.
- Target: auxiliary common-instruction coupling used to compare the original lazy nonwrapping K345 chain on global uniform Omega(N,m). This is not a new sampler target.
- Convention: mul(p,q)[i]=p[q[i]], rightmost permutation acts first. Reference-compatible instructions are independent conditional on the entire deterministic gate sequence.
- Baseline: dense sufficient scale C N^5 log N. A physical-word synchronization estimate at C N^3 log N could remove square extraction's factor d, subject to all comparison requirements.
- Roles: fixed_gate_proof; switching_words; lifting. Workers are tool-less; coordinator records their reports and independently executes checks.
- Main failure modes: fixed-gate estimates need not survive switching; an adaptive adversary is different from a deterministic prescribed word; distance-two results alone may not lift under conditioning on a third reference trajectory.
- Evidence inherited: ../20261214-135428-mixing-factor-n2/fixed_gate.py and fixed-gate-results.jsonl.
- Planned checks: exact quotient rows and hitting equations; fixed-seed tests of periodic and deterministic switching schedules; no numerical result alone certifies an asymptotic theorem.
- Working checkpoint: 14:50 UTC; worker final reports requested by 15:06 UTC. The prior stop was explicitly superseded by the user's continuation request.
- Resumption: the user interrupted and renewed the goal at 22:34 UTC with a two-hour limit and an instruction to retain smaller improvements. The preceding turn made progress by saving exact finite evidence and isolating the fixed-word lemma. About 31 minutes of active goal time had already accrued; use a conservative remaining active allowance of about 89 minutes (approximately 00:04 UTC on December 15).
- Switching diagnostic: `python3 -B experiments/20261214-143553-fixed-word-coupling/switching_probe.py > experiments/20261214-143553-fixed-word-coupling/switching-results.jsonl`. N=6,12,24,48; seeds 20261214,20261215,20261216; 40 independent instruction trials per schedule/initial condition/seed; cap 10 N^3 gates. Fixed schedules are independent of instructions. Report right censoring rather than silently discarding it.
