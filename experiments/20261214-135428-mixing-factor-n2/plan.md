# mixing-factor-n2

- Created UTC: 2026-12-14T13:54:28.643751+00:00
- Objective: Improve the current sparse-to-dense local-mixing regime gap by a further factor at least N^2; try alternative proof methods; stop after 40 minutes without a verified improvement
- Target distribution: Global uniform fixed-length identity fiber Omega(N,m); original GOAL_SPEC lazy K345 and adjacent pair comparison
- Deadline: 2026-12-14 14:34 UTC (40 minutes from goal creation).
- Baseline: audited dense sufficient scale `C N^5 log N`; sparse exponential band ends at `epsilon N`. The requested further factor is at least `N^2`.
- Convention: permutations act on the right in a word product; `mul(p,q)[i]=p[q[i]]` (rightmost permutation acts first).
- Kernels: original nonwrapping lazy `K345`, holding with probability 1/2, choosing each feasible length 3, 4, 5 uniformly, then a window uniformly and its exact same-product fiber uniformly. The adjacent-pair comparison kernel uses the same laziness and uniform nonwrapping two-window choice.
- Routes: ordinary-gate synchronization, distance-two repairs and good-set decomposition, chronological cuts and length comparison, and one-step path coupling of prefix trajectories.
- Finite parameters: exact prefix marginal influences for `N=3,...,7`, block lengths 2 through 5, and length 14 identity bridges; exact minimal triple fibers in `S_6`.
- Expected failure modes: conditioning loses factorial density; small bad-set mass gives no escape bound; virtual squares cease to be identity blocks on a hybrid trajectory; a metric contracts neither at pair nor at 3/4/5 updates.
- Commands: `python3 -B experiments/20261214-135428-mixing-factor-n2/check.py > experiments/20261214-135428-mixing-factor-n2/results.jsonl`.
- Raw data: `results.jsonl`, exact rational arithmetic; deterministic exhaustive checks, no random seed applicable, standard-library dependencies only.
- Worker ownership: `roles/new-coupling`, `roles/block-comparison`, `roles/alternative-methods`. Workers lack executable tools in this session; the coordinator records their reports and performs independent checks.
- Interpretation: no finite computation proves asymptotic mixing. A method obstruction is not a slow-mixing theorem. Do not promote the requested improvement unless a complete comparison or bottleneck proof survives audit.
- Next changes: record all routes and the first missing lemma; update shared mathematical claims only for a stable, independently checked improvement.
