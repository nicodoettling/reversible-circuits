# Q163. Weighted votes and energy of a list

21 December 2026 on 146675c with the direct drafts.
[Q161](weak-pool.md), [Q162](scatter-cycle.md),
[Q85](weighted-parity.md), [Q87](projection-votes.md).
**Author conditional proof for Q160's fair inputs at M1.**
The weights and the calibration are allowed to depend on
common answers. This uses a variance calculation on the
*random position* of the genuine block. No independence of
readings at different addresses, worst-case confidence bound,
or second comparison premise is required.

## 1. Sufficient task

Same [comparison B](plan.md) with all original quantifiers as
in Q162 Section 1. Use (161.1), at M1=R M with R the least
power of two >=n^2 as in Q162. Here C=2^100, B=2^(2 floor(v/8)),
v=floor(b/65536), T=2^v. Let Y be the normalized common answer,
y_m=(-1)^Y(m). A call gets D,U,one X, and the proof compares
**all** literal fields on X0 versus X1 given D,U,z,X0,X1. Retain
Q161's simultaneous global and group control and setup rules.
Calibrate the resulting object using the common Y as in Q161,
producing an addressed signed dyadic score Z_m with poly(n)
bits on a common scale. Count all data and five-state programs
used to read the score, not just its sign. The joint price for
all bits of one calibrated score must fit poly(n) M1/sqrt(T)
global and poly(n) T^(1/4) group options.

Let m be uniform and independent, and let the expectation also
include the actual expanded input law and the X0-side coins.
It suffices to attain

    mu=E[y_m Z_m] > 0,    s=E[Z_m^2],
    mu^2/s >= u >= T^(-1/1024),    beta <= u/(2^24 C),         (163.1)

where beta is the raw Boolean gap at every enlarged polynomial
size. Use an explicit lower bound u with polynomial-bit description
that permits computing ceil(256/u). The realized mu,s need not
be supplied to the algorithm. By Cauchy-Schwarz, u<=1.
This is a construction target, not a hypothesis on a new primitive.

For a ternary score voting with probability p and with sign
correlation t conditional on voting, mu^2/s=p t^2. In particular
if all nonblank votes are right the relevant scale is p,
not p^2. Blank flags, score bits and any visible confidence
information are included. A separate constant-gap conclusion
from Q162 remains available for unweighted votes.

## 2. Analysis of the pooled score

Use Q161 Sections 2-3 on the expanded table. Multiply the
score by the sign of the external correction in (161.4)
instead of XORing bits. For a fixed genuine w and a fixed
old address x (here among the M1 addresses before the inner
vote translation), let d(w,x) be the mean of this score
times the sign of the actual desired bit at x. Let q(w,x)
be the second moment. These quantities condition on the
original data, not the independently redrawn vote padding.

For transformed address j take f_j to be the conditional mean
of y_j Z_j given all B blocks. The second-moment version of
(161.5) gives, exactly as with signs,

    E_w (d(w,x)-mu)^2 <= (1/(B M1)) sum_j Var(f_j) <= s/B,
    E_w q(w,x) = s.                                           (163.2)

Indeed XOR translation is transitive, the expanded distribution
is exactly preserved, and averaging over the translation before
squaring can only decrease the left side. For the last inequality
use conditional Jensen on Z_j. This is valid for each x even
if the variance depends on j. No power of a maximum score or
inverse minimum second moment is lost.

At fixed x the chance over w that d(w,x)<mu/2 is <=4/(Bu).
An upper bound on the chance that q(w,x) exceeds some multiple
of s by itself would cost a constant independent of u. We
avoid that issue as follows. In each of 1024 groups of votes
form the sign of a sum of l=ceil(256/u) independent corrected
scores, ties arbitrary. Use majority of those signs. Conditional
on w and x with d>=mu/2 the error of one group is at most

    4 q(w,x)/(l mu^2) <= q(w,x)/(64 s).

A large q(w,x)/s is possible. Thus an argument applying a
binomial tail to the **average** 1/64 would not be valid.
We next give the needed concentration by using bounded scores
without changing the utility target.

## 3. Clipping without an extra hypothesis

A single optional calibration clips scores by magnitude to a
common level H. For the moment suppose s and mu were known.
Take 4s/mu <= H <= 8s/mu. Then

    E |Z_m - clip_H Z_m| <= s/H <= mu/4.

The clipped mean is >=3mu/4 and the second moment is at most s.
For this calibration (163.2) holds with the new moments. Apply
the **same** position inequality to the conditional expectations
of the squared clipped scores. Their average variance is
at most E[(clip_H Z_m)^4] <= H^2 s, so

    Pr_w[d_clipped(w,x)<mu/2] <= 16/(Bu),
    Pr_w[q_clipped(w,x)>2s] <= H^2/(B s) <= 64/(Bu).           (163.3)

The last inequality uses mu^2/s>=u. With both requirements,
the one-group error is at most 1/32. The groups are independent
conditional on the fixed base data. The probability of final
error is therefore at most

    80/(Bu) + 2^1024 (1/32)^512 = 80/(Bu) + 2^(-1536).

There is **no need to know H**. For scores on a fixed poly(n)-bit
grid, try all powers of two covering the interval from the
least positive magnitude to eight times the largest possible
magnitude, including the next power. For positive mu one has
s >= (least magnitude) E|Z_m| >= (least magnitude) mu.
If 4s/mu exceeds the largest magnitude, simply include the
unclipped score. Then its magnitude is bounded by 4s/mu and
its mean and second moment suffice directly in (163.3).
Otherwise one of the tested levels is in the stated interval.
This is a polynomial number of **postprocessings of the same
issued votes**. At the row choose the final reading with fewest
errors against the common actual table (first on ties). Use
the same policy at the designated slot of Sim. This costs
poly(n) times the physical schedule but no additional
comparison or independent votes. It works even though the
chosen level may depend on the input tables.

With the best level, Markov as in Q162 charges at most

    1024 [80/(Bu) + 2^(-1536)]

for designated overflow. The joint publication comparison
costs at most

    1024 ceil(256/u) beta <= 1024 * 257 / (2^24 C).

Together these are eventually below 1/(16 C). Switch the
whole vote including any score-related setup in each hybrid,
as in Q161 Section 5. On arbitrary outputs use the stipulated
total defaults. Real caps errors by a clear branch on
overflow. No test of a conjectured security property of a
vote is used.

## 4. Price and transfer

There are <=1024*257/u votes. To read one group sign, clip
each score by a fan-in-two comparison and route to the fixed
scale with depth O(log n). Split positive and negative parts,
sum their binary integers separately using the three-to-two
layers of Q161 Section 6, and compare the totals. Retain input
width plus ceil(log2(l+1))+1 bits; the totals cannot overflow.
A final carry evaluation to a given bit is an OR over the
possible starting generates times all subsequent propagates,
using balanced products and sums. A comparison uses the first
different bit by the same construction. These finishes have
depth O(log n), even when l is a power of N, because log l=O(n)
and the starting **bit width** is polynomial in n. The 1024
outer signs add constant depth. The bound 128 log2(l+1)+O(log n)
for AND/NOT depth thus suffices, allowing poly(n) l^256 copies
of the largest vote by the literal five-state rule. A list of
clipping choices selected per row costs at most an additional
polynomial factor via fixed alternatives and row flags. In
particular no independent group controls for individual rows
are introduced.

Since l^256<=257^256 T^(1/4), the global cost is <=poly(n)
M1/T^(1/4) and the group cost <=poly(n) T^(1/2). With
t>=T^(3/4) slots sharing the latter, and M1/M=poly(n),
this still meets the weaker scalar budget (161.8). Use the
honest correctness and signed argument of Q162 Sections 3-5:
the error cap is enforced on the whole M1-address table;
no dependence on the outer scattering shifts is introduced
before the child's result is fixed. The same conditional
xi=1/(32*65536), eps=xi/[144(8+xi)], verification, padding
and outer assumptions are required. No claim is made for
changes in the unverified earlier transfers.

## 5. A target that need not predict a bit

The following is sufficient also for an issuer returning just
a family of short score functions. Give the analyst no extra
information beyond the common D,U,Y and the issued family for
calibration. All functions are on the **enlarged** M1 addresses.
With inner product M1^(-1) sum_m a_m b_m, let p be the orthogonal
projection of the sign vector y onto the real span of this
family. Allow a polynomial-size menu of spans and take the
one with maximal squared norm of the projection. Fix the ties.
An empty span gives zero. Write

    alpha = E ||p||^2.

All expectations include X0-side issuance and the true law.
Before rounding, E <p,y> = E ||p||^2 = alpha by orthogonality,
including with this adaptive span choice. This helps even if
every individual member is sign-symmetric.

For an explicit issuer interface, assume rational entries and
polynomial bit lengths and number of columns in N, enough for
exact elimination. Use first independent columns before a Gram
solve, so there is no condition number proviso for generation.
Clearing denominators and the determinant bound give polynomial
bit cost in N. The additional **physical** requirement is an
actual implementation of the projection to absolute error
<=2^(-n^2) at every address by a dyadic score of poly(n) bits,
with the per-vote price in Section 1. This is separate from
the offline solve. For instance, for poly(n) functions with
uniformly bounded entries and Gram inverse of polynomial
bit-magnitude in n (norm <=2^poly(n)), sufficiently precise
coefficients can be stored in poly(n) bits and summed by
ordinary parallel binary arithmetic. Include input precision,
constant multipliers and all bit accesses. A poly(n)-bit
integer product uses parallel bit products, three-to-two
layers and a carry finish of depth O(log n). The fan-in-two
conversion therefore costs only poly(n). An arbitrary
polynomial-in-N family does not get such a read for free.

With e=2^(-n^2), rounding gives mu>=alpha-e,
s<=(sqrt(alpha)+e)^2 by the triangle inequality in the joint
probability space. Thus an explicit lower bound alpha0<=alpha
with alpha0>=2 T^(-1/1024) suffices for (163.1) using u=alpha0/2
eventually, **provided also** beta<=u/(2^24 C). These conditions
can instead use any easily selected short score meeting (163.1);
one need not compute an orthogonal projection. For instance,
use disjoint cell indicator functions with signed coefficients
equal to their average labels, zero on empty cells. The resulting
energy for a fixed choice is

    (1/M1) sum_(nonempty cells S) (sum_(m in S) y_m)^2 / |S|.

The joint estimator identities include conditioning on the
chosen cells and their sizes. They do not replace the required
joint comparison of the family itself.

A useful complication: the guarantee here is for the expected
*energy*, not the square of the expected energy. A reader
giving exactly y on only a fraction a of inputs and the zero
function otherwise has mu=s=a. Its signal budget is a, not
a^2. The issuer must compare its success flags too. Sending
the actual supplied factors on a visible rare branch is not
a proof of the required comparison. A zero score has s=0
and is excluded. No construction on unrestricted inputs is
claimed to have both the necessary price and signal.

**First open step.** Produce a genuine family or score at
this efficiency with both estimates. The raw comparison is a
proof obligation on an actual positive construction, not a
new assumption. The energy option does not infer a private
representation or condition an ordinary input on a favorable
projection.

## 6. Reviewed price improvement

The [independent derivation](discovery-resume/q163-audit.md)
checks (163.2), (163.3), the calibration choice, and the finite
counts. Its Section 3, using the [literal carry construction](
discovery-resume/literal-majority.md), improves the factor l^256
in Section 4 to l^(23/5) times poly(n), for totals of either
sign, including the final comparison. It follows that one can
replace the lower bound on u in (163.1) by T^(-1/20), keeping
the same beta bound. Indeed l^(23/5) <= 257^(23/5) T^(23/100),
leaving global and group exponents -27/100 and 48/100 relative
to M1 and 1, respectively. Also B u grows, as required in
(163.3). The sufficient lower bound for alpha0 in Section 5
becomes 2 T^(-1/20). This is an improvement to a conditional
transfer, not evidence that a score meeting its conditions
exists.
