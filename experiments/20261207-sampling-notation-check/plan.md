# Exact checks for the counting presentation

Objective: check the revised ordinary-count formulation of the existing
direct sampler. The target is uniform ordered transposition words with a
prescribed endpoint. Products act rightmost first. This is a deterministic
equivalence check, not an experiment on asymptotic mixing or security.

Check the decomposition by old/star positions, scalar-polynomial star counts,
last-gate self-reduction, tracked-label completion counts, reverse execution
order, and the common normalization factor in the approximate branch weights.
Check the stable-sort bijection by literal words, including S3,m=4 and
S4,m=4,6. Include empty, odd, length-two and rank-two boundaries.

Count recurrences: ranks 1 through 5, lengths 0 through 8, all endpoints.
Literal sorting: (N,m)=(2,0),(2,2),(3,4),(4,4),(4,6).
Tracked-label probabilities: ranks 2 through 5, lengths 0 through 4.
Expected failure modes: inverse/composition reversal, missing parity
restriction, a missing factor r in branch weights, and coefficient truncation.

Use only Python's standard library and exact integers/rationals. No random
draws are used, so no seed is applicable. The script records its exact command,
Python version, repository commit, and raw aggregate counts in results.json.
Original experimental records are not modified.
