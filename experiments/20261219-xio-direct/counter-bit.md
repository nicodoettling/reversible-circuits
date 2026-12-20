# Q56. One bit of fixed correlation and a fixed comparison gap

20 December 2026. **Author proof of a conditional reduction.**
This is the single-bit version of [Q55](counter-recursion.md).
It improves the numerical utility requirement there and the
computational gap requirement of [Q19](phase.md) **together**
for fixed positive correlation. It is not a new assumption.
The hard part still missing is the short publisher. Use
[December B](plan.md), N=2^n, rightmost acts first.

## 1. Bottom task

Use [Q19](phase.md)'s p0=n^4+8n^2 through p1=2n^4+1, fixed
p in this interval, modulus q=2^p, and its initial dimension
4D. Use the Q55 counters with t=ceil(n^(3/2)), M0=2^t,
d=2 ceil(log2(n+2)), D_i=4^(i+1)D and H_i=J 2^(4ti).
Here J=2^(n^4+7n^2). At every level the same p is used.
Uniformly in p, H_d/q<=2^(-n^2/2) eventually.

For fixed rational 0<tau<=1/4 set K the smallest power of two
>=2^40/tau^2 and C1=2^100 K^2. The following two conditions
on one algorithm at level **d alone** suffice:

* Given public A of size L by D_d and y of length L, private
  D_d-column u and mode a, issue a program with one output bit
  B_l per addressed row l. For independent uniform A,y,u,a,l
  and fresh coins require

      E[(-1)^B_l sin(2 pi (A u + a y)_l / q)] >= tau.             (56.1)

* With independent uniform A,theta,u and independent H_d-box
  column e put y=A theta+e. Given A,y,theta,e,u compare the
  full outputs on (u,0) versus (u-theta,1). Require gap at most
  1/(16 C1) eventually at every enlarged nonuniform poly(N)
  size, uniformly in h,p.

The observer receives both keys, not just public parameters.
Use the bounded algorithm and public scheduled controls of Q19,
one whole-product bit test and total length L^(1-gamma) 2^o(n),
fixed gamma>0. For example, probability of agreement >=7/8
with the sign of the sine suffices for any fixed tau<1/4:
the average absolute sine is at least (1-2^(-D_d))/2 by
the uniform-residue argument below. No accuracy conditional
on a chosen record is required.

## 2. A layer that preserves the correlation

Follow Q55 Sections 2-4 at modulus q with two changes. Use
m_j=K(j+1)^6 repetitions at **all** levels. Add an independent
uniform public sign s=+1 or -1 at each trial and use

    k=(-1)^f,                   b'=b XOR f,
    A'=[P A-X S | X],           U=[I;S],
    y'=s k 2^j P y + A' rho + h,
    u'=s U u_cj + V - b' rho.                                      (56.2)

P is a uniform XOR translation of the address bits. As before
u_cj is a per-bit uniform vector, V a per-repetition released
uniform vector; the other new public fields are shared across
rows as in Q55. At parent address l abbreviate

    z=(A u_cj)_l + b 2^j y_l,
    e0=(A' V)_(P l) - f s 2^j y_l,
    z'=(A' u'+ b' y')_(P l) = s z + e0 + b' h_(P l).

Write chi(x)=exp(2 pi i x/q). Given the child answer bit B,
use the following unit vector as the ideal trial reading:

    Z = i s (-1)^B chi(-s e0).                                     (56.3)

Here i multiplying s denotes the imaginary unit. Average these
vectors at each bit separately. The goal there is to estimate
the phase z/q to circular error

    delta_j = 2^(-10)/(j+1)^2       in turns.

Indeed, summing the estimates over both counters and adding
((A r0)_l-w M0 y_l)/q then costs at most
2 sum_j delta_j <=1/256 in turns. The new **single bit**
is the sign of the sine at this summed phase, represented by
+1 on the first half turn and -1 on the second, ties by this
same convention. There is no need to estimate any individual
term to error 1/q.

### Trial means

Assume the child has (56.1) at its own dimension, and denote
its actual correlation by c>=tau. Dividing (56.3) by chi(z)
gives

    i s (-1)^B chi(-s z') chi(s b' h_(P l)).

Dropping the last factor costs <=2 pi H_(i+1)/q in norm. For
fixed l,j,b,P,f,s the vector u' is uniform from V even with
u_cj fixed. At an independent uniform child matrix and column,
the expectation of the remaining expression, averaged also
over P,f,s, is exactly c: signs s give conjugate expressions
whose average is the sine, P l is uniform and b' is fair.

As in Q55 Section 3, for each fixed P,f,s the lift of
[P A | s k 2^j P y+h] to [A' | y'] is the last lift in
[Q54](counter-product.md). Its base is uniform in the ordinary
parent experiment. Apply that variance bound to real and
imaginary parts separately, averaging back over h and the
three public choices. For components in [-1,1] rather than
[0,1] use a factor four. Thus except on parent A,y probability
at most

    8 * 2^(1-2D_i) (128/(tau delta_j))^2

the conditional mean, after division by chi(z), differs from c
by <=tau delta_j/32, including the dropped rotation eventually.
The bound is for fixed l,j,b and simultaneous in the original
u_cj, since its dependence vanished by the fresh V. All
descendant banks are part of the call averages. Union bound
over j and both b at this address.

Conditional on these good parent data and the original private
choices, the trials of any one bit are independent. The probability
their average differs from its mean by more than tau delta_j/16
in norm is at most

    4 exp(-m_j tau^2 delta_j^2/1024)

by applying the bounded-variable tail bound in each coordinate.
The exponent magnitude is at least 1024 (j+1)^2. Summing the
probabilities over both counters and including the parent
exceptions gives <1/128 eventually.

### Finite reading

All actual vector arithmetic can be dyadic. For example take
a power-of-two grid of size G_j>=2^16/(tau delta_j^2), rounding
up to the next power, and approximate its unit vectors to norm
error <=tau delta_j^2/2^16 by Q19 Section 4's rational construction
with enough extra precision. Use the nearest grid angle for e0/q,
including the negation and quarter-turn factors in (56.3) by signs
and swaps. Grid rounding adds <=pi/G_j. All divisions by m_j
in comparisons can be avoided by using sums.

On the good event the resulting average v has
||v-c chi(z)|| <= tau delta_j/8. Hence its normalized direction
is within delta_j/4 of chi(z), by the triangle inequality and
||v|-c|<=|v-c chi(z)|. No normalization is required by the reader:
choose the approximate grid vector with largest dot product with v.
Its exact unit vector has squared distance from the direction of
v at most (pi/G_j)^2+4 tau delta_j^2/2^16, by comparison with the
nearest grid point and the identity 2-2 cos(theta) for squared
chord length. Thus the chosen angle differs from z/q by less than
delta_j in turns (a chord for x in [0,1/2] turns is >=4x).
Add all grid indices at a common dyadic scale and include the
residual term exactly. Use a fixed first choice on ties, including
the zero vector, on every tape.

Write z0=(A u+a y)_l for the parent target. At independent
uniform A,y,u,a and any fixed l the expectation of the absolute
sine at z0 is at least (1-2^(-D_i))/2: whenever u has an odd
entry the target is uniform and the average squared sine is
1/2 for p>=2. The sign reading loses at most 2(2 pi/256) in
correlation on a successful estimate (a disagreeing true angle
is that close to a zero) and at most two on failure. The resulting
correlation exceeds 1/4 for sufficiently large n. This establishes
the induction required for (56.1), even at tau=1/4. This statement
is distributional, as required by Q19, not a simultaneous accuracy
claim over all addresses.

## 3. Complete comparison

In the orientation of Q55 Section 4, use

    theta'=s k 2^j U theta + rho,         e'=s k 2^j P e+h,
    v'=s U v_cj + V - s f 2^j U theta,    u'=v'-b' theta'.

The two signs in these formulas are public, independent of the
private counter bits. Recover rho,V,h by subtraction in the
conditional context. The same box replacement costs
<=L 2^(-3t) per trial. The released residual and the counter
wrap event are unchanged. The two public labels still have Q54
expansion, and the same conditional edge sampling works. In
particular the estimator sign s now used by the reader is **not**
the hidden sign in Q54's two-record estimate.

The L2 norm of the number of changed calls for adding 2^j to
a uniform counter is now at most

    K (j+1)^6 sum_(r>=0) (r+1)^6 2^(-r/2)
        <= K (j+1)^6 6! / (1-1/sqrt(2))^7.

Use (r+1)^6<=6! binom(r+6,6) and the binomial series.
The weighted sum of the squares over j with weights 2^(-j-1)
is at most K^2 [6! 4^7]^2 12! 2^12 < C1/16.
Thus even **all** the precision-dependent repeats cost only
a constant in the quadratic comparison. The proof of (55.7)
and Q54 give (55.8) with C1 in place of C0. In (55.9) replace
P(n) by e.g. 16 K(t+1)^7. The uniform error delta=2^(-t/2)
still covers the other terms. Q55 Section 6 now proves negligible
gap over complete publications and all shared preparations.
Only the costs of auxiliary tests, not the issuer, depend on the
decay power requested.

## 4. Handoff and limits

The largest grid and the number of trials are polynomial in n,
with fixed constants from tau. Dot products, grid selection by
parallel comparisons, sums and the sign bit have O(log n)
bounded-fan-in Boolean depth above the independent residual
calculations and child readings. All physical copies are charged
as in Q55 Section 7. The total price is
2^o(n)(L^(1-gamma)+L^(1/4)). The reader uses only the allowed
public row bits from the shared banks, ordinary row-address
bits and supplied program constants.

Apply this construction to each p in Q19. At the top the noise
is exactly the Q19 width J, the dimension exactly 4D, and the
guaranteed correlation can be taken to be 1/4. The Q19 rotations,
phase unwrapping and angular estimates are *outside* this proof.
They convert those bits to the full Q18 precision with negligible
joint failure, paying only polynomially many calls. The public
banks introduced here are sampled separately per top invocation
as appropriate and shared under a single public matrix as in Q55;
always regenerate the dependent data, never condition a gap on
a particular preprocessed bank. Thus this alternative has the
same remaining Q17 and downstream obligations, including full
verification and fresh calls.

**What is missing.** A genuine short algorithm giving the two
constant estimates of Section 1. This is a linear arithmetic
one-bit alternative to Q53. It is not inferred from ordinary
evaluation with a supplied key, from a generator premise or from
indistinguishability of single answers.
