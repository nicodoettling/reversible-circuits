# Exact claim checks v1

Target: uniform GL identity words, frozen exact kernel; no strict truncation.
Test r3: A_U consists of words whose image labels lie in one fixed hyperplane.
Enumerate only d3 restricted/full groups (24/168 states), compute exact endpoint
counts through m12 and exact stationary conditional escape. Check rank2 pair
refresh cannot escape U at d3 and d4 (81/2401 restricted ordered pairs).
Verify exact exceptional-pair counts and the finite return-ratio inequality.
Verify d32,m128 explicit upper-bound arithmetic by integer squaring; no GL32
group or word enumeration is attempted.

Test r2: encode GL2 transvections by F3; check every 3x3 elementary conjugation
and pair fiber, transported updates on all 10 bridge-space basis/zero states,
45 position pairs and 3 refresh choices. Enumerate all 3^9=19683 characters at
admitted m10 to check exact gap1/10. Check actual F1 two-matching start Fourier
support and exact chi-square40, plus exact initial Dirichlet quotient.

No stochastic conclusions: deterministic exhaustive tests, seeds not applicable.
Standard library only. Estimates: fewer than 2 million modular arithmetic
operations plus tiny endpoint DP; <64MiB memory; <20s expected; requested cap
1GiB/60s. Raw output under100KiB; console summary under2KiB. Raw file unique
raw-v1.json, atomically published only on complete success. Failure remains a
failed/incomplete run. Coordinator owns reservation, command and receipt.

Verdict rule: any failed universal identity is a concrete refutation of that
identity; passes are finite regressions, never proof of an asymptotic gap.
The GL2 all-length theorem and hyperplane asymptotic conclusion require their
separate algebraic proofs and fresh review.
