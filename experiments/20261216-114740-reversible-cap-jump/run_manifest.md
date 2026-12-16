# Reversible cap jump and flagged prefix

Worktree at c2c2093fdebcbe8ea2340fe4d7fc61840852dc1b with pre-existing
uncommitted sources, including the Section 22 sampler and Section 24.
Run on 2026-12-16 using Python 3.14.4, standard library only. From
the repository root run

```sh
cd experiments/20261216-114740-reversible-cap-jump
python3 -B check.py > results.json
python3 -B capacity.py > results.jsonl
sha256sum results.*
```

The two programs were replayed into temporary files and compared with
`cmp`. Both outputs reproduced exactly.

```
24c1d320bc4cffd2ed62955ef7dad4b82b1d0327fd5267b57af2489c92f32fca  results.json
196c14746eabf7a801ed9389f99b4d9153b54fb6c4ed19eb92f85e954c17921a  results.jsonl
```

- Target and kernel definitions are in report.md and Section 25. Gates
  are increasing pairs of labels from 0 to N-1. Inputs are ordered,
  products act rightmost first. Exact one-step tests have no burn-in,
  thinning or statistical extrapolation.
- Independent meet-in-the-middle enumeration for identity words and
  decoder coverage. Connected parameters (k,v) = (1,2), (2,2), (2,3),
  (3,3), (3,4). Cap triples (N,r,K) = (4,4,1), (4,6,2), (5,6,2),
  (6,6,1), (5,8,3). Boundary checks N=2, m=0,2,3. Matrices on
  (N,m,K,L) = (3,4,1,4), (4,4,1,4), (4,6,2,6) with default support
  limit 4 bit_length(N+m), also both S4 cases with cutoff zero.
  Additional S6 length-six test freezes slots 1 and 4 and replaces
  the local branch by a hold to isolate the two extra branches.
- Exact flag test N=3,t=4 with three constant lists. Exact toy trial
  at N=3,m=4 uses the first two gates as a pilot and an equal-pair
  flag. The toy replaces (EX.5) by a constant per-word mass with
  the same required scaling in the two directions.
- Each seed 71, 991 and 1543 drives 500 independent S4 length-six
  one-step checks, 600 attempts on a constant word, 300 random
  endpoint steps, 12 jumps at each of N=m=20 and 40, K=2, and
  80 reverse jumps on each of (5,8,3) and (8,8,2). Long replays
  use N=4, ell=2 times the Section 22 threshold, m=ell+2.
  These test the balance implementation outside the sufficient
  mixing range ell<=m/2. The backend is
  `../20261215-184458-short-identity-extraction/sampler.py`.
- Capacity rows use L=m, (N,m,K) = (4,4,1), (6,6,1), (8,8,1),
  (12,12,1), (8,8,2), (20,20,2), (40,40,2), (60,60,2),
  (80,80,2), (100,100,2), (100,40,2). Support limit
  3 bit_length(N+m), plus a repeat at (100,100,2) with limit 29.
  M, initial_M, D and tree_D are exact integers. Reported probabilities
  are floating-point renderings of ratios of these integers.
- Deterministic thinning checks exhaust rejection coins for the two
  sparse branches at L=4 and prefix repair at ell=192. They compare
  each S4 forward destination with the unthinned step, and replay a
  successful marking test after a retained prefix branch.
