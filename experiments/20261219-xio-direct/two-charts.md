# Q26. Direct synthesis with two sets of translations

20 December 2026. **Author result, unconditional, restricted.**
Use the [December B](plan.md) model. No scalar issuer, shuffle,
pinned probe, phase reconstruction or auxiliary random experiment
is involved. This applies the internal symmetries of [Q25](rooted-types.md)
directly to the supplied permutation, not to a family of derived
involutions. Sections 1-3 are a first proof. **Section 4 supersedes
their dimensions and length tradeoff** and does not require the
odd-order theorem. **Section 5 gives an actual count guarantee**
when the two outside segments have a bounded number of controls.
The guarantee applies to all descriptions of each qualifying endpoint.

## 1. The test and result

Take a table P:X->Y of a permutation of two copies of n-bit strings,
N=2^n. Use two spaces A and B of translations on X and Y respectively
of dimension ell. Larger spaces may be restricted. For two aspects of
the **same** table define the colors on X

    T_a,  a in a basis of A;     P^(-1) T_b P,  b in a basis of B.

Let T be the number of rooted types of the resulting colored graph.
It can equivalently be measured on the bipartite graph with separate
X,Y colors for the vertices, the edges for the two translation
families on their own sides, and the matching (x,P(x)) between
the two sides. Count only roots on X. Indeed contracting the
matching identifies the two pictures and a map of the X points
extends uniquely via P. In particular every component has an
equal number of points on both sides. Each isomorphism preserves
the translations individually, not just as sets. Deleting colors
on either side can only merge rooted types: the rooted isomorphism
on a component restricts to the remaining reachable points. A
change of bases preserves all the types by expressing each color
as a word in the others.

**Theorem.** For k>=3, R=2^k, ell>=9k, with P even, the compiler
on these tables uses

    poly(n)( N/R + R T )                                            (26.1)

positive n-wire NOT/CNOT/Toffoli letters to realize P exactly,
in deterministic poly(N) bit work. As in Q25, omit any union
of components from T by charging their number of X points additively
inside (26.1). All choices are deterministic on the indicated data.

For fixed rational 0<lambda<=1/9 take k=floor(lambda n), ell=9k.
Search a fixed deterministic poly(N,s) list of candidate pairs
computed on the table. On the first pair with T<=N/R^2 allowing
<=N/R omitted points (selected by a table rule), this gives a
direct December B compiler with eventual common length

    2^floor((1-lambda/2)n).                                        (26.2)

There is no loss through the small phase parameter of Q24. As
elsewhere the comparison only holds on the qualifying endpoints.
Use a padded original outside the class, and verification of
length and functionality and the finite enumeration convention of
Q22, with n=0,1 separate. The exponential margin R^(1/2) absorbs
all polynomial factors and six spare letters. All choices of
basis, representative, group names and ties are made in fixed
order. Evenness holds at n>=4 for the specified positive letters.
On successful tables equal endpoints therefore give **identical**
full lists, regardless of spelling, input length and number of
calls. This is not a uniform bridge law.

## 2. Two alignments

For each component type U, count its size on the X side only and
use its color-preserving automorphisms, with X and Y kept separate.
Rooting again gives |U|/|Aut(U)| distinct types. Use the group of
its automorphisms times cyclic rotation of copies, **the same group
acting on both sides**. It acts freely on X and Y: the matching
identifies the actions. Apply Q25 Section 3 once per type, with
the same odd-order theorem dependency, obtaining when possible
a free group Q of size q in [R,R^4] or cyclic of prime size >R^4.
Skip smaller total groups, charging <=R T points on each side.

Perform Q25 Section 4 on X with A-rows and separately on Y with
B-rows. The stabilizers and row orbit counts may differ; there
is no requirement of matching rows across P. Each action on
rows is by permutations with offsets because the A or B
translations commute with the action on that side. The two
alignments use the same group numbering, and cost and errors on
each side are poly(n)(N/R + R^4 N/2^ell). The output on each
side is a list of contiguous intervals of length q for the point
orbits of Q. Skipped points are a union of outer rows. Both
alignments are permutations of the **original n-bit space**;
the bipartition is a bookkeeping device, not another wire.

Let I_X,I_Y denote the ideal alignments. On these intervals the
ideal bijection I_Y P I_X^(-1) pairs each X interval with a single
Y interval by

    g -> g h

for some h in Q, since left multiplication is respected. To see
this, take the image h of the identity label and use equivariance.
Reorder the intervals separately on each side, first by type,
then by h, then by a common ordering of matched intervals.
Collect skipped rows at the end on each side, in arbitrary order.
Both partitions now have the same endpoints everywhere on the
processed part. The skipped parts have the same length. Reordering
costs poly(n) per interval or skipped row by Q25 Section 2.

For the large cyclic case implement the rotation on each processed
interval directly by a piece exchange. In the other case for u
occurrences of one shift, transpose the u by q array, permute its q
intervals of length u by right multiplication by h, then undo the
transpose. This costs poly(n)(u+q) including all discrepancies
and all inverse operations. There are at most q distinct shifts
per type and at most N/2^ell types. The total price is at most

    poly(n)( N/R + R^8 N/2^ell ) <= poly(n) N/R.

Act arbitrarily, say by identity, from one skipped range to the
other in the ordered coordinates. Compose the input alignment
and ordering, the described interval map, then the inverses of
the output ordering and alignment. The errors in all these
operations add by bi-invariance, even though the alignments can
be different. Include at most R T plus the expressly omitted
points for the skipped range. The result is a legal even word,
so the discrepancy from P is corrected exactly by sparse even
synthesis, proving (26.1). No odd prescribed intermediate action
was assumed to be available exactly.

## 3. A supply of good pairs, and the selection issue

Suppose P=F3 F2 F1. In some middle coordinates suppose F1 carries
all translations in A to translations, and F3^(-1) carries B to
translations. They do not have to give the same spaces. Suppose
also that F2 carries translations on a space K of dimension >=2k
to translations. These are **uniform** identities on all points:
the new translation vector can depend on the old vector but not
on the point. In coordinates after F1 the colors are translations
and F2^(-1) T_c F2. Both families commute with every translation
in K, by commutation of translations after F2 for the second
family. Adding any element of K is therefore a rooted isomorphism
carrying a point to another point of the same type. This gives
T<=N/R^2, without a test of simultaneous diagonal orbits and
without a rank requirement on the nonlinear target directions.

One sufficient spelling count is

    t1,t3 <= floor((n-9k)/2),          t2 <= floor((n-2k)/2),      (26.3)

where t_i count Toffolis and affine gates are free. Indeed the
two predicted control differences can be killed by two linear
constraints at each Toffoli. Predict by ignoring these gates on
differences and applying the linear part of each affine change.
Induction shows the prediction is correct on the intersection.
The three dimensions follow, also in reverse. For **every** table
with some spelling with at most

    2 floor((n-9k)/2) + floor((n-2k)/2) = 1.5 n - 10 k + O(1)

Toffolis, splitting by counts therefore gives a pair of qualifying
spaces. For example lambda=1/100 permits 1.4 n - O(1) Toffolis
in this **existence** statement, with no restriction on the
affine parts. There is still no polynomial-in-N selection algorithm
for all these tables. Enumerating all bases on both sides does
not meet the time bound, and choosing them from an arbitrary input
spelling does not establish comparison. Thus this is **not** an
unqualified 1.4 n compiler.

Here are two sufficient conditions with actual selection:

* Each of the two outer spaces contains an ell-space spanned
  by ordinary coordinate directions, or by directions from
  fixed independent publicly specified bases (different on the
  two sides). Try all subsets in each basis, at most N^2 pairs.
  Test the rooted count on the actual graph. No knowledge of the
  middle factor or the spelling is required.
* More generally allow a fixed polynomial-in-N list of invertible
  affine changes on each side. The outer factors may in their
  respective coordinates be arbitrary reversible computations
  independent of ell specified input bits on the corresponding
  side, up to affine changes on their **middle** sides. F2 can
  be any reversible computation not using 2k specified bits up
  to arbitrary affine input and output maps. In these examples
  there is no gate-count requirement (26.3); in particular all
  three chunks can have polynomially many Toffolis. For a concrete
  special case take F1 to be any positive circuit on n-ell
  coordinates followed by an arbitrary affine change, F2 any
  positive circuit on n-2k coordinates between two affine changes,
  and F3 an affine change followed by any positive circuit on a
  possibly different n-ell coordinates. Use identity bases on
  both outside spaces. The compiler succeeds for **all** given
  spellings of the resulting endpoints, even if those spellings
  use every wire throughout.

**Limit.** Neither a good table-computable pair nor even its
existence is shown for an unrestricted polynomial-length input.

## 4. Additive, classification-free version

**Stronger theorem.** Let T be as in Section 1. At n>=4 and
any common dimension ell, there is a deterministic implementation
of an even P of length

    poly(n)( N/2^ell + T + E0 ),                                     (26.4)

where E0 is the number of skipped X points in a union of components,
excluded from T. Use [the additive construction](binary-route/rooted.md)
Sections 2-4, independently checked here and adapted to two actions.
Only Q25's interval operations, not its group-size lemma, are needed.
In particular no assumption on odd parts of automorphism counts,
classification of finite groups, or odd-order theorem enters (26.4).

Here are details of the simultaneous choice and accounting since
the two actions on **rows** need not be isomorphic. On all retained
copies of a type U use the full group Q=Aut(U) times cyclic rotation
of copies. As before it acts freely on points of either side,
commutes with the respective translation colors, and respects P.
Put q=|Q|, p=|U|/|Aut(U)|. On each side there are p point orbits
and t=pq/2^ell translation rows in this type. For **every** orbit
Y of rows on **either** side, let H_Y be its base-row stabilizer.
This is binary elementary abelian by the offset representation.
Choose one largest such stabilizer H0 across the two sides, and
one numbering of Q by the elements z0 r_i with z0 in H0 and
r_i representatives of H0 r_i. Then

    a=q/|H0| <= q/|H_Y| = |Y|,         a<=t.                         (26.5)

Within Y the conversion of Section 3 of the additive construction
uses only this inequality and the elementary abelian structures.
In detail H=H_Y acts on the last log2 |H| bits after a row basis
change. The other bits w of that row index its point orbits.
For each double coset H0 g H split H=D times F where
D=H intersect g^(-1) H0 g, and H0=E times g D g^(-1) with
linear complements. The elements have unique names e g d f.
Rows e g H are laid out in e order, with the representative e g
offset removed and H written as d,f. The rearrangement

    (e,w,d,f) -> (f,w,e (g d g^(-1)))

is a linear bit change on a power-of-two interval, even if its
base is not aligned. Writing g f=z_f r_i, add z_f to the last
field on each f interval. Rearrange by i and transpose the i,w
indices leaving the last field as payload. The names now are
(w,i,z0) for z0 r_i, with the same numbering on every point
orbit of **both** sides and regular left action. Neither H0
being an input stabilizer nor any inclusion H<=H0 is required.
There are |Y| original rows and a final intervals for the i
index, and the number of w values is 2^ell/|H|. This costs
poly(n)(|Y|+2^ell/|H|) even counting discrepancies. This follows
by (26.5), the interval moves, and the transpose in Q25 Section 2,
scaling cuts by the unchanged power-of-two payload and leaving
its bits out of the local field swap. The sums of these two
counts over Y on one side are t and p.

Put the types in the same order on both sides, omitted rows last.
Between the two aligned lists P acts by right shifts h_j, then
a permutation of the p intervals. For any one shift h and any
selected subset of intervals, its implementation costs
poly(n)(p+a). Indeed gather the u selected intervals, transpose
u by a with payload z0, then apply the offsets and permutation
given by r_i h=c_i r_(i'). For each i, its u successive payloads
all need the same offset z0 -> z0+c_i. Split u into power-of-two
runs, so each uses one conditional affine change leaving the
run index fixed. Undo the transpose and gather. This works
without a charge q per shift, including when a=1.

As in Section 4 of the additive proof, start S={1} in Q. While
|S|<=q/2 choose g maximizing |S union Sg|. The mean intersection
has size |S|^2/q by counting ordered pairs, so this increases
the size by a factor at least 3/2. Store one expression for
each element obtained as a product of optional factors in order.
At termination any h equals x^(-1)(x h) for some x,x h in S.
The reversed inverse list followed by the original list has
O(n+1) factors, with a choice of which to use for **each** h_j.
This is an existence and implementation argument on tables of
order <=N, using scans at the compiler; no cost for fast group
arithmetic is assumed. Process each position by its selected
subset, in chronological order, then permute the p intervals.
The empty list suffices for q=1. The two alignment costs and
all shifts thus cost poly(n)(p+t) for this type, plus the global
row arrangements across all types. Summing gives (26.4) before
repair as a bound on both price and discrepancies. Apply the
same exact final correction as in Section 2. This proves (26.4).

Take k=ell=floor(lambda n) with fixed rational 0<lambda<1.
T,E0<=N/2^k suffice for (26.2), now without the factor nine or
the second k in the rooted-type budget. In Section 3 it is enough
that **each** of the three spaces have dimension >=k. In particular

    t1,t2,t3 <= floor((n-k)/2)                                      (26.6)

supply witnesses, total 3 floor((n-k)/2). A fully coordinate
version allows three unrestricted polynomial circuits each
on n-k wires, with unrelated unused coordinates and arbitrary
affine changes **between** them. Count (26.6) is not necessary
in that version. No unstated search is required there: testing
all pairs of outer coordinate subsets finds a passing pair.
For any 0<lambda'<lambda one may also replace lambda/2 in
(26.2) by lambda', with the same asymptotic argument.

For example with k=floor(n/20), (26.6) supplies witnesses up
to 1.425 n - O(1) Toffolis. This improved count still concerns
existence only unless a semantic search succeeds. The test uses
no internal spelling and gives no claim outside the qualifying
tables.

## 5. A count guarantee with no supplied spaces

**Theorem.** Fix 0<lambda<1 rational and 0<lambda'<lambda,
k=floor(lambda n), m=n-k. Suppose the endpoint has some positive
word with Tof two-control Toffolis, Cnot one-control CNOTs and
arbitrary NOTs, such that

    2 Tof + Cnot <= 3m - 2.                                         (26.7)

Then a deterministic poly(N,s) compiler gives length
2^floor((1-lambda')n) eventually, exact functionality on all
tapes, and zero complete-word gap on **every pair** with this
endpoint, under the December B convention including unequal sizes.
The given words need not meet (26.7). Unlike (26.6), this is a
count guarantee on the actual compiler, not just on the existence
of two good subspaces. No rank or independence condition on the
target directions is used.

Give each gate weight equal to its number of controls. Take the
longest prefix in execution order of weight <=m. From the remaining
word take the longest suffix of weight <=m. If the middle is
nonempty, each removed part has weight >=m-1: the adjacent
unremoved gate has weight at most two. Thus the middle has weight
<=3m-2-2(m-1)=m. An empty middle automatically meets the latter
bound. Denote the resulting factors F1,F2,F3 in chronological order.

In F1 at most m distinct coordinates occur as controls, so at
least k never occur as controls. Translation by a unit vector on
one of those coordinates commutes with **every gate in F1**, even
if it is often a target. This follows directly by applying the
two maps in either order; the gate's control predicate is unchanged.
Every NOT commutes with that translation. The same holds in the
reversed F3 on at least k, possibly different, coordinates.
In F2 there are at most floor(m/2) Toffolis. By propagation as in
Section 3 a space of dimension >=k passes through F2 as translations,
regardless of the affine gates. Therefore the required outer spaces
are found by trying the at most N^2 pairs of k-subsets of the
**ordinary coordinate bases**. Use only the test T<=N/2^k, E0=0,
and take the first success. The test and the emitted word use
nothing about the witnessing spelling or the indicated split.
Apply Section 4 with the indicated slack. This proves the theorem.

For example with lambda=1/20 this handles 1.425 n - O(1)
Toffolis **without CNOTs** and arbitrary NOTs, with length
2^floor(.96 n) by taking lambda'=1/25. More generally the gate
budget gives a tradeoff between CNOTs and Toffolis. In particular
all endpoints with a spelling of at most (1.5-delta)n non-NOT
letters qualify eventually for any fixed 0<delta<1.5, by taking
0<lambda<2 delta/3. A linear bound on the number of Toffolis
alone with unrestricted CNOTs is **not** being asserted here.

It also suffices to have a split with at most m distinct control
wires in each outside segment and <=floor(m/2) Toffolis in
the middle, even with arbitrarily many CNOTs there. More generally
allow wire permutations as free gates in the outer segments:
track the n ordinary unit directions by just the permutations,
deleting one predicted direction for each controlled wire of
a gate when present. The undeleted directions propagate as unit
translations by induction. This does not treat an arbitrary
invertible binary matrix as a free permutation of **wires**.
Section 4 still covers arbitrary large affine changes between
the segments separately.

The trivial sizes, input fallback and spare-length check are
the same as Section 1. A direct search through short words is
not being counted as polynomial time at linear length: the
search here is through coordinate subsets and through explicit
tables of size polynomial in N.
The counts in Section 3 separate the problem of selecting the
two outer spaces from the proof of the gate cost once selected.
