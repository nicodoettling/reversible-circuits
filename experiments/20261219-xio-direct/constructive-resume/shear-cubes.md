# Q184: weak fitting with three arbitrary overlapping linear views

Role 2 on 146675c with direct drafts.
[Q184](../uniform-shear.md), [parameters, audit and another
algorithm](shear-audit.md). **Unconditional algorithm, partial
utility.** Unlike fitting translation differences to high
accuracy, this can start with weak signed agreement. It
does not require a decomposition of the answer table or any
special behavior of a learner on different spellings.

Use a=1 in Q184 and put w=k-4r. Form the sign table F of
the actual output bit on all n inputs, or instead the sign
of the shift on the n-1 control bits and XOR t back at the
end. The discussion applies to either table, on m bits.
Try a deterministic poly(N)-sized list of triples of linear
observations A_1,A_2,A_3 on those m bits, each of rank <=w.
Affine offsets can be absorbed in unknown functions of a view.
Include e.g. **all** triples of sets of at most w coordinates,
allowing overlap. The guarantee also covers arbitrary triples
of linear maps supplied by a table-only list, even when there
is no basis making all three coordinate projections. The
list need not be included with the answer.

An atom is any sign table

    G(x)=g_1(A_1 x) g_2(A_2 x) g_3(A_3 x)

for a tried triple. The functions g_i are completely unknown.
Allow a real test H bounded in absolute value by 1, any
linear combination of atoms of total absolute coefficient
weight <=2^d. The combination need not be supplied and
can mix triples. **If** <F,H> >=4 sqrt(rho) for some such
test, the algorithm below gives an actual formula with
absolute uniform signed correlation >=2 rho at size
<=L-2, in bounded poly(N) time. Inner products are uniform
means. No such input guarantee is needed just to run it.

For example H can be **any unknown Boolean postprocessing**
(in sign convention) of three messages of total length
<=2d bits, one arbitrary message from each view. Expand
the postprocessing in parity characters of the message
bits. On the full message cube these characters are
orthonormal by cancellation on any differing bit; by
dimension they form a basis. Squared coefficient sum is
one and absolute sum <=2^d by Cauchy. On substitution
each character is an atom, regardless of the actual
message distribution. This use does not pay 2^w for
every possible message tuple or seek a particular
decomposition. The messages here are arbitrary functions
of whole views, not literal subsets of 2d input bits.

## 1. Conditional cube law

For one triple take a uniform solution in the binary
vector space of eight inputs x_S indexed by subsets of
{1,2,3}, constrained by

    A_i x_S = A_i x_(S union {i})   for i outside S.             (1)

Do **not** insist the vertices form an ordinary affine
parallelepiped. For any real table Z,

    E product_S Z(x_S) >= (E Z)^8.                              (2)

Indeed split into the two faces perpendicular to the last
direction. A face is a solution of (1) with that direction
omitted; the two faces must have the same vector of all
last-view observations at corresponding vertices. This
map on a face is linear, so its nonempty fibers all have
equal size. Thus the first face is uniform, and given its
observation vector the two faces are independent uniform
on that fiber. The mean is the mean of a square of a
conditional expectation, at least the square of the
one-face product mean. Iterate to the single point. This
includes redundant and zero observations.

For a signed table Z and any atom G for this triple apply
(2) to ZG. Each factor g_i occurs in identical pairs
along the i edges, so

    E product_S Z(x_S) >= <Z,G>^8.                             (3)

The marginal of the root x_empty is uniform by the
constant-tuple solution. What matters next is realizing
all **other** inputs in this conditional law with few
variable bits, with no supplied values of the g_i.

## 2. Simultaneous low-rank completion

There are explicitly computable linear operators P_S
such that P_empty=identity, (P_S x)_S satisfies (1)
for every x, and

    rank(P_S) <= w+1     for S nonempty.                        (4)

Here is a direct construction over the binary field.
In the dual of the input take the three row spaces
U_i of the observations. Split off common one-dimensional
pieces as follows. If a nonzero vector v is outside
the sum of those U_i **not containing** v, choose a
linear functional taking v to 1 and killing that sum.
Decompose the ambient dual into the line of v and
the functional's kernel. Each U_i splits as well:
the noncontaining ones lie entirely inside the kernel,
and in the others one may subtract the v coordinate.
Record which spaces contained v and continue within
the remaining kernel. This can even be done by scanning
all 2^m vectors at each step.

At termination the three remaining spaces have zero
common intersection and in fact zero pairwise intersections:
a nonzero vector in two but not the third could be
split off. They span the remaining dual, since a vector
outside their sum would also split off. Each space is
contained in the sum of the other two by the same test.
Thus every pair sums directly to that dual. Relative
to the first two, the third is the graph of a linear
isomorphism. Choose matching bases. The dual decomposes
into planes in which the three observed lines correspond
to x, y, x+y on the primal two-bit input. In the first
pieces an observed line corresponds simply to one bit
read by a specified subset of the views. These are
ordinary changes of bases, so preserving the observations
in the pieces preserves each original A_i.

On a one-bit piece read by the subset T, take the
output bit at S to be the original if S is contained
in T, zero otherwise. For a plane use this table:

    empty : (x,y)              12 : (y,x)
    1     : (x,x)              13 : (0,0)
    2     : (y,y)              23 : (x+y,x+y)
    3     : (0,x+y)           123 : (x+y,0).

The first coordinate agrees across every 1-edge, the
second across every 2-edge, and the sum across every
3-edge. Each singleton and the triple has rank one;
the three pair ranks are 2,0,1. Cycle the roles of the
three views between successive planes, using the
appropriate basis on each (any two lines are independent
and the third is their sum). In each full group of three
planes every pair now has rank three; with one or two
planes left over its rank is at most the number of such
planes plus one. For nonempty S, one-bit contributions
count only pieces present in **all** views indexed by S,
and each plane contributes one to the rank of each
original view. Summing proves (4). A construction keeping
the same high-rank pair on every plane would not justify
this additive one-bit overhead.

Consequently to sample conditional on root x, take the
tuple (P_S x+b_S)_S with b uniform in the solution
space of (1) with zero root. This is a translate of
the kernel, thus exactly uniform conditional on x.
Enumerating all b costs at most N^7. For fixed b every
nonroot Z(P_S x+b_S) is a lookup on <=w+1 linear bits
of x. The calculation does not condition individual
vertices separately and does not substitute a low-rank
tuple for the uniform cube without the random offset.

## 3. Preserve a weak score without an eighth-power utility loss

Let s be a score table initially zero and clipped to [-1,1].
Set Z=(F-s)/2 in [-1,1]. For all triples and offsets b from
Section 2, the product on the seven nonroot vertices has
conditional expectation in [-1,1] over b. By (3), if an
atom satisfies |<Z,G>|>=2^(-2d), some fixed b gives a
product whose correlation with Z is >=2^(-16d). Each of the
seven lookup tables may be replaced by a sign table without
losing that bound: threshold at an independent uniform real
in [-1,1] for each table, common across its entries. The
resulting sign at an entry has expectation its old value.
Enumerate all seven threshold intervals by sorting actual
entries. The product sign D thereby found is literally an
XOR of seven lookup bits up to convention. These are fresh
lookups on **values** of the residual table, not references
to the formulas for previous steps.

Set eta=2^(-16d). While a D with <Z,D> >= eta can be found,
add eta D to s then clip to [-1,1]. The potential ||F-s||^2
drops by at least 3 eta^2 at each step, by expansion and
projection. The total step count is <=2^(32d). The
terminal table satisfies

    |<F-s,G>| <= 2 * 2^(-2d)  for every atom G.

All quantities are dyadics of O(n) bits. Even direct searches
through triples, offsets, threshold intervals and inputs
at every step are poly(N). Negative correlation with H
can be handled by replacing H by -H in the proof. If H
satisfies the stated condition, then

    ||s|| >= <s,H> >= 4 sqrt(rho)-2 rho >= 2 sqrt(rho).

Since ||F-s||^2<=1, we have <F,s> >= ||s||^2/2 >= 2 rho.
A common uniform threshold for s in [-1,1] has this mean
signed score. Choose the best threshold by scanning the
table, with deterministic ties. This proves the claimed
utility from a weak agreement, rather than an eighth-power
utility that might be too small.

To print that last threshold, use the min-of-cumulative-sums
identity of [the signed learner](slice-issuer.md) Section 2.3.
Specifically subtract each running untruncated sum from the
current value. The adjusted operation is just clip to the
interval [-1,1] translated by minus that sum. The final
adjusted value is the maximum over starting indices i of
the minimum of the adjusted lower endpoint at i and all
later adjusted upper endpoints, using 0 at time zero as
the first lower endpoint. Add back the last untruncated
sum. A zero-step computation is constant.

For a steps all running sums use parallel carry-save
reduction of O(n)-bit signed values, then a balanced
generate-and-propagate carry formula for the last two
values. A full adder needs at most 5 binary gate levels
with XOR available, and at most 2 log2(a+2)+O(1) rounds
of triple reduction suffice (the excess over two shrinks
by 2/3). Each of the two extrema uses parallel comparisons,
an AND tree to select each first winner, and an OR tree
to emit bits. Thus 100 log2(a+2)+O(log n) levels suffice
above the lookup bits, including the final threshold.
After unfolding, each leaf costs poly(n) 2^(w+1) nodes by
a multiplexer tree with linear-form inputs. The total
log price is <= w+1+3200d+O(log n), strictly below
k-3r since 4096d<=r and w=k-4r. This fits L-2 including
the optional XOR of t. Use explicit size caps and the
earlier finite conventions. The whole formula, down to
the lookups and all deterministic ties, is table-only.

## 4. Limits

This result also applies directly to any individual scalar
Q135 question on its live variables. Even there the
observations cost w bits **each**, not w bits in union.
The proof permits genuine nonlinear postprocessing of the
three messages. It does not show high correlation for
every uniform short shear or for every original source on
the mask distribution. In particular arbitrary unknown
linear observations are not a polynomial-in-N list, and
enumerating all small source spellings is not used. Neither
the comparison of a generic functional compressor nor its
accuracy is assumed.
