# Protected rows: audit and a private choice of reader

20 December 2026. [Checkpoint](protected-rows-checkpoint.md).
[Q84](../protected-rows.md), [Q83](../parity-reader.md),
[previous audit](parity-reader.md), [Q54](../counter-product.md).
December comparison B, N=2^n, rightmost first. **Keep, conditional.**
I find no blocking error in Q84 with the revised Q83 width and
tape conventions. Sections 3-5 below implement an additional
protected step: the issuer can choose and orient a reader from
a large list using its own true answers. The comparison need
only cover the publication **before** this choice. This does
not yet give an unrestricted base publisher. No new premise.

## 1. Bottom law

Use the Q84 letters I,a,b,s,h for the part, its size, the size
outside, outside rate and mask parameter. In particular b is not
the scalar bit width in this section. We have

    s=c+(a/b)(c-r),       h=(s-r)/(1-2r).

For fixed c in (0,1/2), h stays uniformly away from the endpoints
0 and 1/2 eventually. Both ar and br grow exponentially in n,
so the stated joint atypical bound holds by a union bound, not
independence between the several outside counts.

At fixed d0,z,f, B d0 is zero on I and iid rate h outside.
Putting B **before** the full permutation makes the final pattern
exchangeable with count (84.3). The mixing cost is as stated:
on changing either weight by one, the common convolution has
at least (b-1)/2 equal-parameter Bernoulli factors. Its TV
from its unit shift is O_c(1/sqrt(b)), by splitting off just
these factors and using the maximal binomial atom. The expected
number of changes to the binomial weights is bounded by
(n+1)(sqrt(ar)+sqrt(br)). For the remaining interpolation the
identity is

    a(r-c)(x-1) [L(w)-L(v)] = a(r-c)(w-v)(x-1)^2

after extracting the common powers. The coefficient one-norm
of each of the two first differences on halves of the w trials
is O_c(1/sqrt(b)), since w stays between c and s. The remaining
v factors have norm one even as r tends to zero. Integration
therefore costs O_c(a/b). This is only o(1); it must precede
the amplification as in Q84.

**Context.** For each admissible transform the uniform parent
fiber maps bijectively to the uniform child fiber. Conditional on
the final count, every string before the final permutation with
that count has the same permutation likelihood for the supplied
f'. Thus the two-binomial conditional mass needs no further
factor. The independent invertible transform is conditioned just
on Q d0=d'. On an outside row with no parity flip, the mark
probability is h/(1-h); on a flip the mark is certain. On I
there is no mask. The inverse formula for the parent and the
common V in Q84 is correct. If the count is outside support, use
a constant test result on both modes. Extending the kernel this
way on the ideal iid child comparison charges at most the TV
distance on each side including that missing mass. Restore the
setup tapes as in revised Q83 Section 6, including uniform
unused bits. The response's own coins are not needed.

## 2. Projection, sibling records and rates

At the internal levels a random permutation of I and a separate
random permutation of its complement give independent uniform
subsets at the two weights. In the reverse experiment condition
on the child d',f'. For each reverse pair, fix the two allowed
permutations and the injective maps for the column calculation.
In the quotient by d', the independent image (d-1)-spaces in
dimension 4d-1 have extra intersection probability at most

    (2^(d-1)-1)^2/(2^(4d-1)-1) <= 2^(-2d).

Off this event the free evaluated columns in the two reverse
copies are independent uniform after extending the two bases
from d0. The fixed first column in each becomes precisely f
after its own inverse permutation, not a random common pattern.
On the event each marginal still has the prescribed parent law.
This proves the same reverse squared norm, hence the same
two-label rho by composition. The ordinary bound 2^(1-2d)
on variance holds at each fixed permutation; averaging over
permutations preserving I keeps it by Jensen. No variance
bound conditional on a chosen bank is being used.

There are three different comparisons.

* With one repetition on each share, the two selected channels
  have independent neutral inputs, bank coins and responses
  given their own labels and modes. The parent A, lifts and
  neutral split are **edge context**, not fields in the
  single-label bound. Draw fresh incident context from either
  selected label as in Q83 Section 5, restoring V with the
  neutral input. The mode difference has coefficient 1/2 on
  the tensor difference; this cancels the factor two for a
  Boolean observation in Q54. There is no constant inflation
  of the squared term. Fresh V removes dependence of the
  conditional relative sign mean on the share value, even
  though the two share values themselves are dependent.
* In the single-input concentration telescope, a selected
  label gives one reverse draw of its parent A. All other
  branches are regenerated on **that** matrix, with earlier
  and later modes specified by their index. Their public
  tapes are fresh; selected-bank reuses use the supplied
  tape. This costs L times the single comparison. Neither
  independence at a fixed selected label nor knowledge of
  the challenged mode is needed.
* At the root, fix common d0,z,f typical for every part.
  Supply the matrix from the challenged part to every
  sibling. Issue each on its prescribed one of z,z+d0,
  using fresh coins. These computations are postprocessing
  of the actual averaged comparison with A visible. Never
  condition on a matrix selected for good utility. The
  hardwired part and weights are allowed by nonuniformity;
  taking a worst choice per size incurs no extra factor.

For fixed K, taking proof budget n^2 for the first s0 levels
gives b0^K+o(1), with the ordinary gain at least tau^K. The
odd repetition count is <=1026 tau^(-2K). Above it m0=4097
meets 1024/(1/2)^2, and the remaining number of levels exceeds
log2(n)+O(1) eventually for each fixed target decay exponent.
The early proof budgets contribute only polynomial factors in
n. The q part multiplexer, membership, corrected parities and
all copies cost poly(n) times the Q83 cap, including alternatives.
The two-leg saving and the separate outer terms are unchanged.

## 3. New protected step: select a program by its actual answers

**Proved partial issuer.** Work with exactly Q84's bottom
transform, comparisons and prices. Write r=M^(-1/5+o(1)) as
there. The following weaker utility task suffices. A raw leaf
release on (A';z') determines a family of sign tables T_i, with
at most 2^B choices, where B is a known integer and

    (B+1) r = o(1).

Here B counts index bits, not the mask matrix. Each choice can
be compiled from the raw release, index and public fields only.
Use one common public bank with summed option cost bounded as
in Q83 for the **selected** program, charging the union of
permitted choices at each position. The raw release may be
generation data only. Require bounded poly(N) generation and
an algorithm to maximize absolute empirical correlation within
the family on supplied examples, with fixed tie rules. These
are construction requirements; a finite list alone does not
imply efficient maximization or cheap online selection.

Use the unchanged comparison of Q84 with gap b0 on the raw
release including its setup, **without a selected index or
orientation**. In the iid leaf utility law write

    X_i(j) = T_i(j) (-1)^(A' z')_j,
    v_n    = E max_i (M^(-1) sum_j X_i(j))^2.                  (1)

It suffices that v_n >= v for some constant v>b0 eventually.
The maximum and square are inside even the private-response
average. For one table this allows its orientation to depend
on the actual response. Jensen includes the Q84 utility case.
This differs from calibrating an average sign per public bank:
those signs can average to zero at every address here.

**Issuer.** Take T a power of two rounding up sqrt((B+1)/r).
Then Tr=o(1) and (B+1)/T=o(1). Independently sample T uniform
anchors in I with replacement. Form their images under the
bottom permutation P. On these images use the actual supplied
child input to compute the true parity signs. This is just
evaluation of known data. Select i maximizing the absolute
sample mean of X_i and let H be its **signed** sample mean.
Emit the selected program and the signed numerator T H as
private response data; do not make a public bank from the
examples. On requested j in I use the Q84 shift correction on
the selected sign, with weight H. Below we explain the single
vote at which these weights are consumed.

**Full comparison for the extra operation.** Given the raw
child comparison use the reverse context of Section 1. Compute
the anchors' reference signs using its common neutral z' on
both modes. In the true fixed-weight law the selected inputs'
signs agree on all these positions except with probability

    <= T w_1/a <= T r (1 + n/sqrt(ar)) = o(1),                (2)

since the added matrix vanishes on I. This is unaffected by
any dependence among candidates or their behavior at anchors.
On agreement the same deterministic procedure on the given
raw record produces exactly the full selected word, index
if desired, orientation, weight and every subsequent use.
There is no union bound over the list. First make the neutral
substitution under the true transform, **then** use the TV
changes of Section 1 on that common kernel. Thus the bottom
gap is at most b0+o(1), not multiplied by T. Sampling anchors
after looking at the candidate errors is not justified by (2).

## 4. Why the squared utility threshold survives

At a uniform parent matrix and fixed parent input, J'=P I
is a uniform a-subset independent of the iid child matrix,
input, setup and raw release. Given J' and those fields,
the image of any fixed queried j in I is uniform on J' and
independent of the sampled images of the anchors. Indeed,
at every fixed P these samples are iid uniform on J', and
the child sees only its own fields. This also handles repeated
anchors and a possible hit on the queried address.

Let g_i be the mean of X_i on J'. Put

    u_n = E max_i g_i^2 >= v_n

by Jensen over J' at fixed child data (or fixing the best full
table index). Uniformly over these data, all sample means
approximate their g_i within o(1) with probability 1-o(1):
use tolerance ((B+1)/T)^(1/4) and tail at most
2^(B+1) exp(-sqrt((B+1)T)/2). For the selected index the
relative weighted answer is H X_i(P j). Its conditional mean
over the query image is H g_i and its second moment is H^2.
Both are within o(1) in mean of max_i g_i^2. Consequently
the first and second moments of the relative weighted answer
at every requested j are both u_n+o(1), uniformly in the
parent input. No individual row accuracy is assumed.

Now take Q84's s0 one-copy levels, multiplying the weights as
well as the signs. For either moment, conditional on A the
two branches have the same conditional moment, independently
of the share values by V. Their product therefore has moment
equal to the expectation of the square of this conditional
moment. Its variance term is <=2^(1-2d) by the ordinary
projection argument of Section 2 applied to that moment as
a bounded observable of the child matrix. In particular the
**upper** bound on the second moment is retained, not merely
the Jensen lower bound for the first. Permutations keep the
query inside I. For fixed K=2^s0 both moments are thus

    u_n^K + o(1).

The comparison calculation is unchanged since weights are
already part of the selected transcript. Choose a fixed rational
v_* strictly between b0 and v. At the single concentration lift
use L=ceil(32/v_*^K) independent repetitions and the sign of
the sum of corrected weighted readings, with fixed ties.
Except with probability o(1) over that parent matrix, conditional
mean relative to truth is >=.9 u_n^K and conditional second
moment <=1.1 u_n^K, by the projection variance bound on both
quantities. Chebyshev bounds the conditional error by

    1.1 / (.81 L u_n^K) < .043.

In particular gain exceeds 3/4 eventually. The comparison gap
is at most 33 (b0/v_*)^K + o(1). Choose fixed K a power of
two so this main term is <1/(32 C1) in Q84. Finish exactly
as in Sections 4-5 there, or use the three-copy schedule of
the [previous audit](parity-reader.md) after concentration.

Only the numerator needs printing. The products of K signed
numerators and their sum over L use O(K log(T+1)+log(L+1))
bits. K,L are constants, so schoolbook partial products,
carry-save triples and parallel final addition give O(log n)
bounded fan-in depth over the selected signs and integer bits.
All denominators are T^K. Whole-product expansion costs only
poly(n) copies including both choices of each bit. The T
examples cost generation time, not T copies of the reader.
The per-part and total subtable exponents are unchanged.

## 5. Explicit implementation for many independent orientations

Take a single raw sign program and a public assignment of its
M addresses to R classes, R=o(1/r). Allow all 2^R ways to
reverse its sign on arbitrary classes. In generation sum the
signed anchor agreements separately by class and orient each
class by that sum, keeping the original sign at zero. This
maximizes the empirical absolute correlation exactly: each
class contributes its absolute sum. Store the R choices. Read
their parity against the R public membership indicators and
combine once with the raw sign. There are O(R) additional
options, not 2^R. In (1) the full-table maximum is the square
of the sum of absolute class totals divided by M^2. Empty
classes present no problem. For example R=floor(M^(1/6))
fits; an arbitrary pattern of reversals even depending on
the response preserves the utility criterion. The public
partition can depend on the leaf matrix and leaf setup, not
on the parent permutation.

## 6. Keep the confidence of each class

**Stronger implementation.** Write p_l for the fraction of all
addresses in class l, and g_l for the class mean of the raw sign
times the true sign, zero if empty. Replace (1) by

    E sum_l p_l g_l^2 >= v > b0.                               (3)

This dominates the previous square of the weighted absolute
mean. In particular classes of total mass v with perfect signs
up to reversal contribute v even when all other classes contribute
zero. The class may also refine a public class by the raw
five-state product at the address. It need not be determined
before the raw publication. Charge all 60 outcomes, a constant.

Use the same T with B=R. At each class use its own sample mean
of signed agreements as the signed weight, zero if no anchors
land there. Round towards zero on a common dyadic mesh of
width <=1/n. The reader multiplies the raw sign by this weight.
The entire comparison proof (2) is unchanged, since all weights
are deterministic on the same anchor data and the raw release.

To check the moments first restrict the classes to J', writing
p'_l,g'_l for their fractions and means there. By Cauchy-Schwarz
at fixed child data,

    E_[J'] p'_l (g'_l)^2 >= (E_[J'] p'_l g'_l)^2 / E_[J'] p'_l
                           = p_l g_l^2

for p_l>0. Conditional on the restricted tables, a class of
mass p has anchor count Z distributed as Bin(T,p). At count
k>0, the unrounded estimate has squared error in expectation
<=1/k by independent sampling. At zero its error is <=1.
Multiplying by p and averaging costs at most 3/(T+1), since

    p Pr(Z=0) <= 1/(T+1),   p E[1/(Z+1)] <= 1/(T+1)

by the binomial formula, and 1/k<=2/(k+1). Thus the mass-weighted
mean squared error over all classes after rounding is at most
6R/(T+1)+2/n^2=o(1). For the selected weights H_l, the first
and second moments over the uniform query image are respectively

    sum_l p'_l H_l g'_l,         sum_l p'_l H_l^2.

Both equal sum_l p'_l (g'_l)^2 up to o(1) in mean by
Cauchy-Schwarz and boundedness. Section 4 therefore applies
with u_n the expectation of the latter sum. This proof includes
zero masses, singletons and empty empirical bins.

For each numerator bit, read one signed integer by parity against
the public class indicators, then select among the constantly
many possible raw product outcomes by [Q47 Section 3](../redundant-frames.md).
The selected integer now varies with address, but the same
constant number of products and additions still has O(log n)
depth above these scans. Total cost is poly(n) times the raw
price plus poly(n) R, preserving the Q83 exponent since
R=o(1/r). In particular no per-class copy of the raw program
is needed in a single scan.

This is an actual private alignment and selection algorithm
for the protected parts, with a complete bound against the raw
comparison. It does **not** make an unprotected raw parity
program into a private one. The first open step remains to
construct a raw release meeting the comparison and (1) or (3)
at the same constants. No charge in (2) is asserted at a fixed
arbitrary iid rate-c leaf without the protected transform.
