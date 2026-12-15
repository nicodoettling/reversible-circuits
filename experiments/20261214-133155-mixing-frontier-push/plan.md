# mixing-frontier-push

- Created UTC: 2026-12-14T13:31:55.686702+00:00
- Objective: Narrow sparse slow-mixing versus dense fast-mixing frontier; seek at least a factor-N improvement, stop after one hour without substantial progress
- Target distribution: Uniform global fixed-length identity fiber Omega(N,m); rightmost-first composition; GOAL_SPEC lazy K345 and adjacent pair comparison
- Parameters: N>=3, even m; all constants absolute. Pair kernel holds with probability 1/2, then uniformly selects one of m-1 nonwrapping adjacent pairs and resamples its exact same-product fiber. K345 is exactly the kernel in GOAL_SPEC.md, including feasible-length normalization and laziness.
- Time limit: start 2026-12-14 13:31:02 UTC (14:31:02 Europe/Berlin); stop by 14:31:02 UTC without a substantial improvement, interpreted as a factor N in the frontier. Substantial progress permits completing its audit.
- Tested claims: staged contraction of the set of distinct deck images reduces the fresh-square budget from O(N^4 log N) to O(N^3 log N); rare-cap or core/reservoir arguments might extend sparse slowness; faster spatial square extraction might lower the dense threshold.
- Expected failure modes: conditioning reveals future square labels; current images fail the ball cardinality bound; all-root synchronization is silently weakened; preparation concentrates on exponentially rare square-rich words; a dense core has polynomial local escape.
- Commands: python3 -B experiments/20261214-133155-mixing-frontier-push/check.py; inherited checkers recorded in run_manifest.md.
- Raw data: results.jsonl, inherited-results.jsonl, refreshed-results.jsonl, square-results.jsonl.
- Interpretation: exact finite checks can falsify mechanisms but are not the asymptotic proof. The proof uses an explicit decreasing-radius union bound and the previously proved fresh-square estimate.
- Next changes: audit worker claims, reconstruct proof, rerun decisive checks, write a claim ledger, then promote only stable results.
