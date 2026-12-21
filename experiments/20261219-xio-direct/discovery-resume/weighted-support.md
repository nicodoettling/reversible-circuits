# Discovery without the rectangle cover

2026-12-21, role 1, checkout 146675c. [Q137](../rectangle-union.md),
[audit](q137-audit.md), [Q52](../tuple-margin.md), [Q31](../bank-routing.md).
**Keep: unconditional at the product budget below.** This handles
unbounded incidence, overlap, and arbitrarily many maximal rectangles.
It is a different price condition from being given a cheap cover.
The general sum-budget discovery question remains open.

The idea is to infer a real inner-product sign representation of
the graph with a bound on the **total**, not maximum, squared
length on each shore. Large local lengths give more expensive
threshold tests but proportionally fewer local matchings. A
threshold of exponentially many terms uses modular counts and
small control formulas, not an exponentially large local register
or a power of the threshold fan-in.

## 1. Statement

Use the [December B](../plan.md) convention, N=2^n, every fixed
polynomial bound on n-wire positive NOT/CNOT/Toffoli words (distinct
wires, rightmost gate first). For any Q137 cut write P(z,r)=(u,w),
and use Z,R,U,V for the numbers of possible z,r,u,w. Thus ZR=UV=N.
Let

    M=min(Z,R,U,V).

Use only active left labels e=(z,u) and active right labels f=(r,w),
i.e. those incident to an edge. A pair is positive iff it is an
edge, otherwise negative. Let W_L=sum |X| and W_R=sum |Y| for
**some** cover by complete rectangles X times Y. Empty rectangles
are discarded. Fix rational 0<lambda<=1/8.

**Theorem.** A deterministic table algorithm works whenever any
coordinate cut and any hidden cover satisfy

    W_L W_R <= N M 2^(-lambda n).                                (1)

It does not receive the cover or a generator bound, and does not
enumerate maximal rectangles. It produces the identical complete
word on every spelling of a passing table at eventual common length
2^floor((1-lambda/1000)n), exactly on the same wires, in bounded
poly(N,s) work. Thus comparison B has zero gap there, including
unequal lengths, both spellings given and any polynomial number
of fresh calls. No claim outside the class except correctness
and public length. A poly(n) multiplier in (1) is harmless with
a slightly smaller lambda.

More generally replace W_L,W_R by bounds on

    sum_e max(1,||p_e||^2),      sum_f max(1,||q_f||^2),          (2)

for real vectors with signed margin >=1 on *every* active pair,
including nonedges. Constant factors in these bounds are harmless.
For a cover, use vectors with sqrt(2) at the coordinates naming
the rectangles containing the vertex and a final coordinate +1
on the left, -1 on the right. Their dot product is twice the
common incidence minus one. Their two sums in (2) are at most
3 W_L, 3 W_R. Overlap only increases a positive margin.

In particular for balanced banks, W_L+W_R<=N^(3/4-lambda/2)
suffices. Q137 with the lists supplied can go much higher.
The condition is not a rank bound: the number of hidden names
does not occur in the implementation.

## 2. Recovering a bounded total squared length

Let d_L,d_R be the active counts, d=d_L+d_R<=2N. Guess dyadic
upper bounds B_L,B_R on the two sums in (2), within a factor
two for a successful trial. Try powers of two up to 64 N^3
with d_i<=B_i and B_L B_R<=64 NM 2^(-lambda n). These suffice
for (1), or (2) with the same product as (1). Larger fixed
constant slack can be included by increasing the fixed caps.
Require M>=2^(lambda n) for (1), automatic since

    N <= sum |X| |Y| <= W_L W_R.

For (2) use the same explicit M lower bound as an additional
hypothesis. Rational powers used for thresholds can be compared
by fixed integer powers. No floating point decisions are needed.

Here are the changes to Q52 Sections 2-3, including the dependence
on lengths polynomial in N rather than n. Set B=B_L+B_R.
There exists a positive semidefinite Gram matrix G of order d,
trace <=B, Frobenius norm <=B. Starting with zero symmetric A,
test

    tr_i(A) <= B_i + d_i  on both diagonal blocks,
    sign(e,f) A_ef >= 1/2,       A+I positive semidefinite.

For a failed trace test take H equal to minus the corresponding
diagonal projection divided by d_i. For a failed sign use half
the sign at the two symmetric positions. For a negative direction
v of A+I take vv^t/(v^t v). In all cases ||H||_F<=1 and
<H,G-A> >= 1/2. Update A by H/2 and round symmetrically to the
nearest multiple of 1/(128d(B+1)). Before rounding squared
distance drops by at least 1/4; rounding has norm <=1/(128(B+1)),
adding less than 1/8 to the square while distance is <=B.
Cap at 8 B^2 updates and a final test. Thus a feasible trial
succeeds, and all trials are bounded. Rational positive-pivot
elimination supplies the direction or certificate as in Q52:
use any negative diagonal, otherwise eliminate a positive pivot;
an all-zero diagonal with nonzero cross term gives a negative
two-coordinate direction. Back substitute through the pivots.
Schur entries and the eliminated linear solve are ratios of
minors of a matrix on the common grid, with polynomial bit length
by expanding determinants. Reduce fractions throughout.

Factor A+I on success via the same pivots, rounding the coordinates
of its Gram vectors to dyadic precision <=1/(256d(B+2d+1)).
The squared pivot scales are rational, so each signed coordinate
can be rounded by comparisons after squaring. Each row moves
by at most 1/(256(B+2d+1)); before rounding the total trace
is <=B+2d. Every dot product changes by <1/16, including on the
diagonal, by Cauchy-Schwarz. The resulting vectors z_v satisfy
signed margin >=7/16. Round max(1,||z_v||^2) up to a power of
two a_v. Their actual sums A_L,A_R are O(B_L),O(B_R) respectively.
All coordinates have O(n) bits including the common scale.
There are O(n) dyadic classes.

## 3. Paying for a test by the product of its two weights

For fixed classes a_e=h, a_f=k, one needs only poly(n) h k
projected entries per vertex. Construct a four-wise independent
sign family on d coordinates as in Q52: greedily choose d binary
columns avoiding all sums of zero through three earlier columns
in dimension ceil(log2(2(d+1)^3)); use all binary scalar products
with a common seed as sign exponents. There is room, and no
nonempty sum of at most four columns vanishes. For a random
member g, the product

    X_ef = <z_e,g> <z_f,g>

has mean <z_e,z_f> and second moment <=3 h k by the fourth
moment expansion for each factor and Cauchy-Schwarz. The sign
of the sum of Q=512 h k independent products, tie negative,
has error probability <=3/(512 (7/16)^2)<1/8 at each pair.
For any nonnegative weights on all pairs choose the projections
deterministically: minimize the conditional weighted mean square
error of the average at each step. For a pair its conditional
mean square is the squared accumulated centered sum plus the
remaining count times the variance, all divided by Q^2. The
family is polynomial to enumerate. Thus the resulting weighted
fraction of mistakes is <=1/8.

With unit initial weights double the weight of each wrong pair
after a vote. Use the least odd T>=8 ceil(log2(2N^2)). No pair
can be wrong on half the votes since N^2(9/8)^T < 2^(T/2).
The strict majority is exact on every pair. Store signed
projections after multiplying by the common dyadic denominator.
They have O(n) bits; each vote is now the positivity of a sum
of Q products of such integers. Both the number of projections
and all minimization and verification work are polynomial in N.
There is **no claim** that a Boolean formula for the sum has
linear length. The following literal implementation is essential.

## 4. Thresholds on one pair of local matchings

Take two lists of labels, one per shore, each a partial injection
between its two local alphabets. Keep a fixed output prefix i
and the aligned region of Q137 Section 4. For now restrict the
left list to u with prefix i and z outside the region, assigning
each such z to its first disagreement with the region. Translate
the output prefix to a copy label as in Q137. The cross product
of the two lists consists of **candidate** source and copy pairs,
not necessarily edges of P. Within this pair of lists the stars
(source and copies of its prospective output suffix) are disjoint.
Both local maps are injective, and all sources are outside the
copy region. A sublist product selected by one local Boolean
test on each side supports the Q137 guarded matching swap at
cost and discrepancy poly(n) times the two list lengths added.
The first-disagreement split costs at most another n. The swap
proof uses no property of P once the paired strings are specified.

To print one vote on all these candidates simultaneously write
each signed product in binary as a sum of signed powers of two
times a left and a right bit (use signed top weight). Thus the
total at each candidate is

    S = sum_j c_j L_j(e) R_j(f),   |S| < 2^b,

with poly(n) Q terms, fixed integer coefficients and b=O(n)
chosen from the actual uniform bit bounds. The index j includes
the chosen projection and both bit positions.

For each prime use its largest power p<=2b+4 when present.
The product K of these pairwise coprime numbers is the lcm
through 2b+4 and exceeds 2^(b+1) by the central-binomial
argument of Q137. For each p, sweep the indicated sublist
products with the Q137 cycle raised to c_j modulo p, using at
most p-1 copies per term. On each candidate this gives the
cycle to the power S. Use two disjoint helper lists meeting
only at the source, conjugate the two helper triples and
commute, as in Q137 Section 4. This yields the common conditional
triple for every nonzero residue test S=t mod p (one test at
a time). Missing candidates give identity. The zero residue
is the complement of the union of the others **within the
candidate set**. An always-true triple on this set is just
two guarded swaps on the full product. Thus NOT, AND and OR
of local tests are available as whole triple actions, even
on absent stars, with only constant duplication per binary
level. Choose the aligned region size B0 a power of two large
enough for two lists and four helpers, e.g. >=4b+16, and use
the same size for every pair of classes.

To see explicitly that sign recovery costs only polynomial
duplication, let u_p be the inverse of K/p modulo p. Sum

    H = sum_p (S mod p) u_p (K/p)

using representatives in [0,p) for both small factors. This
is congruent to S modulo K, nonnegative, and <K sum_p p.
Sum the precomputed constants selected by the residue predicates
in binary. There are polynomially many summands of polynomial
bit length. Three-to-two carry-save reduction on binary words
uses constant binary Boolean depth per stage and O(log n)
stages. Two remaining words can be added in O(log n) depth
by composing carry maps on intervals in parallel. In parallel
over 0<=j<=sum_p p compare to the intervals

    j K < H < j K + K/2.

Their disjunction is precisely S>0 since |S|<K/2, including
the desired zero convention. Compare by the same carry rule.
Majority of the polynomial number T of votes also has O(log n)
depth. Unfolding these upper circuits and the triple controls
therefore multiplies the residue cost by poly(n), **not** by
a power of Q. A completed factor acts as the chosen triple
exactly on the true edges in this pair of lists, and identity
everywhere else, at ideal level. Both literal cost and the
number of discrepancies are at most

    poly(n) h k (left list size + right list size).              (3)

It would be wrong to combine uncompleted residue sweeps across
different local matchings: the false candidate pairs could
share a source or a copy. After completion the true edges of
different pairs have disjoint stars, by bijectivity of P.

## 5. Total cost and exact assembly

Put m=floor(lambda n/4), D=2^m. Reorder inputs and outputs so
that z,u contain the first m positions. This works since
M>=2^(lambda n); eventually B0 divides D. At each of the four
local alphabets compute incident weight, using a_e or a_f.
Delete a local symbol if its weight exceeds D times the average
on that alphabet (including unused symbols in the average).
At most 1/D of each alphabet is deleted. Remove labels incident
to any such symbol. Uniform inputs and outputs are individually
uniform, so this omits at most 4N/D true records in total.

In the left class h the remaining bipartite graph z--u has
maximum degree at most D A_L/(M h); decompose into at most
2 D A_L/(M h) matchings by greedy edge coloring. Use distinct
copies of the input and output alphabets, even when equal.
Likewise in class k on the right use at most 2 D A_R/(M k)
matchings. The numbers of labels in the respective classes are
at most A_L/h and A_R/k. Thus for one output prefix, summing
(3) over every pair of matchings of these classes costs at most

    poly(n) h k [
        (A_L/h) (2 D A_R/(M k)) + (A_R/k) (2 D A_L/(M h))
    ] = poly(n) D A_L A_R/M.                                   (4)

The same holds for discrepancies. This is the cancellation that
permits exponentially large local incidences. Empty pairs cost
nothing. There are only O(n^2) class pairs.

For each output prefix choose a region minimizing the number of
preimages therein among the D/B0 disjoint aligned regions, as
in Q137. Omitting these records costs at most B0 N/D in total.
Orient the final triple of Section 4 to send its primary copy
to the source. All completed factors at that prefix together
therefore implement the required transport for every surviving
record. Compare to the desired conjugated suffix-bit flip as in
Q137 Section 5: at most four mismatches per omitted record,
plus the sum of discrepancies of all physical copies and
inverses. Across all D prefixes the bound on both gates and
disagreements, up to poly(n), is

    N/D + D^2 A_L A_R/M <= O(N/D),

since D^3<=2^(lambda n) and the guessed product cap holds.
Correct the even residual by Q24 Section 1. This produces exact
words for n-m independent conjugated translations. Use Q24
Section 2 at k=m and d0=floor(m/100) as in the [Q137 audit](
q137-audit.md), for price poly(n)(N/2^d0 + 2^(28d0) N/2^floor(m/2)).
Since d0=lambda n/400-O(1), the claimed length leaves slack.
All coefficient choices, ties, projections, matchings and
repairs depend only on P and the fixed public parameters.

Try all at most N^2 coordinate cuts. Reject failed trials at
the trace, vote, size, alphabet, syntax or verification checks;
fix deterministic order and check the common cap before padding.
Every inner construction costs bounded poly(N) on every trial,
including outside the promise. Use the Q137 finite conventions:
public maximum with s(n)+6 for n>=2, identities of lengths
two and five, canonical enumeration for fixed startup sizes,
n=0 empty, n=1 parity convention, padded original on failure.
This proves Section 1, conditional only on the indicated internal
printing lemmas, not on any new premise.

## 6. Consequences and limits for repeated exchange

Take the U,V convention of [the exact four-factor note](
alternating.md), now allowing the common bank size q=2^a to
grow. Let private bank bit lengths be l and b. Let t>=1 be
the number of alternating factors. Assign A at the input to
the first side and at the output to the last. For a fixed
transcript of the t-1 transferred symbols, each party's local
execution is independent of the other, giving a rectangle.
Discard empty rectangles. The product of the two incidence
sums is at most

    N q^(t-1).                                                   (5)

Indeed choose each side's own input and all its incoming
messages other than the initial register. This fixes that
side's execution, its outgoing messages and its final output;
the choices over both sides number exactly N q^(t-1). Each
charged incidence on a side is generated by such a choice.
This is a partition for actual deterministic executions, but
the algorithm only needs the product bound and no transcript.

Consequently (t-1)a + lambda n <= min(l,b) suffices for
**discovery** as well as printing. For Q137's first repeated
cut, t=4, this is min(l,b)>=3a+lambda n with *no restriction
on either multiplicity*. It is weaker in the exponent than
the supplied-list price min(l,b)>=a+lambda n, but handles
growing a and includes every pattern of collisions. For
q=8 and balanced private banks this permits linearly many
alternations. The fixed-q four-factor result instead recovers
the actual alternating format and needs no balance for that
reconstruction.

There are cases where the maximal list itself is huge. For
example take equal n/2-bit banks of size K, with n even, leave
the left input intact and toggle the last right bit exactly
when the left input equals the right input with its last bit
cleared. This is a permutation: the test ignores that last bit.
It has a polynomial positive spelling (compute the bitwise
differences by CNOT, use a mixed-controlled flip with a spare,
then undo). In the graph on diagonal left labels and unchanged
right labels, restrict to right strings ending in zero and the
corresponding left strings. This gives a K/2 by K/2 all-ones
matrix except its diagonal. Every nontrivial subset of those
left indices times the complementary right indices extends to
a maximal rectangle, and distinct subsets cannot have the same
extension. Yet the unchanged part is covered by inequality of
one bit of the left and the last-bit-cleared right string, using
both polarities, and the changed part by the individual left
indices. Both charges are O(n K). This example illustrates
the difference in hypotheses, not a separation from other
known compilers.

**First gap for discovery.** For a general cheap hidden cover W_L+W_R could
be close to N, and even with M=sqrt(N) inequality (4) can be
too expensive. It pairs each color with every opposite color.
There is no result here on discovering a near-optimal general
cover as a list.

### Single-cut limit from the new Q138 table condition

The [Q138](../rectangle-charts.md) draft appeared during this
work. Its Section 2 condition also rules out the more general
product-of-traces criterion here, even without passing through
a rectangle cover. This implication is independent of the Q138
construction of examples.

Indeed suppose at most H inputs give any prescribed output
difference at any fixed nonzero input difference. Take H>=1.
The sum of squared degrees on the active left labels counts
ordered input pairs with the same z,u. Equal points contribute
N. Otherwise the differences are zero on z and u, so there
are at most (R-1)(V-1) pairs of difference values contributing
at most H each. By Cauchy-Schwarz, and then interchanging sides,

    d_L >= N^2/(N+H R V),      d_R >= N^2/(N+H Z U).

Since (Z U)(R V)=N^2, multiplication gives

    d_L d_R >= N min(Z U,R V) / (1+H)^2
            >= N M^2 / (1+H)^2.

This already lower bounds the product in (2). For polynomial H
it exceeds the allowable N M 2^(-lambda n) even with polynomial
slack, uniformly over cuts. The same holds for any separate
bank renamings after the cut, which preserve the active counts.
For (1) alone one can also note W_L>=N/min(R,V), W_R>=N/min(Z,U),
so (1) implies each list charge <=N 2^(-lambda n).

Thus, subject to the example construction of Q138 (not audited
here), using this criterion on the whole endpoint in one of
those charts cannot suffice universally. This observation is
specific to the price certificate, not to all short programs.
The remaining unrestricted step would need, for example,
discovery of a sequence of cheap factors from the endpoint.
Cheapness of the individual factors of a supplied spelling
alone does not provide comparison.

## 7. Check

At 146675c with the role files, Python 3.14.4, standard library,
no randomness:

    python3 -B experiments/20261219-xio-direct/discovery-resume/check_weighted.py

[Script](check_weighted.py), [output](weighted-results.json).
Checked 65,518 centered counts, 113,664 signed residue tests,
the closure extension of the audit on 4,096 bipartite graphs,
and matching disjointness and the exact sum underlying (4) on
all 40,320 eight-point tables at Z=V=4, R=U=2. There were
1,276,416 false candidate pairs across those tables. These are
finite combinatorial and arithmetic checks, not implementations
of the entire Gram search or Q24 assembly.
