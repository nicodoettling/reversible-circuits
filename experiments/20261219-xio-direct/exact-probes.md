# Q108. Exact parallel bit probes at arbitrarily small exponent cost

20 December 2026. **Author proof, unconditional.** [December B](plan.md).
The basic probe is from D2 Section 3 (direct/orbits-v1.md, uncommitted
campaign/xio-pairing-free-20261219 base 1172f72 from the plan,
SHA-256 3f1e63071ad744a2b9a65b4af16959ebdde7fece58c6053a8d34f06ec31afe14).
We replace its full-table sparse repair. Its estimate for a word of
cost L is poly(n)(K L + N/K); here **the second term goes away**.
The constants are large. This is a gate-count result, not a practical
algorithm or a proof of comparison for the given word.

## 1. Statement

Fix rational 0<eta<1 and N=2^n. Let Z be any literal positive
n-wire NOT/CNOT/Toffoli word of length L=poly(N), rightmost acts
first. Pin r>=3 input wires at a specified pattern; the remaining
n-r wires are the context. Choose any bit of the result of Z at
that input. On the r wires perform a given triple of distinct
patterns if this bit is 1, identity otherwise, for every context.
There is an exact deterministic construction on the same wires with

    poly_eta(n) 2^floor(eta n) (L+1)                            (108.1)

gates, in bounded poly_eta(N,L) work. No wire is initialized. The
subscript on poly allows its exponent to depend on eta. A fixed
affine injection of the context into n bits can replace the pinned
input by completing to an affine bijection before Z. The printed
word may expose Z. The result is a **conversion**, not obfuscation.

We first pin a constant number l of wires with s=2^l labels per
context (a row), chosen below, and realize one particular triple.
Any ordered triple can be relabeled by an affine permutation since
two different nonzero differences are independent over F2. For
3<=r<l, pin l-r additional wires in turn at every possible setting
and perform the triple within that setting. For r>l use l of the
pinned wires first. Commute the resulting repeated conditional
triple with a fixed local triple sharing exactly one of its labels,
only at the desired setting on the remaining r-l wires. Only that
setting can contribute and it gives a known triple on the r wires;
relabel it as required. All these operations have polynomial cost
per fixed triple by [Q24 Section 1](orbit-copies.md), including
when r=n. The finitely many n<l and other startup cases use explicit
tables of controlled triples at a constant extra factor.

## 2. Bounded clusters of faulty rows

Put B=ceil(4/eta)^2, J=2B+1, and take s a power of two greater
than 16B+32. Letters a,b,c,u,v,w denote six distinct labels in a
row, a the pinned input. Write f(x)=(Zx)_j. With nonzero t having
t_j=0 put

    V = Z^(-1) (y |-> y + y_j t) Z.

This involution moves exactly f^(-1)(1). For each moved point the
partner for uniform t is uniform over the other N/2-1 moved points.
Choose t by table scans so at most 4s moved points have a partner in
their own row (expectation <=N(s-1)/(N/2-1) for large n). Exclude
all such rows from the probe operations below, and add their correct
triples individually at the end. Desired action for now is the
triple (u a v) in active rows with f(a)=1, identity everywhere else.
Call it G. Exclusion is only from the fixed local operations, **not**
from the domain of V. A row is active exactly when not excluded.

Form a simple graph on all rows, linking distinct rows if V pairs
some two points of them. Its maximum degree is <=s. A trial colors
the rows by strings of p=floor(eta n) bits. A defect is an edge
between two active rows of equal color, marked by its trial index.
Collapse multiple point pairs on the same edge in the same trial.
For each defect mark the two endpoint rows and all their neighbors
in the fixed graph, including excluded neighbors. Two defects are
adjacent when these marked sets intersect.

There exist J colorings for which **no B distinct defects form a
connected set**. Moreover each color is computable by a bounded
fan-in Boolean formula of depth O_eta(log n). To see this, for
each color bit in each trial independently use a uniform multilinear
binary polynomial of degree <=2B-1 on the row bits. Values on up to
2B distinct rows are independent: isolate each row on the list by
a product of at most 2B-1 distinguishing literals. For any B distinct
proposed defects let r_i be the rank of the edge equalities in trial i
for one bit. In a component of size v it is v-1, by a spanning tree.
Since the edges per trial are simple,

    B <= sum_i r_i(r_i+1)/2 <= r(r+1)/2,     r=sum_i r_i.

In particular r>=sqrt(B). The joint probability is 2^(-p r).
In the graph of *possible* defects with the indicated adjacency
there are O_eta(N) vertices and bounded degree depending only on
eta. Hence at most O_eta(N) connected B-sets, by traversing spanning
trees for at most 2B-2 steps. Their expected realized number is o(1).
Fix all coefficients by conditional expectations in fixed order.
The remaining events are linear equations on unfixed bits; count
by elimination. Enumeration, even by N^O(B) work, is polynomial
in N. Each color test is polynomially many constant-degree monomials,
a balanced XOR and a comparison.

Take the unions of marked row sets in each connected component
of actual defects; use singleton rows elsewhere. These disjoint
clusters have at most H=2B(s+1) rows each. Fewer than B trial
indices have a defect there. We need **not** print membership in
any cluster. That would in general be expensive.

## 3. What a faulty trial actually does

For each trial visit its colors in fixed order. In one color take
products M,L0,T of (a b c),(a u v),(u v w), respectively, over
the active rows of that color. With [X,Y]=X Y X^(-1) Y^(-1) put

    Q=[V M V^(-1), L0],     Y=[Q,T].

Use the product of (u a v) over the same rows times Y^(-1).
Costs per color are poly_eta(n)(L+1). In fact a fixed row triple
conditioned on a logarithmic-depth Boolean formula in external
bits uses poly_eta(n) gates: implement Boolean AND by commutators
of suitable 5-cycles, NOT by inversion and a fixed cycle, and
convert to a triple as in [Q106 Section 4](bank-charts.md). Each
branch of a single-bit instruction acts by even permutations
on fixed local patterns. Expand into triples appending the tested
bit to each pattern. The same applies to the O_eta(1) exclusions.

A participating row with no incident defect in this color has its points and V
images disjoint from the analogous sets of all other participating
rows. This uses involutivity. Within its row, no moved point can
map to that row. Thus if a moves then the two triples in Q are
disjoint. If a is fixed they meet only at a, giving Q=(a Vb u)
and Y=(u a v). The net action is exactly G on the row and
restores the outside images. Inactive rows of this color have
no operations of their own.

For the other participating rows only the six named points per
row and V images of a,b,c can be touched by the resulting product.
All these points belong to the same cluster as their respective
defect. Hence the complete trial word preserves every cluster.
On a cluster with no defect in that trial it equals G, including
on excluded rows. On any cluster and in any trial, **every row
has a fixed point**: across the cluster at most 2(B-1) defective
endpoint rows can contribute three outside points each, and
there are at most six named positions per row. This is a statement
about support of the net product, not of its individual gates.

Raise each trial word to 4^v0 for a fixed integer v0 with
4^v0>=s H. This does not change correct triples. Every cycle
of the powered word has odd length (the power contains the
full two-part of every possible cycle length). In particular
on *any invariant set* its restriction is even. This last step
matters: evenness on the original cluster would not imply
evenness on smaller invariant sets. Denote the resulting J
permutations by A_i. They have strict majority G on every
whole cluster, not just on individual points. A faulty A_i
can move points between rows; a Boolean majority on independently
preserved rows would not justify correction.

## 4. A fixed finite word rule

For m>=8 let A=Alt(m). For a fixed number of inputs, prescribe
one output in A for each tuple generating A, equivariantly under
all automorphisms of A. There is a **single group word without
constants** having those outputs and giving identity on every
nongenerating tuple in A and every tuple in Alt(m') for 1<=m'<m.
The sizes used here are all constants depending only on eta.

Here are elementary details. The group A is nonabelian simple.
Indeed it is generated by triples by pairing transpositions, and
its triples are conjugate by even permutations (adjust parity
on two unused points). A nontrivial normal subgroup contains
a nonidentity permutation moving at most six points: commute a
nonidentity element with a triple whose support it changes,
using a moved point but not its image. With two fixed points
available, commutation of that resulting element with a triple
on one moved point and two fixed points gives a triple (the
two triples agree in two ordered positions and occur with opposite
orientations in the product). This proves the assertion.

View all tuple evaluations as homomorphisms from the group of
formal words. Two surjective evaluations to A have the same
kernel exactly when related by an automorphism, so keep one per
kernel. At any one selected evaluation the intersection of the
other surjections' kernels still maps onto A: each other kernel
does, by simplicity and distinctness, and commutators of two
such kernels map onto [A,A]=A while lying in both. The intersection
of all the remaining small-image kernels also maps onto A:
otherwise the selected evaluation would factor through a subgroup
of a finite product of groups of order <|A|. No such subgroup
surjects onto A. Induct on the factors: the kernel of projection
to all but the last has order <|A| and its image must be normal,
hence trivial. Intersect these two kernel families by the same
commutator argument (empty families impose no constraint).
Thus set any one selected value while leaving all others trivial,
and multiply. Equivariance supplies the duplicate evaluations.
This proves the rule. For fixed m and arity all these words can
be found by finite enumeration of the subgroup of the product
generated by the coordinate tuples. The procedure is uniform
for fixed eta and no complexity claim polynomial in 1/eta is made.

## 5. Correct whole permutations without naming clusters

At any stage partition the rows into components by linking two
rows if some current A_i sends a point of one to the other.
They refine the clusters. Every restriction to such a component
is even, and on each component the A_i still have a strict
majority G. Start with the A_i of Section 3. Process possible
component sizes h=H,H-1,...,1, measured in rows. We give one
stage which replaces **all** A_i by the majority on components
of h rows and does nothing on smaller ones. Larger ones have
already been corrected and have split into singleton rows, since
G acts within rows. All invariants, including an anchor fixed by
each A_i in each row, are preserved. The components and their
labels are only used in the proof.

Fix h, m=s h. For each projection to <=H-1 context bits, use a
constant-size list of generators:

* the J current A_i;
* for each possible projected value, all triples of the s labels
  simultaneously on rows of that value. Pad the projection with
  zero bits to H-1 positions. These controls cost poly_eta(n).

On any component of h rows some projection is injective on the
rows: starting with the empty list add a bit separating two
currently indistinguishable rows until none remain. Its tuple
generates Alt(m) there. Indeed it gives Alt(s) separately on
each row. Conjugating one of these groups by A_i gives the
alternating group on the image of the row. This image intersects
the row by the fixed point, and meets every other row reached
by this A_i from the given row. Alternating groups on overlapping
sets of size >=3 generate the alternating group of their union.
For example if the only overlap is one point, commuting triples
through it produces a triple across the two sets, giving overlaps
of size two. With two common points, triples on these two and
one new point extend the alternating group by that point (for
a three-point old set include inverses to cover both orders).
This proves the assertion by connectedness. All generators are
even on the component, by Section 3.

We cannot simply multiply majority answers from many successful
projections. Nor can we afford sequential substitution of a new
word at each projection. Instead use the following balanced tree.

1. For each projection, take its generator tuple if it generates
   Alt(m), and a tuple of identities otherwise. On smaller
   components return identities. This is a fixed word per
   output coordinate by Section 4, since the instruction on
   surjective tuples is just a coordinate projection.
2. Merge two returned tuples by giving the left one if it
   generates Alt(m), otherwise the right one if it does, else
   identities. The output has the original constant arity.
   Apply Section 4 to the concatenated tuple. These prescriptions
   are equivariant; if neither child generates but their union
   does, the requested output is still identity.
3. At the root include the original A_i alongside the returned
   tuple. When the returned tuple generates Alt(m), select the
   strict majority value of the A_i as **group elements**, or
   identity if there is none. For each i emit the correction
   (majority) A_i^(-1) on the promised majority case, otherwise
   identity. When the returned tuple does not generate, also
   emit identity. These prescriptions too are equivariant,
   including under automorphisms not arising from relabelings.
   Compute all corrections from the same old tuple, then multiply
   each correction onto the left of its current A_i.

These words are applied globally. Restricted to any particular
component the argument is valid in arbitrary coordinates there.
On h rows at least one leaf generates, so a generating tuple reaches
the root. On fewer rows every correction is the identity by the
small-image rule. This proves the stage. There are poly_eta(n)
projections and the tree depth is O_eta(log n). Each node uses
only constantly many literal copies of its inputs, with inverses
by reversal. Thus the expansion factor per stage is polynomial in
n and H is constant. The fixed finite words are not implemented
by computing component membership tests in the printed circuit.
All temporary calculations are compositions of n-wire words.

At the end any corrected A_i gives G. Append the omitted triples
on excluded rows, in the intended orientation. This proves (108.1).
A compiler can verify the resulting action by direct evaluation.
The old sparse repair at price N/K is never invoked. The use of
the supplied word in V and of its table in coloring is explicit:
this construction alone gives no comparison for two unrelated
spellings of the same bit.

## 6. Combining the reviews: a uniform subexponential multiplier

This refinement is separate from (108.1). The [finite-word
review](binary-route/probes.md) gives an explicit cost for the
simultaneous prescriptions and shorter generator tuples. The
[incidence review](review-q9-q11/probes.md) gives smaller marks and
a forest rule. They apply together. With logs base two, the resulting
bound on the length for one uniform procedure is

    (L+1) 2^O(n^(4/5) log(n+2)^(2/5)).                            (108.2)

Here is the accounting to make the dependence on growing parameters
explicit. Use l0=ceil(log2(n+2)), B the least positive integer with
B^5 l0^2 >= n, p=ceil(2n/B), J=2B+1, the **least** power s of two
above 16B+32, and H=8B. Handle finite startup sizes as before.

* Mark only the two endpoints and the rows of the at most six V
  images of their a,b,c. These are all the outside images relevant
  to Section 3. Forbid connected B-sets whose edges in each trial
  form a forest. These have probability 2^(-pB). There are at most
  N 2^O(B log(B+1)) possibilities, by extending a connected growth
  order in a graph of degree poly(B). The expected count is o(1).
  In each actual trial keep a spanning forest on the defective
  edges for analysis only. This changes neither the marked union
  of each tree nor its connectedness: edge marks are unions of
  fixed endpoint marks. Hence it preserves the full clusters over
  all trials. Fewer than B retained edges per cluster give all
  required support, trial and row bounds. Conditional probabilities
  have linear systems on 2^O(B log(n+2)) coefficient bits. The
  initial colors and their controlled gates cost at most
  (L+1) 2^(p+O(B log(n+2))) per trial, as in the two reviews.
* Use the O(n) linear row hashes of the finite-word review, with
  ceil(log2(4H^2)) output bits. Fix each by conditional expectation
  of collisions in the as-yet-unseparated clusters. The expected
  number of colliding pairs is at most 1/8 times their count of
  clusters; discard separated clusters and repeat. These same
  maps separate all later subcomponents. At the leaves supply
  diagonal generators (1 2 j) and one triple controlled by each
  hash bit along with the J current inputs. They generate as in
  Section 5: conjugation, complements and commutators give every
  triple on any single separated row. There are O(B) arguments,
  even at merges. At m<=sH=O(B^2) the evaluation count is
  U<=m (m!)^O(B), with log U=O(B^3 log(B+1)).
* Use Section 2 of the finite-word review instead of enumerating
  the full product of all groups. Against each other evaluation
  outside a generating kernel class, a paired word prescribes
  a desired triple and identity by enumeration in at most (m!)^2
  states. A balanced commutator tree prescribes one triple at the
  chosen representative and identity on all other classes. Give
  each child one of two triples with that commutator. Every rival
  kills at least one leaf. This uses polynomial-in-U time and
  literal length even after multiplying over representatives and
  triples. The same paired enumeration detects equal kernels.
  Thus all H stages of the balanced projection trees have overall
  substitution factor at most 2^O(B^4 log(B+1) log(n+2)).

Consequently the log multiplier is
O(n/B+B log(n+2)+B^4 log(B+1) log(n+2)), as asserted. All
enumerations and emitted words remain polynomial in N,L with a
fixed exponent. Neither a varying constant in the original (108.1)
nor an unbounded-size finite-group oracle has been used.
