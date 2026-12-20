# Q60. A single large layer for a rare comparison overlap

20 December 2026. **Author proof of a conditional reduction.**
Strengthens [Q59](erasure-counters.md). The erasure argument
[Q58](erasure-comparison.md) needs fixed arity. The first layer
below instead uses many children at once and just one second
moment. The last layer still has fixed arity. A small fixed
fraction of the initial gap **complement** suffices as the
failure probability. The starting algorithm is not supplied.

## 1. One-bit counters with many children

Use Q59 Section 2 with J0=1 and K>=2. For each mode a, the bit
vector b is uniform of parity a and the carry w=floor(|b|/2)
is published, |b| denoting Hamming weight. Work in the neutral
experiment after the change of boxes and with the flags fixed.
Keep the actual w in both residual and reader. Let the individual
gap be <=1-delta. Set K=1/delta an integer. It is enough here to
use dyadic delta. Suppose (58.1) holds with rho<=1/(16 K^2).
All draws and advice costs must fit the circuit budgets below.

For a Boolean parent test interpret its answer as an estimate
of the parent mode; negate if necessary for the positive direction.
Under independent fair b_i let E be the event of a wrong answer.
We will prove

    Pr(E) >= 1/256.                                                 (60.1)

For each i, fix b outside i with **even** remaining weight. These
are just the edges of the Boolean cube on which flipping i
changes parity but leaves the public carry unchanged. Indeed
|b| is 2w at the lower end and 2w+1 at the upper. Treat this
entire setting as advice for the following one-record argument.

Given just Z_i in Q58 notation, estimate the conditional chance
that the parent test says one. Use the actual common w, the
other modes fixed above, and fresh conditional incident roots,
other edges, records and test randomness for every trial. This
conditional chance is a function of Z_i alone **common to both
endpoints**: all dependencies on the varying bit have been
absorbed in its child record, by the neutral formulas in Q59.
In particular no call to the original parent issuer on a secret
mode is needed. A flag reversal just interchanges the individual
comparison's endpoints.

At either endpoint b, write q_i(b) for the probability over Z_i
that the true conditional error Pr(E | Z_i,b) is >=1/4. The
threshold-at-half estimate from ceil(16/delta) independent
trials has error at most q_i(b)+delta/4 by variance. Its two
error probabilities sum to at least delta by the individual
gap bound. Hence on **every** such edge

    q_i(b) + q_i(b flipped at i) >= delta/2.                        (60.2)

No common estimator across different settings of the other bits
is needed. No predicate testing a true conditional probability
will be applied as a bounded circuit.

## 2. Simultaneous accounting

For analysis only, allocate delta/2 across each edge's endpoints
in nonnegative amounts t_i(b)<=q_i(b), possible by (60.2).
Put t_i(b)=0 on ineligible edges. Let F_i be the event in the
definition of q_i, thinned independently to probability t_i by
keeping a hit with probability t_i/q_i, or never for q_i=0.
Use independent coins for this mathematical weighting, not
in the publisher. Write T=sum_i 1_(F_i) and t(b)=sum_i t_i(b).

For each i the other K-1 bits are even with probability 1/2,
and at an eligible edge we see a uniform endpoint. Therefore

    E T=E_b t(b)=K delta/8=1/8,       0<=t(b)<=K delta/2=1/2.
    E[T 1_E] >= E T/4 = 1/32.

The second inequality uses the conditional error on F_i and
linearity, **not** independence of the errors. For fixed b,
distinct F_i,F_j depend only on their own record and independent
thinning. They are conditionally independent given the public root.
By (58.1) the mean absolute deviation of the conditional probability
of F_i from t_i(b) is at most rho: integrate its indicator over
the channel at its own label. This applies even to the inefficient
events used here. Multiplying by the other conditional probability
in [0,1] and averaging gives

    Pr(F_i,F_j | b) <= t_i(b)t_j(b)+rho.

It follows that

    E T^2 <= E[t(b)+t(b)^2] + K^2 rho <= 3/16+1/16 = 1/4.

Cauchy-Schwarz proves (60.1). Equivalently the parent gap in the
changed experiment is at most 1-1/128. Neither the edge allocations
nor the thinned events enter a test or a program. Only the single
conditional estimate in Section 1 needs a test, with size at most
poly(K) (S+A_cost+1), linear in the original circuit size S plus
bounded auxiliary work. This avoids applying Q58 at growing arity.
Averaging over the flags is valid since the bound holds with
either direction of every individual comparison. Add at most
4 K L 2^(-B) for the two box changes as in Q59.

## 3. New sufficient task

Use [Q55](counter-recursion.md)'s d and all its parameters through
that index. Extend **two** levels only, with Q59's B=ceil(n^(4/3))
and D_i=4^i D, H_i=H_d 2^((i-d)B). Ask for the same short issuer
as in Q59 Section 1 at d+2 with its E* and the following rates:

    individual comparison gap <=1-1/K,
    ordinary failure at a uniform address <=c/K,

where K=2^ceil(sqrt(n)) for example. It can more generally be
any computable power of two >=2 of size 2^o(n) with bounded
poly(N) parameter generation. The constant c>0 is fixed below.
For sufficiently large n, (58.1) holds at the required scale
since rho<=2^(-D_(d+1)). The first large layer gives gap
<=1-1/256 at index d+1, counting the negligible box loss.

Choose fixed J0>=1 and K0>=2 so

    2^(-J0) <= 1/(128 C0),      J0 (1-1/256)^K0 <= 1/(128 C0).

Apply Q59 (59.2) with these constants, eps=1/(256 C0).
Including the box costs gives gap <=1/(16 C0) at d eventually.
Take c=1/(4 K0 J0). Then (59.1) gives failure <=1/4 at d
and radius <=4 K0 J0 K E* < E_d. No total success on the
other addresses, different bit patterns, or a specific bank
is assumed. The proof enlargements are poly(N) at all nonuniform
sizes used by Q55.

## 4. Even an inverse power of L

For K=2^o(n) the node and depth counts fit Q59 directly. In fact
one may take K=2^floor(alpha log2 L) for any sufficiently small
fixed alpha>0 relative to the leaf saving gamma. Here is a
cost check to keep the larger quantifier explicit.

The K corrected values and residual products are computed in
parallel. Modulo q their sum uses K plus O(K) terms of polynomial
bit width; the controlled w y product can use O(n) shifted partial
products since log K=O(n). A carry-save stage replaces each three
terms by two with one shift and truncation modulo q. It uses
depth at most six in fan-in-two Boolean gates (two XORs for
the sum, a majority for carry, expanding XOR with AND, OR and
NOT fits six). The count m of live terms decreases to at most
(2m+2)/3. Reaching two takes at most 2 log2 K+O(log n)
stages by applying the recurrence to m-2 and using integrality.
Final parallel carries cost O(log n). Thus depth above any
child or parallel product is <=12 log2 K+O(log n); constants
and unconditional permutations can be placed at fixed positions.
A Boolean formula of depth d0 gives at most order 4^d0 copies
in the five-state conversion of these operations. Even charging
another factor K for separately allocated children gives price

    2^o(n) K^25 (L^(1-gamma)+L^(1/4)).

Taking 25 alpha < min(gamma,3/4) retains a fixed saving.
The Q55 public row trees increase in size by O(K) and can still
be prepared in poly(N). The [Q10 Section 6](point-slot.md)
lookup is per use of a control at a fixed instruction position,
not a separate enumeration of all branches for every letter.
No private address gets an L-entry table. Box and radius losses
still fit, since log K=O(n); the enlarged tests remain poly(N).
This extension requires that the leaf issuer itself support those
rates at this K, not just at a subpower K.

**First open step.** A short leaf algorithm with the stated
two rates together. A gap complement generated by erasing the
whole answer and losing utility just as often is not sufficient.
The result is a constructive comparison reduction conditional
on that missing step and Q55's separate outer inputs, not an
assumption about the existence of the issuer.
