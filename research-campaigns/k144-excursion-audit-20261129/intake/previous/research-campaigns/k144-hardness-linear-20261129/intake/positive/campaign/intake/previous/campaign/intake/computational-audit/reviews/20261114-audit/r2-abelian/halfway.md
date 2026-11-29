# R2 Halfway Checkpoint

Complete proof, definitions, author code, A* ledger rows and WP1b results read.
No input edited. Nonblind correlated review; no certification claim.

Named issues, before new regression completion:

1. A2' lower bound fails at n=1 (theta=0 but lower bound 1); at n=2,m=0
   it also double-counts the middle spectral level (theta=1, lower bound 2).
2. A6' proves a possibly vacuous lower bound, not that any factorization
   algorithm finds a nonzero codeword. Injective short parity fibers make
   canonical factorization easy and its output difference identically zero.
3. A7's finite likelihood-ratio calculations appear sound for even m, but
   the reading 'dense => quiet for t<=M-n, sharp' is not their consequence.
   Even-word parities lie in a space of dimension M-1. Testing the boundary
   t=M-n and the t-dependent errors is the main remaining computation.
4. A8 must solve the parity-augmented affine system, not rank(A) alone.
   It also uses an irrational acceptance probability without specifying an
   exact-real primitive or a fair-bit implementation.
5. A9's algebra identifies a linear code with the declared noise law; it
   cannot turn unspecified public-element/noise distributions into ordinary
   random-code/Bernoulli LPN.

Next: rerun author checks to a new role-local file; perform independent exact
parity-space enumeration for t>=3, zero/rank-deficient and odd cases; preserve
finite counterexamples; then deliver per-claim verdicts and separate proposed
repairs, all repairs pending fresh review.
