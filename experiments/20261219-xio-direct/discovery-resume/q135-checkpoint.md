# Q135 discovery checkpoint: remove the random mask

2026-12-20, role 1. User's side-task law including the n-wire
improvement. N=2^n, k=floor(n/8), fixed 0<beta<=1/8,
r=floor(beta k), J=2^r, rho=2^(-floor(r/4096)). F uniform
affine injection of k bits. X_u is the J-bit vector of first
output bits of the original permutation at F(u,j) over all j.
The target bit is M dot X_u, for independent uniform M in F2^J.
Average absolute signed correlation is over the public pair and
coins, measured uniformly on (u,i,z); i has r bits, z has n-k.
Use bounded poly(N) generation and the December comparison contract
of [the plan](../plan.md). No assumptions. Keep the ambient-flat
transfer separate.

**Approach.** Instead of learning a different function for each M,
find one unmasked short reader A(u,j,z). The error vector over j
can be completely wrong everywhere. What matters is that for many
u it be the *same* vector at a fixed z. Even a hidden column sign
per j is free. For a uniform mask, the expected signed correlation
after a common correction is the matching-row probability. A
formula can simply XOR J readings; a reversible output bit cannot
be a constant or biased. Pair two u's and use a local permutation
whose conditional output sign is half the difference of the two
predicted signs. Pin just four bits per Q134 call; translate the
live slot i to i+j rather than pinning it, so summing over j
loses only one J factor. Use the better constant formula when
the target itself is biased.

**Rejected first converse attempt.** Fresh response coins at M
and M+e_j do not make those masks independent. The paired mean
need not be the square of the mean masked sign at u. For example
an error sign positive on three of four masks and negative on the
fourth has mean 1/2 but paired mean zero at either coordinate.

**Replacement.** Choose d random binary linear constraints on the
row frequency and a guessed label. For a matched row, average
over the 2^d corresponding shifts of each mask with the guessed
signs. Expected surviving squared error in the other frequencies
is <=2^(-d). With d chosen at the correlation scale, one such
projection makes the response reliable on most masks, hence
also on their translates for each j by a union bound. Independent
vote repetitions can now recover the whole row. Need to preserve
the extra input variables, price every copy, and state the two
different rates. No general comparable reader yet.
