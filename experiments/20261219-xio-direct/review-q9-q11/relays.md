# Exact synthesis with losses at balanced joins

20 December 2026. **Keep, partial; internal proof.** [December B](../plan.md),
not a law on a uniform fiber. This gives another route from affine
frames to whole-word agreement. It spends the large output budget
twice: on expensive changes of coordinates and on growth in the
number of changes. It never needs a global minimum length, nor an
estimate of that length to within a gate. The general availability
of the joins is **unresolved**. No distributional premises.

## 1. Q41 check

**No blocking issue found** in [Q41](../shortening.md). These are
proof checks, not a rerun of the finite computations.

* If anything can be shortened, a minimum-length offending interval
  has both required flanks. After any accepted replacement the same
  reasoning applies anew. Left multiplication by the first
  involution gives the lower bound in (41.1). In the second scan
  the product of b x has distance at least m-1 and has that
  distance iff some minimum spelling begins with b. In particular
  this test depends on the product, not the current tie choice.
  The probe length s+1, the restart bound, conditional union bound
  for fresh trials and padding (including the five-letter identity
  at n=2) check out. On a missed call there is still a literal
  length decrease of one per accepted output step; the iteration
  and verification guards suffice. In the dictionary induction
  retaining just one witness loses nothing since a parent only
  sees the child product and length.
* In Section 5 the three affected outputs require three writes.
  In a putative two-write suffix implementation bit 0 is fixed
  throughout, and the other current wires are independent free
  coordinates conditional on it. No positive gate gives 1+x_0.
  For the full three-write candidate, 0 must be complemented;
  conditional on its present value all the other wires are still
  free. The increment of 2 must be the positive literal on 0
  before that complement and the increment of 1 the positive
  literal afterwards. This gives exactly D' A C in printed
  order, even with arbitrarily many additional wires. D' A has
  nonconstant increment on 1, unlike A B and its inverse; A C
  changes just 0 and 2, which no interval does. Inversion preserves
  the set of unchanged coordinates by substituting the image for
  the input. This excludes both possible binary parses, not the
  larger dictionaries. The proper prefix changes three outputs
  and the suffix bound above establishes criticality.

## 2. A table search with a much looser price

Positive NOT, CNOT and two-control Toffoli with the usual distinct
wires, products rightmost first. Fix the polynomial source bound
s=s(n), N=2^n. Use n>=4 in the construction. Write T for the
regular translation action on n bits. The affine frame of a
permutation F is equivalently the action

    T(F) = F^(-1) T F .

Indeed the normalizer of T consists of the affine maps: conjugating
translations induces an invertible linear change on their vectors;
apply the intertwining identity at zero. Thus this records precisely
the vertex of [frontiers](frontiers.md) Section 3, with no choice of
affine basis. We now also allow a **partial frame**: any free
elementary abelian action A on the N points. Its rank is log2 |A|.
It need not be a visible subgroup of any designated full frame.

For two actions let t(A,B) count rooted isomorphism types of the
graph on these points colored by the two lists of generators.
An isomorphism must preserve each color. A change of basis in
either list is harmless by expressing each color as a word. Use
the whole connected component of the root. Count by trying root
images and propagating all colors, in poly(N) work.

**Price lemma.** For a sequence from T to T(P), with each action
of rank >=r and t(A,B)<=2^(n-r) on each step, the exact cost for
even P is

    poly(n) (number of steps + 1) 2^(n-r).                       (R1)

This uses [Q26](../two-charts.md) Section 4, with the path convention
of [transport](../binary-route/transport.md) Section 6. To see the
fit, choose a numbering L_A by orbit and translation vector for
each action, with L_start=id and L_end=P, keeping separate copies
of identical actions as necessary. Use the actual induced bases
at the ends. For L_B L_A^(-1), take r-dimensional translation
subspaces of these two row actions. Pulled back to the original
points, the two-color-family graph has at most t(A,B) types since
we only deleted generators after basis changes. Thus (26.4), before
its final parity correction, costs poly(n) 2^(n-r) both in gates
and in points needing correction. These bounds in that proof do
not require evenness of an individual change of numbering. The
ideal permutations telescope; disagreement counts add under
composition by bijectivity. The produced gates are even, so use
the exact sparse even correction of [Q24](../orbit-copies.md)
Section 1 **once** at the end. Equivalently no parity of a private
numbering was prescribed. Even when T=T(P) require an edge between
the two copies, or synthesize the affine map directly. This proves
(R1); there is no allowance for an incorrect permutation on any
point.

For a reproducible example of a common dictionary, make expressions
of at most C n bits for a fixed C using ordinary gates, P, P^(-1)
and composition with fixed delimited syntax. For each resulting F
take T(F) and all subactions obtained by subsets of the ordinary
coordinate translations before conjugation. Always include two
end copies. One can add other entries from any fixed poly(N,s)
table algorithm on P and the public parameters; for example one
can include powers P^i with |i|<=N as individual expressions,
and words using such powers within the bit budget. Free actions
can be checked by listing their at most N elements from a proposed
basis of length <=n. These are **not** shortness requirements on
the actual output implementation of L_A. No circuit for L_A is
needed. Use no part of the supplied spelling for the dictionary.

## 3. Balanced joins instead of shortening

For specificity take

    k=floor(n/16),   H=ceil(log2(max(2,s))),
    b=floor(k/H),    f=2^b,
    r_j=5k-j b,      m_j=(2 f)^j,       0<=j<=H.

At level j a successful table P has a path in its dictionary
between the two end copies, with <=m_j steps meeting the price
lemma at r=r_j. Select a path deterministically by bounded
reachability and fixed ties, using the table only. For example,
allow stays and use exactly m_j layers. This is poly(N,s) even
at the largest bound. Rank and edge tests are explicit. The
compiler only runs the **last-level** search on the given P.
Earlier levels serve for the existence proof.

The identity and every single gate pass level zero eventually.
For a Toffoli, translations fixing both controls commute with it;
this puts a free common subgroup of rank n-2 in T and T(P).
These translations preserve every color, giving at most four
rooted types. Affine gates give one type.

Here is a sufficient **local join task**, with two positive ways
of satisfying it below. Pad a witnessing word to 2^H leaves by
identities and split by halves in execution order. At a join of
level j take the two selected successful child paths for P_1,P_2.
Pull the second back by P_1, i.e. conjugate every action A to
P_1^(-1) A P_1, and concatenate at T(P_1). The ends are now T
and T(P_2 P_1). Rooted counts are unchanged by this pullback.

    Replace this concatenation by a path in the dictionary of
    P_2 P_1. Allow up to f new steps per old step in aggregate.
    Ranks may drop to r_j and the allowed type count grows by f
    to 2^(n-r_j). The midpoint need not survive.                  (R2)

Only the existence of the replacement is needed. It suffices at
the nodes of one witnessing tree for each qualifying endpoint,
not for every spelling. Alternatively a proof on all successful
child pairs of corresponding source bounds suffices by considering
a lowest failing node. The join proof can use the factors; the
parent dictionary and actual decoder cannot. Induction uses
2 f m_(j-1)=m_j. In particular at the root

    r_H >= 4k,      m_H <= 2^(H+k),
    (R1) <= poly(n,s) 2^(n-3k).

Use eventual public length 2^(n-2k)+6, increasing for the finite
prefix to cover s+6, verifying and falling back to the original
if needed. Use NOT pairs and the Q41 five-letter identity, and
Q41's n=0,1 conventions. On all successful endpoints the entire
output is deterministic from P, including padding. Repeated calls
therefore give gap zero even given both input words. This also
holds if the search succeeds without a known witnessing tree.

Thus the multiplicative loss at **each** scale can be as large as
2^floor(k/H), paid both in count of steps and in price per step.
For polynomial s the useful exponent in f is of order at least
n/log(n+2). Paying this separately at every leaf of a sequential
scan would not give the stated bound. This is an upper-bound
construction, not a claim about a minimum-cost word.

## 4. Two concrete join rules

**Changing the actions.** For an old edge (A,B), suppose the
generators of each endpoint of a proposed new edge act by words in
the old colors. The words must be the same across all points,
although different new colors can have different words. The new
rooted count is <=t(A,B): the rooted isomorphism intertwines the
new colors and restricts to the reachable new component. One may
first relabel the old edge by any *common* bijection. It is also
enough that each new color stay within old components and commute
with every color-preserving isomorphism between them, including
automorphisms. This last version can be tested using the same
root-image scans, without searching words in a large group.

In particular one can replace old vertices by **different**
subactions of rank >=r_j found in the parent dictionary. They need
not be restrictions to the same directions at consecutive places.
More generally use a chain of parent edges as above for each old
edge, splicing at common parent vertices. At an interior old vertex
it suffices that the two incident edges can use **different**
subactions of that vertex. Connect these directly: they commute
with the old action of rank >=r_(j-1), so the vertex bridge has
<=2^(n-r_(j-1)) types. The old action need never be listed by
the parent. Charge the extra bridge in (R2). The same proof works
if the two new choices merely centralize a common free action of
rank >=r_j. This uses rooted counts, not a claim that the two
subactions themselves intersect.

**Removing a full frame.** For full frames U,V let

    D(U,V)=n-rank(U intersect V).

This obeys the triangle inequality by intersecting the two
subspaces in the middle frame. Moreover for a partial action A
let e(U,A)=n-rank(C_U(A)), where C_U(A) consists of the translations
in U commuting with every generator of A. Then

    log2 t(A,B) <= D(U,V) + e(U,A) + e(V,B).                     (R3)

Indeed in U intersect V the two centralizer constraints together
cost at most the sum of their codimensions. The remaining free
translations carry roots to isomorphic roots. This argument also
works when that sum makes the bound trivial. In particular a
stretch of full frames can be removed between two retained
partial actions whenever the sum of its D increments, plus the
two endpoint losses, is <=n-r_j. For a direct check at a single
full middle action M one has

    t(A,B) <= t(A,M) t(M,B).

The colored graph including M is transitive on its points by
paths. A rooted isomorphism is a permutation commuting with the
regular elementary abelian M, hence a member of M (determined by
the image of one point). Therefore t(A,M)=2^e(M,A), and likewise
for B; apply (R3) with U=V=M. In particular even with neither side
given an explicit spanning basis of the other's preserved
directions, a cheap omitted junction can still be certified.

## 5. Whole-path consequence without a balanced tree

Here is a more direct application of (R3). In any witnessing
execution take any number of checkpoints with partial products
F_i, including the ends. At each internal point it suffices to
have an action A_i in the **final endpoint dictionary** of rank
>=4k such that

    2 t_i + e(T(F_i),A_i) + e(T(F_(i+1)),A_(i+1)) <= n-4k,       (R4)

for every gap i, with t_i the gap's Toffoli count. Use end actions
T and T(P). Indeed a single Toffoli costs at most two in D and
affine operations cost zero. Then (R3) certifies each edge with
the stated slack. Use the final search with threshold 4k here
(one may always relax r_H to 4k) and at most m_H steps. The
polynomial number of gaps for an s-gate execution fits. This is
a sufficient theorem for **every spelling** of such an endpoint;
the compiler is not given these checkpoints.

For example any dictionary action A_i contained in T(F_i) has
zero loss, even a rank-4k subaction. Neighboring such subactions
can be disjoint; no full frame need be supplied by the dictionary.
More generally in F_i-coordinates the visible action may permute
the first d_i bits and translate the remaining bits by offsets
depending on the first d_i. Then e<=d_i, with no bound on
the complexity of those functions. Different hidden linear
coordinates can witness this at every checkpoint. Thus (R4)
allows many changes of those coordinates, not only one middle
factor and not only paths close in a count of literal rewrites.
This is a loss calculation for the chart search of
[transport](../binary-route/transport.md), not a claim that the
general idea of searching paths of charts is new.

## 6. Pooling the slack (stronger version)

In fact use one integer budget. On the same dictionary charge

    w(A,B) = t(A,B) + 2^(n-min(rank A,rank B)).

Apply (26.4) with r the minimum rank separately per edge, as
in Section 2; retain the **sum**, not a maximum. Different
r's at an internal vertex pose no problem: L_A is fixed, and each
application uses translation subspaces in those fixed coordinates.
The total price, including the one final correction, is at most
poly(n) times the sum. One may discard ranks below 3 since they
cannot fit the final budget eventually.

Using the same H,k,b,f as before, put

    B_0 = 2^(n-5k+1),         B_j = (2 f^2)^j B_0.

Test reachability at total weight <=B_j by dynamic programming
on the integer budget (positive weights); no need to identify the
least weight. The end copies are distinct and a transition must
be taken. Work is bounded poly(N,s), since

    B_H <= 2^(n-3k+1+H).

Use the same public padding eventually. This single final test
subsumes (R1)-(R4) at the displayed final limits, including r=4k
with m_H steps. Every level-j path of Section 3 has cost
<=2 m_j 2^(n-r_j) = B_j. The weighted induction only requires
that two successful level-(j-1) paths can be replaced at cost
<=B_j. For instance charging at most f^2 times their combined
actual cost suffices. **No comparison with the global minimum
length enters the budget recurrence.** A splice more expensive
than its two incident edges can use unrelated savings elsewhere.
When using the weighted induction select the child witnesses by
the weighted rule too, or prove the replacement on some successful
children. The algorithm uses just the final test, not the children.

One explicit rounding bound illustrates the difference. Suppose
a stretch consists of full frames U_i, with each neighboring
pair charged its actual weight. Write D_i=D(U_i,U_(i+1)).
The old weights are 2^D_i + 1 by the middle-frame calculation.
Round the internal U_i independently to parent actions A_i of
rank a_i, and put e_i=e(U_i,A_i); keep the two ends unchanged.
By (R3) the new cost on this stretch is at most

    sum_i [2^(D_i + e_i + e_(i+1)) + 2^(n-min(a_i,a_(i+1)))].

Thus e_i<=b-1 and n-min(a_i,a_(i+1))<=D_i+2b-1 on each
edge suffice for factor f^2 eventually. More generally the sum
alone suffices. One can first skip frames by (R3), or connect
different choices at one junction as in Section 4, paying their
actual additional weight. This does not apply the multiplicative
middle-frame inequality across an arbitrary partial action:
there the point orbit of the middle action need not be the whole
set.

**Remaining issue.** The actual bottleneck is supplying sufficiently
many parent-visible actions. Neither (R2) nor (R4) is established
for arbitrary polynomial-size descriptions. In particular the
child computation does not license adding its midpoint to a
parent dictionary generated from the endpoint alone. The extra
length pays for losses of ranks, increases of type counts, and
additional steps, but does not by itself prove visibility.
