# Q83 audit and a three-copy recursion

20 December 2026. [Checkpoint](parity-reader-checkpoint.md).
[Q83](../parity-reader.md), [two legs](../review-q9-q11/plain-iid.md),
[Q54](../counter-product.md), [December B](../plan.md). Binary
operations except for probabilities and signed votes. N=2^n,
rightmost first, summed options for whole five-state words.
**Keep, conditional after the width repair.** This is an internal
proof check and a reduction, not a construction of the leaf issuer.
Only the separate ordinary inputs of the two-leg and outer proofs
are used, with their original enlarged-size qualifications.

The extension below uses no preliminary powering of the signed
gain. It accepts a gap up to (1-2c)v/60 for mean **squared**
conditional correlation v. A single initial layer uses a variable
number of trials. Above it there are three copies per share.

## 1. Audit of the source and final lift

The draft had D0=k^2+2k+1, the width of X alone in (P1).
For [X | W] take D0=k^2+2k+2 throughout. Alternatively the old
width works by deleting the (1,1) tensor column from F and adding
its coefficient to the first linear coefficient (a_1^2=a_1).
Retain the appended zero and its coefficient one. This reduces
both L and the two-leg D by one, keeping D-L=k and w nonzero, so
the rank bound and the submeasure identity are unchanged. Use
only one repair.

At the source fix u,v,E,E'. The last bit of d0 is one, X is
still iid and W is determined, exactly the uniform fiber of
A d0=E+E'. The typical weight estimate follows from Mr growing
exponentially in n and the binomial tail. The bound uniform in
fixed d0,z,f can include either supplied tape by hardwiring.
For marked utility W is uniform independently of X,v,E' because
Y is uniform; replacing the proxy sign by the true sign loses
at most 2t even without conditional accuracy. Hence gain 3/4 at
the root gives d=1/2 eventually. M is then exactly the (P1)
choice for delta=1/4.

Write h_*=(c-r)/(1-2r) for the Section 3 marking parameter
(distinct from the compiler width). The live probability is

    a = 1-2h_* = (1-2c)/(1-2r) >= 1-2c.

For comparison P f is uniform at its prescribed weight, Q d0
is uniform nonzero, and the added B d0 is iid rate h_* even
at fixed d0. At an added one there must be a mark. At zero its
conditional probability is h_* /(1-h_*). The overlap masses in
Section 3 include both binomial factors. Given the resulting
public choices, the uniform parent fiber maps bijectively to the
child fiber. Consequently seeing the child matrix introduces
**no further likelihood factor** in those masses. V is determined
using the common neutral child vector, not the selected one.
The sign correction uses the supplied A' and that same V.
The observer can receive both openings, parent fields, the
entire bank with the supplied child bank reused, and all other
honest responses generated conditionally on it. None requires
the challenged mode.

For a fixed typical weight the TV loss is
O_c((n+1)sqrt(r)) per side: the count changes by replacing
one Bernoulli summand at a time; the common sum contains a
binomial of length >=(M-1)/2 with largest atom O_c(1/sqrt(M)).
Exchangeability makes count TV sufficient, and mixing over the
binomial parent count gives rate c exactly. The same conditional
kernel works everywhere since 0<h_*<1/2. Thus the loss is paid
twice, **below** amplification. For utility the transformed matrix
is iid independent of the transformation choices, and the address
uniform by P. This includes conditioning on the selected row being
live. The fair sign on discarded rows contributes zero.

**Public tapes.** If the raw tapes are visible, augment the ideal
outcome law at every draw by a uniform tape in the corresponding
rounded cumulative interval. The rounded forward law has this
same conditional tape law; a zero-length interval can use a dummy
in the ideal law, charging its mass in TV. Sampling the interval
index itself by a further rounded draw incurs <=2^(-n^2) more
per draw. This applies sequentially to permutations and basis
extensions in recorded order. For (83.2) the complementary bits
are just the evaluations of the given A' on the prescribed
complement; unused tape bits are independent. Thus the incident
samplers can attach the visible coins as well as outcomes, with
total loss poly(N) 2^(-n^2). The comparison of an individual
leaf already includes its own actual setup coins.

## 2. Internal context, constants and cost

The ordinary two-projection bound follows by a union over nonzero
vectors in one d-space against the other random d-space. On the
comparison fiber first fix d',f' and pass to the quotient by d'.
There the intersection probability is at most

    (2^(d-1)-1)^2 / (2^(4d-1)-1) <= 2^(-2d).

On success the remaining basis columns are jointly independent;
the first column at both copies was already fixed, so after the
two inverse permutations both projections have precisely the
stipulated parent law. On failure each marginal remains uniform
on that fiber. The squared reverse norm on centered functions is
therefore at most this probability, not its square root. Forward
then reverse through the common parent gives (54.1) with
rho=2^(-2d). For accuracy the ordinary squared norm bound
2^(1-2d) applies at fixed P; Jensen averages centered deviations
from their respective means, allowing different means at different
P j. The conditional mean error bound and majority tail in the
draft follow; m min(lambda,1/2)^2 >=256.

In Section 5 the neutral split (x1,x2) can be sampled before
the two mode bits. Each V is a deterministic function of common
neutral data and its lift, with the correct fresh uniform forward
law. Conditional on the neutral data the mode difference is

    (F_1(0)-F_1(1)) tensor (F_2(0)-F_2(1)) / 2.

Uncondition before applying Q54. At fixed telescope indices the
labels are (A',d',f') only. Channels contain independent neutral
inputs, their own bank tapes and the respective issued responses.
From either label draw U,P with the prescribed image constraints,
then A=P^(-1) A'U. Draw the opposite branch and all other branches
freshly on A. The neutral split is still fresh; use it and the
given neutral input to form V at the supplied branch. Siblings
within that share are at fixed telescope modes, not selected by
its challenge bit. Recompute any other uses on the supplied bank.
This is the incident-edge version of Q54 Section 2; no sampler
given *both* labels and no gap at a fixed parent matrix is needed.
In particular estimates at one endpoint use new incident draws,
not the outside edge of that trial.

Converting a Boolean observation to a sign costs a factor two
for the product of two differences, canceled by the displayed
half. Thus before simplifying constants one has

    b_up <= m^2 (b_down^2 + 4 rho + 2/(Q+1) + 2/sqrt(Q)).      (1)

The linear alternative m b_down follows by flipping just one
share. This verifies (83.3) and its use in Section 6. The draft's
g_0=1/(8 C0) leaves slack after the two TV charges, and
C0 g_(j-1)^2=g_j/4. The proof budgets multiply circuit sizes
linearly at each descent, with log product O_a(n) for target
N^(-a); they are not issuer parameters.

The matrix widths are M^(4/5+o(1)), since 4^l=poly(n).
Precomposition of each public lookup with the path permutations
does not enlarge its option list. V uses one binary choice per
column, with the zero option included. For arbitrary fixed A5
product tests first apply [Q47 Section 3](../redundant-frames.md)
at constant copy cost. The parity conversion, fixed Boolean
operations and all descendant copies then cost at most a constant
factor per layer for fixed m. This gives the claimed poly_m(n)
factor and any saving below min(gamma,1/5) before the two-leg
outer scalar conversion. No private dot-product table is needed.

## 3. Stronger sufficient leaf condition

**Proved conditional extension.** Retain Q83's actual leaf width,
comparison experiment, whole bank, price and bounded algorithms.
For an iid leaf matrix B, its public setup tape K and address j,
define

    alpha(B,K,j) = E_[z,private] sign(B,K;z)_j (-1)^(Bz)_j,

with z uniform. For explicit dyadic v in (0,1] suppose

    E_[B,K,j] alpha^2 >= v,         b_leaf <= s/60,
    s=(1-2c)v.                                                  (2)

The latter is the gap for the unchanged Q83 comparison at every
needed enlarged size, eventually. Take fixed 0<c<1/2, or even
explicit dyadic c with min(c,s)>=2^(-o(n)) and polynomial-size
parameters. For fixed c also allow v>=2^(-o(n)). Q83's signed
utility implies the first inequality with v=tau^2 by Jensen.
There need not be a common orientation across matrices, bank
tapes or addresses. Then the same conditional two-leg conclusion
holds. Neither condition is posited as a cryptographic premise.

### A single bottom layer

At width D_(l-1) use R=ceil(5/s) independent Section 4 lifts
of the **same** input, without splitting it. Each continues
through Section 3 to the actual leaf. Correct both shifts using
their released V's and path permutations. Instead of the fair
sign, give a marked trial weight zero at that address.

For each trial the bank makes L=ceil(100/v) independent public
examples on its actual leaf matrix and setup tape. Choose fresh
uniform known input strings, issue independent responses and
average their signs times their true parity signs at each leaf
address. Denote the resulting public weight by H in [-1,1].
It has conditional mean alpha and variance <=1/L. The examples
are independent of the real input, its shifts and response coins.
Use sign of the sum of the corrected live responses multiplied
by their respective H, ties fixed. This is a fixed bank computed
from public fields and new public coins only.

For any fixed parent input and address, conditional on the public
transforms, matrix and leaf setup, the live corrected sign times
the desired parent sign is a sign X of mean alpha: both shifts
cancel in the parity and the final input is uniform. It is
independent of H under this conditioning. For a live trial,

    E exp(-H X) <= cosh(alpha) - alpha sinh(alpha) + exp(1)/(2L)
                 <= 1 - alpha^2/2 + exp(1)/(2L).               (3)

The first inequality is Taylor's theorem in H with second
derivative <=exp(1) on [-1,1]. For the second, the coefficient
of alpha^(2i) in the difference is (1-2i)/(2i)! for i>=1.
In particular (3) works at zero and at either sign of alpha.

Let q(A) be the conditional mean of live times alpha^2 over a
branch at the parent matrix A and the specified address. Its
ordinary mean is >=a v by uniformity in Section 3. Its variance
is <=2^(1-2d) at d=D_(l-1): at fixed Section 4 permutation
average the descendant choices to a bounded function of the
lifted matrix, then apply the ordinary projection bound and
Jensen. Thus q(A)>=.95 a v except with probability
<=400 times 2^(1-2d)/(a v)^2. The live probability given A is a.
On the good event the mean of exp(-live H X) given A is at most

    1 - .475 a v + a exp(1)/(2L) <= 1 - .46 a v.

Independence of trials conditional on A and the exponential
bound now give error <=exp(-.46 R a v)<=exp(-2.3)<.101,
plus the vanishing exceptional probability. In particular it is
<1/8 for large n. This is marginal over actual independent
banks, not conditioned on a bank having passed any check.

For the comparison telescope the R full records. Use Section 4's
one-incident sampler, then the Section 3 comparison for the selected
branch. Its extra public examples can be generated on the supplied
leaf setup with their independent coins; they never use the
challenge response. The whole bottom gap is at most

    R (b_leaf + O((n+1) sqrt(r/c))) + negligible <= .1+o(1).

Indeed R<=6/s. For varying c the binomial atom bound used in
Section 1 is O(1/sqrt(M c)) since h_* is asymptotic to c and
1-h_*>=1/2. The TV term times R still tends to zero. This
linear charge is used once only.

### Three copies above

At each higher level use the two shares of Section 5 of Q83 with
**three** independent branches per share. For a fixed share and
address the expected error at uniform parent matrix is <=1/8
before majority. Its conditional mean given the matrix has variance
<=2^(1-2d) by the same projection estimate. Thus except on a
vanishing set it is <=.14. A majority of three has error at most
3(.14)^2-2(.14)^3. Twice this number is <.107<1/8, enough for
the induction including the exceptional sets. No independence
between the two share majorities is needed.

Use (1) with m=3, without replacing 9 by the coarse C0. For
clarity a valid schedule for target N^(-u), u>=1, is

    g_j = (.99)^(2^j) / 9.5,      Q_j=ceil((1000/g_j)^2),
    j0=ceil(log2((u+4)n / log2(100/99))).

The bottom gap fits g_0 eventually. In each of the next j0
layers, 9 g_(j-1)^2=(9/9.5) g_j, the two estimation terms
together cost <=.027 g_j and 36 rho is smaller than the slack.
Here j0<=l-1 eventually, and g_(j0) is at most N^(-(u+4))
but still 2^(-O_u(n)). Finish by the linear factor three per
remaining layer and the original atypical-weight charge.
The log budgets still sum to O_u(n). This proves negligible
gap in N for the full program.

### Price and limits

Store the signed numerators L H as public binary columns indexed
by the composed address, plus the live flag. The examples themselves
need not be online controls. To vote, conditionally negate or zero
these integers using the whole-product signs and add exactly in
width ceil(log2(2 R L+1))+1. Carry-save triples reduce to two
integers in O(log(R+1)) bounded fan-in layers, then parallel
addition and comparison use O(log(2+log(R L+1))) more. The
five-state copy factor is polynomial in R and log(L+1), including
all alternatives. Even counting all L example computations during
generation costs bounded poly(N). With (2) the bottom factor
is 2^o(n), and the rest is poly(n). This preserves the strict
Q83 saving and all fresh-context and rounding requirements.

For tau=1 the original signed task permits v=1; for rare
perfectly oriented or reversed cells of mass v and zero gain
elsewhere the square condition uses that mass directly. With
v=0 or c=1/2 the construction gives no finite count. **First
open step:** actually issue the short leaf satisfying (2) on
the two specified laws. There is no unconditional publisher
or new primitive assertion here.
