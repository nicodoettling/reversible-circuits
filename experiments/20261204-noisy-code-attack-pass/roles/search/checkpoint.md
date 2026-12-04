# Search attack checkpoint

Started 2026-12-04 10:34 UTC inside the dedicated pass beginning 10:33:34 UTC.
Target: public n^3 NCT encoder, k=floor(n/4), output Bernoulli(1/16) noise,
fresh secrets/errors, full circuit known. No asymptotic security inference is
made from finite searches.

Planned concrete tests:

1. Batched secret-space greedy recovery, with random restarts and same-budget
   random search comparison on independent real and uniform challenges.
2. Measure output-distance objective by true secret Hamming distance, including
   identity/shallow/noiseless controls to check whether useful gradients exist.
3. Adaptive error-space search minimizing zero-padding violations after
   inverse evaluation, charged by exact circuit evaluations and wall time.

Uses root core.py with standard-library-only bit-sliced circuit evaluation.
No SAT solver is installed; no SAT run is claimed. Outputs, seeds, budgets and
commands will be saved here. The substantive pass will continue through at
least 10:53:34 UTC if no general efficient attack is found.
