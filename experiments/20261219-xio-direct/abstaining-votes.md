# Q70. Uncoded, freely placed, partial votes on one given set

20 December 2026. **Author proof of a direct reduction.** This is
a different sufficient task for [December B](plan.md), not a security
assumption. The predictor uses the *ordinary* output bit and may
choose where to predict. It need not address an encoded table,
succeed on any prescribed slice, or even use slices. It needs to
help on each given test set of one specified size, which is
stronger than just doing well on the uniform measure. Its success
probability may be any inverse power of N. We do not have this
predictor for all short sources.

The idea is to use the capped weighting of [cylinder votes,
Section 2](review-q9-q11/cylinders.md) but pay for a vote in
proportion to how few points it touches. Near the end we use
random parities to **count** votes, not just detect a nonempty
list as in [Q69](joint-slices.md). This is needed even if
every proposal is on an affine flat: a naive expansion of
majority over all the accepted proposals can cost too much.

## 1. Sufficient task

Use [Q32](fixed-subcubes.md) with the same h=floor(3n/8) free
coordinates on both sides (h denotes the scalar dimension here).
For a fixed orientation, output bit and setting of the other bits,
let f be the actual scalar table on these h bits. The input is
still an n-wire positive NCT source R, rightmost first. Use its
reverse for the inverse. The source pair need only be compared
when the permutations on all n wires agree. For rational constants
0<a<=3/8, 0<gamma<1 fix

    z=floor(a n),          D=2^h,              theta=2^(z-h),
    0<tau<a gamma/10000,   d=floor(tau n),     r=2^(-d),
    E=r D.

Given **any** explicit set T of E distinct addresses, seek a
bounded poly(N) proposal. It consists of activity and prediction
bits evaluated by two whole-product A5 programs on the h bits,
with at most 2^((1-gamma)z+o(n)) physical letters altogether.
Write g(x)=0 on abstention, +1 on a correct active answer and
-1 on a wrong active answer. Retain the proposal if

    number active over the whole D <= 2^z,
    |sum_(x in T) g(x)| >= r theta E = 2^(z-2d).               (70.1)

Flip the prediction everywhere on negative sign. One can
specialize to a chosen affine z-flat with an ordinary program
on its parameters; a linear left inverse and membership test
cost polynomial overhead. With theta E hits exactly, (70.1)
is accuracy at least (1+r)/2 up to polarity. For larger or
smaller intersections the *same absolute score* is used.

Require probability >=p=2^(-ceil(C n)) of (70.1) for any
fixed C>0 selected in the construction. Require negligible gap
in N for the marked publication (oriented retained proposal or
fixed blank) against nonuniform poly(N)-size tests, including
both sources and T, uniformly over the public settings, T and
equivalent pairs under the polynomial input bound. T can be
used in generating the proposal. There is no requirement on
a raw failure transcript or on a law conditional on success.
The tests in (70.1) are computed by the compiler from the
actual endpoint. All printed decisions must use just the
retained information and public data.

## 2. Passing from one ordinary set to weights

For any rational distribution w on the D points with w_x<=1/E,
sample a set T of size E as follows. Begin with b_x=E w_x.
While two entries are fractional, move them in opposite
directions, randomly to one of the two ends of the interval
in the unit square with that sum. Choose probabilities keeping
their means fixed. At least one entry becomes integral and no
single fractional entry can remain. The ones give T.

For each fixed subset U, the exponential moment of the final
count in U at any real t is at most

    product_(x in U) (1+b_x (exp(t)-1))

using the *initial* b. Indeed along a move this product on the
current entries is constant, affine, or concave quadratic, so its
conditional mean cannot increase. For a fixed signed vote with at
most 2^z active addresses, apply this to its positive and negative
supports. By exp(t)<=1+t+t^2 for |t|<=1, either count deviates
from its initial sum by >u with probability <=2 exp(-u^2/(4 2^z))
for 0<u<=2^z. Take u=2^(z-2d)/4. There are at most

    exp(2^((1-gamma)z+o(n)))

allowed program pairs including all choices of address bits and
constant-size letters. The bound also covers either polarity.
Since 2^(z-4d) dominates that logarithm, except with probability
exp(-Omega(2^(z-4d))) we have **simultaneously** for all such
votes of allowed support

    |sum_(x in T) g(x) - E sum_x w_x g(x)| <= r theta E/2.

This uniform rounding argument is why the proposal can be made
*after seeing T*. No enumeration of programs is required. Any
accepted and oriented result then has w-mean >=r theta/2.
Even on a rounding error the compiler can check this inequality.

One common denominator for the b entries suffices throughout:
each move fixes one entry and keeps the remaining sum rational
with the same denominator. Sample each rational branch by uniform
integer rejection with n^2 full attempts (success at least 1/2
per attempt); mark failure on exhaustion. Section 3 bounds the
bit lengths. Thus the sampler need not use unbounded tapes.

## 3. Sparse votes in the weighting argument

Start with uniform w. In each round draw T as above and try

    J=ceil(16 n^2/p)

independent proposals. Take the first oriented success with
w-mean >=r theta/2. If none exists abort the pre-fallback
calculation. Given any prior history and weights in the honest
procedure, the round failure probability is negligible by
Section 2 and (1-p)^J. In particular there is no assumption
that *different* rounds work independently.

With lambda=r^2/8, update by

    u_x=w_x (1-lambda g(x)),   w'_x=min(1/E, c u_x),   sum w'_x=1.

Normalize by saturating entries in decreasing order. As in the
cylinder note a common denominator grows by O(h+d+1) bits per
round: scale numerators for 1-lambda g to integers, multiply
the unsaturated numerators by E minus the count saturated and
use E times their sum before that multiplication as denominator.
For any comparator v with the same cap,

    KL(v||w') - KL(v||w)
       <= lambda E_v g + lambda^2 E_v g^2 - lambda E_w g
       <= lambda E_v g - (3/8) lambda r theta.                 (70.2)

Indeed for normalized u the log ratio of w' to normalized u
is constant off saturation and lower or equal on saturation;
its v-mean is at least its w'-mean, which is nonnegative.
Then use -log(1-y)<=y+y^2 for |y|<=1/2 and log(1-y)<=-y
for the normalizer. The crucial variance bound is

    E_v g^2 <= 2^z/E = theta/r,

even if the activity set is deliberately placed where v is
large. It holds for the **comparator**, not just the current w.

Use H=ceil(64(n+1)/(r^3 theta)) rounds. If E points have
nonpositive total signed vote, take v uniform on them. Summing
(70.2) would decrease the divergence by more than log D, the
upper bound on the initial divergence. Thus fewer than E points
are wrong or tied. The accepted votes contain at most H 2^z
active incidences in total. With B=2^(5d), at most

    H 2^z/B <= O(n) D 2^(-2d)

points see more than B active votes. Both exception lists
are computed by enumeration on the actual endpoint table. No
point of the domain needs to be sampled to find them.

## 4. Counting with small physical overhead

An active answer votes for its predicted bit, **not** for its
correctness sign. For each of the two answers and each of

    R0=ceil(4096 n^2 B^2)

independent masks, include each of H slots independently with
probability 1/(4B). Take the parity of the included votes
for that answer. Its mean at any input with m such votes is

    b(m)=(1-(1-1/(2B))^m)/2.

For 0<=m<B, b(m+1)-b(m)>=(1-1/(2B))^B/(4B)>=1/(8B).
By the bounded independent sum bound, except with probability
<=4 exp(-8n^2) at a fixed input, both empirical means are
within 1/(32B) of the truth. Shared masks therefore give
the true majority at every nonexceptional point except with
negligible probability by a union bound. Correct exceptions
by literal lookup, then verify the entire scalar answer.

A parity reads each selected slot once up to constant overhead
using whole-product double swaps. To compare the two counts
of R0 bits use bounded fan-in AND and NOT depth at most
100 log2(R0+2)+O(1). For example sum each side by triples of
binary rows to two (carry-save full adders at depth <=16
using two successive XORs and majority in parallel). With
leftover rows, the row count minus two decreases by a factor
<=2/3 per level. Keep ceil(log2(R0+1)) positions, enough for
all partial sums. Finish by ripple addition at depth <=16 per
position and a most-significant-first comparison at depth <=8
per position. The whole-product commutator expansion hence
costs at most

    poly(n) B^512 (1+H) 2^((1-gamma)z+o(n))

letters: 4 to the displayed depth is O((R0+2)^200), and even
a separate factor R0 fits this bound. This already counts
literal copies of every printed program. In particular no
power of H larger than one occurs.

Adding the direct exceptions gives scalar length at most

    2^(h-gamma z+2563d+o(n)) + poly(n) 2^(h-d).

Thus (32.1) holds over all settings and both orientations for
eta=tau/2. The masks, weights, validation, searches, transcripts
and repeated-program expansion cost bounded poly(N) at these
fixed parameters, even for z much smaller than h.

## 5. Comparing the complete output

Use [Q32 Sections 2-4](fixed-subcubes.md) on the fixed coordinate
spaces. For each of 2 n 2^(n-h) scalar problems there are <=H J
challenge positions. Before a switch, generate the preceding
history at its prescribed sources. The next T is fixed **before**
the changed proposal. For a fixed history a nonuniform test may
hardwire that history, the original inputs and T, and run every
subsequent step in the current hybrid, including future choices
of T, using the supplied masked outcome. An unneeded position
has zero cost. The uniform comparison bound therefore also
bounds the mean over histories. No test conditions a comparison
on the result being retained. The final gate list is a common
computation on the masked calls, public tapes and true P, using
a fixed dummy before fallback.

At enlarged polynomial test sizes, with beta the initial gap,
the final gap is at most

    2 n 2^(n-h) H J beta + negligible in N.

The additive charge includes all *honest* failures on both sides.
On actual failure use the padded original. Apply Q32's exhaustive
verification, exact repair, finite exceptions and padding to
2^floor((1-eta/64)n) positive gates eventually, on the same wires.
Polynomially many fresh calls multiply the bound by their count.
Both sources are given; their lengths need not agree.

**Limit.** Uniform correlation on ordinary addresses alone does
not supply (70.1) on an arbitrary T. For example a correct partial
vote on a fixed half of the inputs may give no help on any subset
of the other half. Q67's encoded-address condition avoids the
adversarial T, at the price of changing the bit to be predicted.
This lemma gives a different place to seek a construction.
