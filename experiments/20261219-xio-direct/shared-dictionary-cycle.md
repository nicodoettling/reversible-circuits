# Q238. One random product on the full address space

21 December 2026 on 146675c with direct drafts.
[Q237](one-block-law.md), [bilinear frame](constructive-resume/bilinear-bottom.md)
Sections 2,5-7, [shorter upper parameters](
constructive-resume/absorbed-bottom.md) Section 3, second option,
[stopped terms](constructive-resume/report.md) Sections 4-5.
**Author conditional reduction. No base issuer is assumed as a
hardness premise or constructed here.**

This is an alternative to Q159-Q160 and Q228-Q237. Do not feed
the resulting signed expression into the many short calls of Q237.
Instead replace the whole sequence of seven-vertex cycles below
the top complete graph by the construction here. The terminal
task has **one block, one product and constant comparison and
utility budgets**. No repeated y axis, conditional matrix law,
simultaneous short-block obligation or short-call gap multiplier.
The trade is one quadratic term in place of Q237's purely linear
expression, and a wide dictionary. The group task is on fresh
independent uniform bits except for independent scalar noise.

As throughout, B concerns every fixed polynomial source bound
on n-wire positive NOT/CNOT/Toffoli words (distinct wires,
rightmost gate first), N=2^n, bounded poly(N) generation, exact
same-wire permutation on every tape and one length
Theta(N^(1-eps)), constant eps>0. Compare complete words with
both equivalent inputs given even at unequal lengths, nonuniform
poly(N) tests and poly(N) fresh calls, with negligible gap in N.
This note addresses the missing scalar stage, not external
certification of the complete stack.

## 1. Base target

Use the bilinear frame at n/4<=h<=n-3 with

    b=ceil(h/2), I=2^floor(h/2), J=2^b, M=E L=2^(b+o(n)),
    W=2^floor(b/64), a=M/W, k=2^(2 floor(b/8)), delta=1/sqrt(k),
    v=floor(b/65536), T=2^v, l=T^2, r=T^3, C=2^100.

Here k is the dimension of new cycle edges, not the frame
parameter. All addresses are binary coordinates in [M];
products of tables below are pointwise over F2. Use sufficiently
large n, so k<a, l|r|I and W^2|M. For one group take

    A,B,D independent uniform M by a matrices.
    For each of l slots independently:
       u,v0,w independent uniform a-bit vectors;
       e0,e1 independent length-M iid rate-delta vectors;
       Z = (A u)(B v0) + D w + e0 + e1.                       (238.1)

A positive Real receives the matrices, all records (u,v0,w)
and all Z. A positive Delete receives the same data but one
designated record is replaced by zero. It may be told the
index i, unlike Real. It must be total on arbitrary supplied
Z_i. Both have bounded polynomial work. Require for each i:

* Absolute Boolean gap <=1/(64 C) for the whole publication
  given the entire trial, including the actual coefficients
  and both individual noise tapes, at enlarged poly(N) sizes.
* Honest probability <=1/(64 C) of >M/T errors in the output
  at i. No correctness condition is imposed on Delete.
* A fixed Q228 Section 4 addressed schedule, poly(n) M/T global
  and poly(n) T group alternatives counting all fields, copies,
  selections and dummy cases. Global controls must be common
  across the I physical rows, computable from shared data
  (in particular A,B,D) or generated explicitly for that purpose;
  l copies of a full group table are not one control. Use
  private independent group coins given the common matrices.
  Any additional setup used by the groups must be available
  with its joint law in the compared view, or be independent
  postprocessing. No hidden cross-group master is allowed.
  There are T groups per subbank.

These are sufficient algorithm specifications, not assumptions.
Averaging over uniform i is also sufficient using a fresh
uniform cyclic shift within each group as in the bilinear frame.
The proofs below use this comparison only on its full original
distribution. There is no comparison conditional on a prescribed
matrix. Different groups share the same matrices but are otherwise
independent at the base. The other groups and their outputs
can be generated given the challenged group and matrices.

## 2. A new domain for the existing pointwise comparison

Height i counts up from the base. Put

    m0=ceil(log2(12n)),   f=64,   P=31 f=1984,
    d_i=a-2 i k,          0<=i<=m0.

All d_i are positive eventually. At any positive height i the
public input includes q_i pairs A_s,B_s of arbitrary M by a
matrices and a public M by d_i matrix D. They are the **same
for the whole batch**. Each row has its own arbitrary private
vectors. Its function is

    sum_(s=1)^q_i (A_s u_s)(B_s v_s) + D w.                    (238.2)

There is no independence requirement at a positive height.
At the top use the frame and complete graph of bilinear bottom
Section 6 with the second option from absorbed bottom Section 3,
before the first cycle. In that option the linear part has at
most E k_up^2+(K-1)k_up columns, with k_up=2^(2 floor(b/20)),
K=2^(2 ceil(log2(log2(n+4)))+1)-1. Pad by zeros to d_m0.
There are at most q_m0=(14+K-1)n tile products. For one lane
of tile products make A_s the public lookup of (tile,x) and
B_s that of (tile,y): each row has a single one. Concatenate
the left entries into u_s and the right into v_s in that order.
This gives (238.2) with exactly a coordinates on each side.
Even repeated lookup matrices have separate positions. Keep
the original fixed matrices of the top frame and complete-graph
edges for their ordinary comparisons. The top translation uses
the actual supplied factors and does not synthesize a spelling
from its table.

For 2<=i<=m0, let h_i=n for i>floor(m0/2), and h_i=16
otherwise. Set

    q_(i-1) = ceil(q_i/f) + 2 h_i.

In the upper half q_i=O(n) after ceil(log_64(13+K))
divisions, hence at the midpoint: K=polylog(n), and iterating
ceil(x/64)<=x/64+1 sums a geometric series. In the lower
half q_1 <= O(n) 64^(-(floor(m0/2)-1)) + 33*64/63 < 64
eventually. The last step i=1 uses no tile representation
of new noise and has q_0=1. The ranks are deterministic
layout parameters, not estimated from the data.

## 3. Honest cycle and all-tape identity

Use one simple ring of P vertices divided into f consecutive
groups of 31 vertices. These groups are unrelated to the
physical groups of l rows. Assign the q_i product positions
to the f groups in order, at most ceil(q_i/f) each. Pad with
zero products to this capacity. Give the affine term to just
the first group, using a matrix and vectors of zeros in the
other groups. In each group independently identify the
vertices with the 31 nonzero points of F2^5.

For **each scalar entry** of each assigned public matrix,
including all zeros, use an independent uniform linear form
of the five variables plus that entry as constant. Use the
31 evaluations as the child matrix entries for **all rows**
at those vertices. Independently share each private vector
entry for each row in the same manner with separate coins.
This sharing of the address lookups as well as of their
coefficients is important. A matrix-vector entry now has
degree at most two and a product has degree at most four.
The sum over the full five-cube vanishes for each monomial:
some variable is absent. Thus summing over the other 31
points returns exactly the parent value. Summing the groups
recovers (238.2). This works with arbitrary matrices, zeros,
dependent columns and repeated original factors.

Each edge additionally has an independent uniform M by k
matrix G common to all rows. For each row draw an independent
uniform k-vector s and iid rate-delta noise e. Add Gs+e',
with the **same** tapes at the two ends of the edge. Append
the two incident G matrices to the child affine dictionary
and the two s vectors to its private affine vector. This is
why d_(i-1)=d_i+2k. Use the following common capped e':

* For i>=2 keep e on each W by W tile unless the tile has
  more than h_i hits; on such tiles put zero. Encode this
  string by h_i products of the public one-hot lookups of
  Section 2. In each tile use one pair of unit vectors per
  hit in lexicographic order, zero pairs for unused lanes.
  This realizes e' at every address. The lookup matrices
  themselves are fixed independent of the hit positions.
* For i=1 keep e unless its total weight exceeds M/(8T),
  in which case put the whole e' to zero. Do not factor
  this final noise. The single product and the concatenated
  D and w, with the two e' added, are the base call.

Every edge cancels in the XOR for all possible caps. All
readings at a node are the XOR of its P recursively issued
calls. Intermediate inputs and factorizations are private,
except for the fixed shared information explicitly counted.
The base always checks against the actual capped table:
use the canonical list of up to M/T exceptions, or the
clear computation of (238.1) with capped error lists at
overflow. Only the proof's Delete uses a designated dummy
on overflow, never Real. No claimed success event is needed
for the functional identity.

## 4. Input law and comparisons at the bottom

Fix any parent at height one. Given the parent, each child
has precisely (238.1) before the final noise caps. Uniform
nonzero evaluation of a random linear form masks each
constant, with independent choices even for repeated entries.
The last 2k columns of D and last 2k entries of w are the
two independent edge contributions. They are fair and
independent of all earlier columns. When retaining caps,
couple all I rows on each of its two incident edges.
The probability that a cap anywhere differs from the iid
trial is at most

    2 I (8 exp(1) T delta)^(M/(8T)) = 2^(-Omega(n^2))

eventually, by the union bound on subsets at the threshold.
In the iid comparison use the same fixed-size correction and
dummy postprocessing; a padding default handles any oversized
clear list on that hypothetical law. On capped data the two
lists always fit. Thus the corrected base difference in
[-1,1] tests costs at most

    b_0 <= 2 (1/(64 C)+1/(64 C)) + 2^(-Omega(n^2)) <= 1/(4 C).

In the comparison with the dummy on both sides, postprocess
using the supplied actual answers, other true records and
noise. Changing only the designated dummy back to Real's
clear fallback costs its honest overflow probability. No
union over groups is applied to either constant. This gives
a positive, bounded base simulation on arbitrary tables.

At two nonadjacent vertices the full input batches are
independent even at fixed parent matrices and fixed records.
If the two lie in one group, distinct nonzero five-bit
points have rank two, giving independent fair evaluations
for every entry. Different groups have separate randomness.
The incident edge sets are disjoint. To complete from the
two supplied trials, fill the remaining free linear
coefficients uniformly and solve for one or two pivots
per scalar entry; use the supplied edge columns and vectors
also at their other ends. This needs the true input tapes
of the compared vertices, not their private issuance coins.
One cap may be implemented by retaining the raw noise and
its deterministic capped version. The completion uses that
same value, not a resampled noise. This also establishes
one-vertex completion. The single-group comparison inside
Section 1 is enlarged to this whole-batch comparison first.

## 5. Why sharing the public inputs is legitimate

Use the signed proof of stopped terms cited above. Keep the
public parent matrices **unchanged** on the dummy side.
The dummy replaces only the target row's private vectors
by zeros and shifts the requested table at one simulated
vertex by the supplied parent answer. All child public
matrices and companion inputs are generated honestly,
including in the dummy trial. A simulator can use them
but gets no target private data besides its requested table.

At a node choose two nonadjacent vertices, say 0 and 2.
Use the three proof terms simulating {0}, {2}, {0,2}
respectively, with signs +,+,-. Add the shift at 0 in the
last term. These are signed proof expressions at positive
heights only. The actual issuer uses solely the honest
expansion of Section 3.

For precision, expand every other honest child as its
simulation at the genuine child argument plus their
difference. Stop at two nonadjacent differences as in
the cited proof. Completed branches have an exposed set
E0 of zero, one or two adjacent vertices. Three facts
suffice here:

1. All public matrices and companion inputs can be retained
   in completed branches. Even given them the exposed
   target **private** evaluations have the same joint law
   on either parent, by independent per-row sharing at
   rank at most two per group. The edge vectors and errors
   are independent across edges, with one shared tape for
   any doubly exposed edge. Deterministic lookup matrices
   introduced to encode an error have no entries depending
   on that error. The dummy and genuine exposed laws agree.
   The combined coefficient of this set in the dummy
   expansion is one since 0 and 2 cannot both be exposed.
2. The unexposed vertices are connected, including across
   the 31-point boundaries. For a tree edge of this
   connected graph, both simulators use the target edge
   only through its table contribution. Undo the cap on
   that edge by coupling. Replace the response by fair by
   the same ordinary M-row binary decision premise as Q160
   at k, delta, with a fresh uniform matrix and secret.
   Use the supplied matrix as G and regenerate its two
   public occurrences, all companion uses and any further
   sharings of these public matrices. The response is used
   at both ends of this edge. No target s, e or tile factors
   on the switched edge occur elsewhere. In particular
   comparisons are not conditioned on a fixed G, nor is
   this change made on any edge incident to an exposure.
   Even if a retained table of a public sharing later
   reveals G, the ordinary comparison includes G already.
3. Uniform tree contributions yield exactly uniform
   surviving arguments with XOR equal to the true parent
   answer plus the exposed tables, also on the shifted
   dummy side. This follows by assigning tree variables
   from leaves to root. The remaining target contributions
   may be discarded, since the total is fixed. Completed
   terms consequently cancel up to the tree switches.

At a stop there are at most three differences. At height
one take the two independent batches from Section 4, with
the rest of the computation inside the test, expanding
a possible third difference into two bounded branches. At
higher heights fix all sharing and apply pointwise bounds.
For the arbitrary-table estimate, separate the second
term and combine the first and third to put a shifted
simulation beside one genuine difference. Use single-
vertex completion beside a positive shifted simulator
at height one and pointwise bounds above it. This is
why the new terminal issue is required to be positive.
Nowhere do we need to sample from a product of signed
simulations over the M/W columns of Q237.

## 6. Constants with a long but fixed ring

Let A_i be the absolute list length, L_i the arbitrary-table
bound and b_i the genuine difference bound for [-1,1] tests
as in stopped terms Section 4. Take A_0=L_0=1. Write eta
for the ordinary enlarged gap. At labels i>=2 the cap cost
per target edge in Boolean probability is at most

    zeta_i = (M/W^2) (W^2 delta)^(h_i+1).

Indeed any h_i+1 specified hits occur independently. With
W^2 delta<=2^(-3b/32+1), the upper half has zeta_i bounded
by 2^(-Omega(n^2)) and the lower half by
2^(-20b/32+o(n)). Use Section 4's bound for zeta_1.
The latter singly exponential lower-half estimate is NOT
claimed negligible in N.

Use the signed product lemma in stopped terms Section 4
with additive slack sigma_(i-1). Induct with L_j<=1+2/C,
not with the coarse value 2 in a power P. Thus L_j^P<2.
A stop above the base pays the two b factors, at most
one other difference of bound 1+L_j<3 and at most P
simulation factors; its cost is <=6 b_j^2+sigma_j.
At the first step the bound 2(b_0^2+sigma_0) suffices.
There are at most 4P(1+2P) stops over the four expressions
and at most 4(1+2P) completed sets with <=P tree switches
each, paying <=(1+A_j)^P per switched signed expression.
For P=1984 all these constants fit C=2^100. Therefore

    A_(j+1) <= 3 A_j^2,
    L_(j+1) <= L_j (1+b_j) + sigma_j,
    b_(j+1) <= C [ b_j^2 + sigma_j
                     + (1+A_j)^P (eta + 2 zeta_(j+1)) ].

Take x_j=2^(-2^j)/(2C), x_(j+1)/(8C)<=sigma_j<=x_(j+1)/(4C)
dyadic. Then C x_j^2=x_(j+1)/2. Since A_j<=3^(2^j-1),
for a lower-half step j+1<=floor(m0/2) the log of the
list multiplier and of 1/x_(j+1) is O_P(sqrt(n)); the
singly exponential cap bound suffices. For higher steps
the multiplier and target inverse gap are polynomial in N
and the cap error is negligible. The ordinary term is
negligible at the enlarged sizes since N is polynomial
in k with fixed exponent. Thus the last term including
C fits x_(j+1)/4 eventually. This proves b_j<=x_j;
the arbitrary bound holds simultaneously since
exp(sum_j (x_j+sigma_j))<=1+2/C. At the top b_m0<=N^(-12)
and A_m0<=N^40. A constant number <=P of factors in each
product costs 2^O_P(2^j) enlargement on test size plus a
common polynomial work bound per step, by the cited
product lemma. Their product over heights is 2^O_P(n),
still polynomial in N. The algorithm never draws a signed
sample.

## 7. Physical count and limit of this transfer

Every upper sharing is polynomial private work. There are
P^m0=poly(n) leaves per top vertex. Even the fresh M by a
matrices on a polynomial number of branches fit the private
poly(N) bound. All three global base matrices cost 3Ma
bits per leaf, and their prescribed columns use 3a global
alternatives up to polynomial factors. A clear row uses
three selected long parities and one multiplication,
plus the two capped lists. They fit poly(n) M/T global
since a=M/W, W>=T^1024; XOR in the prescribed five-state
layout uses the same fixed parity rule as Q228. No public
lookup of a whole fresh matrix per physical row is being
charged as a single column. Using the Section 1 prices
including fallback and copies, the Section 7 accounting
of bilinear bottom gives

    2^o(n) [(I+J) M/T + (I/r)(r+J) T^2] <= 2^(h-v+o(n)).

At the top the channels are pointwise for any fixed
(238.2), including padded zeros in a fresh edge input.
Thus the separate single-accumulator proof of bilinear
bottom Section 6 can retain the original upper dictionary
and its usual edge port and fresh stream. It does NOT use
(238.1) as a generator. Its ordinary inputs remain at
k_up, with the original negligible caps, not the low-height
16 caps. The frame, accumulator, array, outer analytic
shuffle and ordinary inputs are separate dependencies.
If all pass and the base target is met, the same conditional
xi=1/(4*65536), eps=xi/[144(8+xi)] follow. No part of
this note certifies that stack independently.

**First open operation.** Produce the positive issuer and
deletion comparison of Section 1. The quadratic answer
is a single product of *two global linear forms*, not an
arbitrary quadratic tensor. The width a is too large to
print an a by a array for each row under this accounting.
The modest constant comparison target does not by itself
give an algorithm.

## 8. Checks and related constructions

On 146675c with direct drafts, Python 3.14.4, no seeds or dependencies:

    python3 -B experiments/20261219-xio-direct/check_shared_dictionary_cycle.py

[Results](shared-dictionary-cycle-results.json). The check covers
all 16777216 ordered four-form products on five variables (grouping
identical pair functions), 930 two-point laws with fixed constant,
3969 completed exposure sets on the ring, the rank recurrence at
four sizes and 1048576 small affine concatenations. This checks
forward algebra, not the asymptotic induction or any security claim.

[Direct audit](constructive-resume/q238-audit.md) confirms the
counts, stopping argument and the conditional scope of the main
schedule. [Role 2](constructive-resume/cube-cycle.md) gives a separate
248-vertex schedule with different cap dimensions near the
bottom; do not transplant its rank-three cap into this schedule.
[Role 1](discovery-resume/terminal-frame.md) independently
analyzes the larger ring and a common dictionary with a
narrower affine input; [the shear version](
discovery-resume/terminal-shears.md) works at these equal
widths too. [Q239](one-multiplexer.md) uses that change
of inputs and gives two forms of a sufficient issuer task.
