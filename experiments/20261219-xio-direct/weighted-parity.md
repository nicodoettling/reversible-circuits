# Q85. Rare or confidence-weighted parity votes

20 December 2026. **Author proof of a conditional reduction.**
Uses [Q83](parity-reader.md), [Q84](protected-rows.md) and
the confidence idea of [the independent review](binary-route/parity-reader.md)
for [December B](plan.md). This reaches **any fixed strict
ratio below one** on the squared signal per second moment.
The signal may be supported on a fixed inverse power of
the addresses. It may also be reported only on selected
responses: the vote and its weight may both depend on
private coins. They are part of the full comparison.

## 1. Sufficient task, still open

Use precisely Q83 Section 1 with constant c in (0,1/2)
as there. Replace its output sign by a signed dyadic
Z in [-1,1] with fixed poly(n) bit width. Each bit is
read by a fixed test of a whole product. Charge all
options for all bits jointly against the same cap, with
exponent saving gamma>0. The comparison includes every
bit program and the common bank together. In the ordinary
utility experiment define

    mu = E[Z (-1)^(A z)_j],        v = E[Z^2].

Average over the uniform address, matrix, input and coins
as in Q83. In this note v>0. Require for an explicit
rational lower bound u with poly(n) bit description and
a constant 0<eta<1:

    mu^2/v >= u >= M^(-a),      beta <= (1-eta) u.                (85.1)

Here beta is the absolute gap in the unchanged second
experiment of Q83, at all enlarged sizes. The sign of mu
need not be known. We specify a permitted fixed a>0 below.

For example with a vote in {-1,0,1}, let p be its probability
of voting and t its conditional sign gain when it votes.
Then mu^2/v=p t^2, so the gap may approach **the full
probability of voting** up to any fixed multiplicative loss
if votes are correct. A blank is included in the observed
description, not passed to a secret postprocessor. Another
example is to multiply a sign by the mean of independent
public signed examples on the same matrix and bank as in
[the review](binary-route/parity-reader.md) Section 3.
If the conditional sign gain is g and E g^2=w, the weighted
vote has mu=w and v<=w+1/L for L examples. They cost no
extra comparison because they are generated from the bank
with fresh independent uniform inputs and coins. For
L a power of two with L>=1/(epsilon w), this gives
mu^2/v>=w/(1+epsilon), with exact dyadic weights.
A supplied positive lower bound on w suffices to set L.

### Constants

Use the high-level constants m0=4097 and C1=16 m0^2 of
Q84 Section 4. Take K=2^s, s>=1 fixed, sufficiently large that

    1025 (1-eta)^K < 1/(32 C1).

Take any fixed rational

    0 < a < min(gamma,1/5)/(100 K).

The power can be very small; it is **independent of n**.
The leaf algorithm and all generation are bounded poly(N)
with the existing ordinary terms. No comparison at a selected
weight, program bank or input to the leaf is assumed.

## 2. Passing through the bottom change

Take q=2^ceil(2 a log2 M) parts for Q84, replacing its
polynomial-in-n choice. Thus each retained set I has
M/q addresses. The smallest mean count in (84.2) is still
exponential in n, and q times the tail remains negligible
in N. In Sections 1-2 of Q84 replace a,b denoting the part
sizes there by M/q and M-M/q. The TV proof costs

    O_c((n+1) sqrt(r)+1/q) = o(M^(-a)) = o(u),

since r=M^(-1/5+o(1)) and a<1/10. The bottom change therefore
gives gap <=(1-eta)u+o(u). At every retained address under
a uniform parent matrix and fixed input, the corrected
vote times its true sign has **first and second moments**
mu,v. This follows at once from uniformization of the
matrix, input and address there. Multiply only by the
correction sign, with no row erasure on I.

## 3. Multiplication and the second moment

Apply the s one-copy split layers of Q84. Multiply the
corrected votes in the two branches; do not threshold any
vote yet. Denote the two moments at a fixed retained address,
averaged over the ordinary uniform matrix, by mu_j and v_j
at j levels up from the bottom. They are the same at every
address in I and independent of the input. This holds
initially; independent uniform shifts, and the permutations
uniform inside I, preserve it.

At a parent matrix A and fixed retained address let x(A)
and y(A) be the conditional mean of one corrected vote
times the true share sign, and its conditional second
moment. Both are independent of the chosen share value.
Given A and the two share values, the branches are
independent with these same moments. Thus

    mu_(j+1) = E x(A)^2 >= mu_j^2,
    v_(j+1)  = E y(A)^2 <= v_j^2 + 2^(-2 D0+1).                 (85.2)

The last inequality is the ordinary projection variance
bound from Q83 Section 4, applied to the function of the
child matrix giving the second moment at the permuted
address with uniform shifted input. It applies at each
fixed permutation, then by Jensen. The extra term matters:
independence of two branches conditional on the parent
matrix does not give unconditional independence.

Consequently mu_s>=|mu|^K and v_s<=v^K+O_K(2^(-2 D0)).
For dyadic precision L bits, |mu|<=E|Z|<=2^L v, so
v>=u 2^(-2L). In particular all these additive projection
losses are o(v^K) and o(|mu|^(2K)), even when L is a
large fixed polynomial in n. No relative error bound for
an arbitrary real output near zero has been presumed.

For the comparison use Q84 Section 3 with Q=ceil(M^4)
in each of these s layers. The sign in (54.2) concerns
the two possible **inputs**, not the output alphabet. Its
bound thus still applies to these whole records. Since K a
is less than one, each extra term O(Q^(-1/2)+2^(-2D0))
is o(u^K). By fixed-depth induction the new gap is
<=(1-eta)^K u^K+o(u^K). The product of the size overheads
is polynomial in N at fixed s.

## 4. Concentration, amplification and cost

Do one further lift with no splitting, on the very same
parent input in each of

    R=ceil(1024/u^K)

independent branches. At the requested address add the
R corrected signed votes and take the sign, with a fixed
tie rule. In the proof multiply each by the true parent
sign. The conditional mean and second moment given the
parent matrix have variances <=2^(-2 D0+1) over that
matrix, as in (85.2). Hence except on probability o(1),
the mean is at least |mu|^K/2 and the second moment is
<=2 v^K, by the lower bounds after (85.2). Conditional
on that matrix the votes are independent, with fresh public
branches and private coins. Chebyshev bounds the probability
of a nonpositive total by

    8 v^K / (R |mu|^(2K)) <= 8/(R u^K) <= 1/128.

The error is eventually below 1/8 including the exceptional
matrices. The same telescope as in Q84 gives gap at most

    R ((1-eta)^K u^K + o(u^K))
      <= 1025 (1-eta)^K + o(1) <= 1/(16 C1).

Use the remaining lifts as in Q84 Section 4 with m0 copies.
They yield arbitrarily strong inverse-power decay. A union
over q=M^(2a+o(1)) parts still gives negligible gap in N:
take the initial desired decay exponent larger by two in
that argument. All disclosed fields and both descriptions
remain included via the same context simulation. Q84 used
q=poly(n) to simplify the original price, not to combine
different parts by independence of their inputs.

**Printing.** Products of K fixed-width dyadics here use
exact integers with K times the bit width plus a sign and
guard bits. Their multiplication has bounded fan-in depth
O_K(log n): parallel partial products, carry-save triples
and parallel final addition for each of constantly many
multiplications. Use ample signed width for the sum,
including ceil(log2 R)+2 extra bits. As in [Q60](rare-overlap.md)
Section 4, reduce R arguments to two using at most
2 log2 R+O(1) stages of triples, <=6 Boolean layers per
stage, then O(log n) for final addition and sign. Work
modulo the signed width after sign extension, which is
exact for the total. The five-state conversion costs at
most poly_K(n) R^24 copies above each vote; even a
separate R for all allocations gives R^25. All lower
sign corrections and choices for the actual votes are
charged. At the top, choosing a part costs O(q) such
programs up to poly(n), by AND with membership and parity.
The total price is at most

    2^o(n) q R^25 ( M^(1-gamma) + M^(4/5) ).

Since 2a+25 K a < min(gamma,1/5), this retains a fixed
saving. The public intervals and all repetition counts
use polynomial descriptions and bounded poly(N) generation.
Thus the same two-leg, scalar and outer proof obligations
continue to suffice for the original full-word conclusion.

**Scope.** This does not separate the beta and u tasks.
Selecting just a few addresses and printing the answers
there has the required vote format but still needs the
whole-record comparison at the same rate. The missing
step is the single publisher with both properties of
(85.1).
