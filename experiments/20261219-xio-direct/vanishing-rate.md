# Q86. Two protected halves at vanishing comparison density

20 December 2026. **Author proof of a conditional reduction.**
[December B](plan.md). The [Q85](weighted-parity.md) issuer
target can use a **vanishing** fraction of disagreements in
the comparison pair. The bottom proof loses a factor 1+o(1)
on the gap plus negligible additive error; there is no need
to compare an absolute smoothing error with the voting rate.
This keeps the independent per-row masking of [Q84](protected-rows.md).
The [other approach](review-q9-q11/weighted-parity.md) with
a random number of marks instead covers fixed positive rates
with a constant number of parts.

## 1. Parameters

Follow the [two-leg split](review-q9-q11/plain-iid.md)
with gain 1/2, and [Q83](parity-reader.md), with these
changes. Fix any constant rational 0<kappa<1/2. Use

    k=2^(2 floor(kappa b/2)),   p=k^(-1/2),
    t=p+(1-2p)(1-(1-p)^4)/2,    r=2t(1-t),
    D0=k^2+2k+2.

The two-leg proof works as stated at this width: the
tensor columns and one zero column have count k+k^2+1;
the hidden coefficient split there has k free bits.
The only inner ordinary term is at k with M samples as
there. Both M and N remain polynomial in k, and the
largest parity width D=4^l D0 is M^(2 kappa+o(1)).
Take an explicit rational c in (0,1/2) with bounded
polynomial bit length and

    c=o(1),             n^2 r/c=o(1).                            (86.1)

Use precisely the two Q83 experiments at this c and D
with the votes and thresholds of Q85 (85.1). Replace
min(gamma,1/5) there by min(gamma,1-2 kappa) in the choice
of a; the margin eta stays fixed. All qualifications on
the publication, observer, pricing and fresh calls remain.
These are **sufficient tasks**, not assertions of security.

For example, one can take kappa=2/5 and c=n^3 p eventually.
More generally a dyadic rounding of M^(-sigma) with a fixed
0<sigma<1/4 is allowed by choosing 2 sigma<kappa<1/2.
Here and throughout the proof the comparison observer
is given **both** input strings and their difference.
The publisher gets its single stated input and the matrix.

## 2. A likelihood estimate for the actual count law

Use two equal parts I and its complement in Q84. Write
B=M/2, and set

    s=2c-r,     h=(s-r)/(1-2r).

Both h and s are asymptotic to 2c and below 1/2 eventually.
Protect I and mask the other half independently with row
probability 2h, exactly as in Q84. All the earlier permutations
preserve I, while the bottom permutation is fully uniform.
As before the two weights w1,w2 of the fixed parent pattern
have means Br. Use the polynomially bounded threshold L:

    L=sqrt(n) min(n^(1/4), (c/(n^2 r))^(1/8)).

Require |w_i-Br|<=L sqrt(Br).
We have L^2/n tending to infinity and L^2 sqrt(r/c)=o(1).
Ceilings or floors in these tests can be computed by integer
powers and comparisons. Their two binomial tails are negligible
in N, since Br is exponentially large in n. As elsewhere these
are constraints in the proof, not data given to the algorithm.

At fixed such weights the transformed count J has law

    w1 + Bin(w2,1-h) + Bin(B-w2,h)                               (86.2)

with independent summands. Let J0 have law Bin(M,c).
Then uniformly on the central interval |j-M c|<=4 L sqrt(M c),

    Pr[J=j] <= (1+o(1)) Pr[J0=j].                                (86.3)

The probability outside this interval under J is negligible.
Indeed its mean is

    mu=w1+B h+(1-2h) w2,       |mu-M c|<=2 L sqrt(B r),

by the choice of s. Apply the independent Bernoulli tail
bound to (86.2) with even the deterministic trials included.

**Proof of (86.3).** Tilt the probability of a count i by
multiplying by z^i and normalizing, where

    x=j/M,       z=x(1-c)/(c(1-x)).

On the central interval 0<x<1, x/c=1+o(1), and
|z-1|=O(L/sqrt(M c))=o(1) uniformly. If G and G0 are the
probability generating functions, the ratio at j is the
product of G(z)/G0(z) and the ratio of the two tilted
point masses. By the concavity of log(1+(z-1)y) in y,
applied to the M Bernoulli probabilities in J, including
the fixed zeros and ones,

    G(z)/G0(z)
      <= ((1+(z-1) mu/M)/(1+(z-1)c))^M
      <= exp((z-1)(mu-M c)/(1+(z-1)c))
      <= exp(O(L^2 sqrt(r/c))) = 1+o(1).

The tilted J0 is Bin(M,x), at its mean. A summand of the
tilted J is Bin(B-w2,h_z), with h_z=h z/(1-h+h z).
Convolution cannot increase its largest atom. Since w2=o(B),
h_z/(2c)=1+o(1) and x/c=1+o(1), we have

    (B-w2) h_z (1-h_z) / (M x (1-x)) = 1+o(1).

Both variances grow exponentially in n. The largest atom
of Bin(m,v) is (1+o(1))/sqrt(2 pi m v(1-v)) uniformly as
m v and m(1-v) tend to infinity: use Stirling at an integer
mode within one of m v, with log likelihood loss
O(1/(m v)+1/(m(1-v))) from that rounding. Apply this to
the summand and to the denominator at its integer mean.
This bounds the tilted point-mass ratio by 1+o(1), proving
(86.3). At a constant c the two variances need not have
ratio tending to one; that is why this particular calculation
uses c=o(1).

## 3. Transfer of a whole-record comparison

An additive TV estimate of o(1) would not in general be
enough for Q85. At fixed typical parent data calculate
the maximum A0 of 1 and the ratios in (86.3) on the
central interval. This is a maximum of O(M) known rational
numbers of poly(N) bit length, using binomial convolution
for (86.2). It needs no estimate of a conditional test
gap. A0=1+o(1) uniformly in the allowed weights.

For a supplied child record of weight j, use a common zero
test value outside the central interval. Inside, retain the
record with probability

    Pr[J=j] / (A0 Pr[J0=j]).

Otherwise use the same zero test value. On retention use
the conditional sampler of Q84 Section 2 for the actual
weight j and fixed parent data. The conditional string law
is uniform at this weight by the full random permutation.
The conditional matrix law and the disclosed neutral
values are also exactly the ones there. The gate retaining
a record uses only j and the explicit probabilities, not
which publication was provided. Therefore the signed test
difference on the supplied law is **exactly** the signed
difference on the central submeasure divided by A0, in
ideal arithmetic. This proves an upper bound

    (1+o(1)) beta + negligible in N

for the actual gap, including both tails and finite tape
costs. There is no assumption bounding the gap at each
weight, and no efficiency requirement for the test to
know which weights are favorable. The upper bound is
<=(1-eta)u+o(u) as needed.

On the ordinary side every requested row in the protected
half has unchanged signal and second moment after averaging
the fully permuted input. For earlier lifts preserve each
half, using both fixed weights as in Q84. Q83's conditional
samplers and norm estimates are unchanged; in particular
the rank terms are still exponentially small in D0, which
grows as a positive power of M. The dyadic moment bounds,
amplification, context simulation, correctness verification
and fresh-call telescope therefore follow as in Q85. The
two copies cost only a constant factor; the exponent loss
25 K a fits inside min(gamma,1-2 kappa). The entire
argument is for the original unrestricted positive NCT
input bound with its separate outer terms.

**Unresolved.** An actual weighted program supplying (85.1)
on the two Q83 laws at this new c. Small relative distance
of the intended output tables is not a comparison of the
descriptions.
