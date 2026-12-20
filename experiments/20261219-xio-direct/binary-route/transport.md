# Aligning blocks with nontrivial return maps

20 December 2026. **Keep, partial; author proof.** [December B](../plan.md),
not a uniform law. Positive NOT, CNOT and two-control Toffoli with the
specified distinct wires, products rightmost first. N=2^n, any fixed
polynomial bound on the source words. No premise and no supplied
coordinates other than the literal endpoint table.

The [local path](../review-q9-q11/local-path.md) suggests forgetting
the choice of coordinates at an intermediate cut. This note gives a
way to do that even when the coordinates cannot be chosen consistently
around loops. It applies directly on n wires. Sections 1-4 give a new
two-chart theorem. Section 6 allows multiple cuts, with independent
local choices, and records the missing step for unrestricted words.

## 1. Statement

For an even permutation P take ell-dimensional translation spaces A
on the input and B on the output. Use the same colored graph on inputs
as in [Q26](../two-charts.md):

    T_a,   P^(-1) T_b P                 (a,b in respective bases).

Fix k>=3, R=2^k, ell>=3k. On each connected component U suppose
there is a partition into **blocks of R points** permuted by every
color. On a distinguished block D consider the permutations induced
by all closed walks on the block graph starting at D. These are the
return maps: one follows the same word of colors at every point of
D. Write H for their permutation group on D. Only its abstract size
will be used in the proof. Other choices of base block give conjugate
groups, and H acts transitively on D by connectivity on points.

**Theorem (proved).** Suppose in each U:

1. The block partition is the least color-invariant equivalence
   containing at most c given-within-the-proof pairs, for a fixed
   constant c. No pairs are supplied to the compiler.
2. log2 |H| <= R^(1/2).

There is a deterministic bounded poly(N) construction of an exact
word on the original wires of length

    poly(n) N / R^(1/2).                                         (1)

If log2 |H|<=poly(n) uniformly, replace R^(1/2) by R in (1).
The partition and the return maps need not be common across
components. Each component may use its own seeds, with no search
over tuples of choices across components. The same proof accepts
other partitions on a deterministic poly(N) list on each component
without item 1, and uses an explicit cost test instead of item 2.

A sufficient case of item 1 with c=1 is **primitive action on D**:
the only H-invariant equivalences there are equality and the universal
one. Take any two different points of D. The least invariant
equivalence on U containing this pair refines the block partition.
Its restriction to D is H-invariant and nontrivial, hence all of D
is one class, which transports to every other block. In particular
2-transitivity suffices. For item 2 it suffices that H act by affine
maps on k-bit labels in *some* numbering of D: there are at most
2^(k^2+k) such maps. The compiler does not need such a numbering,
an affine basis search, or an algorithm for recognizing affine groups.
These two sufficient conditions are separate.

For fixed rational 0<lambda<=1/3 choose k=floor(lambda n).
Try any fixed deterministic poly(N,s) list of pairs of spaces on
the endpoint, for example all coordinate subsets of the indicated
dimensions. One passing pair suffices for eventual public length
2^floor((1-lambda/4)n). Use deterministic ties, full verification,
and six spare letters for padding with NOT pairs and the five-gate
identity. As in Q26 take at least s(n)+6 for n>=2, canonical finite
enumeration for the fixed small prefix, empty at n=0 and the shortest
word at n=1 (there is no common length across both parities). For
n>=4 the original gates are even. On failure outside the class use
the padded original, with correctness and length only. On the stated
class all equivalent spellings give **identical entire programs**,
also for multiple fresh calls. This is not a gate-count condition.

## 2. Selecting blocks and transporting labels

Use ordinary graph traversal to find U. Try all sets of <=c pairs in
U separately. For each pair propagate it under simultaneous moves
by all colors on both points, traversing at most |U|^2 ordered
pairs. Take the equivalence closure of the resulting edges. Images
of these edges under every color are again present and the colors
are involutions, so this gives precisely the least invariant
equivalence. Check the sizes and invariance. For a candidate, choose
a base block D. Label it 0 through R-1 arbitrarily in a fixed order.
For each block E fix a path D to E on the block graph; transport the
labels along that path. Denote by t_E the resulting bijection from
the R labels to E.

The two sides should each be easy to address. For the input side
group blocks into orbits under A; on the output side carry the
partition across P and group its blocks into orbits under B. Use
the transported labels **only on one representative per orbit**.
On the output representative P(E) use P t_E. Extend each
representative labeling to all blocks in its orbit using the
corresponding translations, choosing representatives for translation
cosets as in Section 3.

On each matched pair E,P(E) the two resulting labelings differ by
a return map in H. In fact pull the output labeling back by P.
Both are paths from D to E in exactly the original graph, since
an output translation pulls back to the second color family. The
inverse of the output path after the input path closes up at D.
Thus, after both alignments and reordering whole blocks identically,
the remaining job is

    (E,z) -> (E,h_E(z)),                h_E in H.                 (2)

No commuting symmetry is asserted. In particular one may not just
choose the same labels on both sides and charge the transport along
arbitrary paths as a cheap alignment.

## 3. Printing each alignment

Use the ideal interval operations of [Q25 Section 2](../rooted-types.md):
reordering u pieces costs poly(n) u, and transposing a contiguous
u by v array costs poly(n)(u+v). Prices include an equal bound on
disagreements when full-control gates have to be omitted. This
convention also allows string swaps and controlled linear changes
on bit fields at poly(n) price. Disagreements add by permutation
bi-invariance. Only one exact sparse even correction is required at
the very end, as in [Q24 Section 1](../orbit-copies.md). No odd
intermediate permutation is being synthesized exactly.

Consider the input; the output is identical with B in its own
coordinates. Use a linear change to put A in the low ell bits,
so A-cosets are contiguous. Fix one orbit of blocks and its
representative E. Let S<=A stabilize E setwise, choose a linear
complement T, and put s0=|S|. For each A-coset meeting E choose
one point x_i of the intersection. The intersection is exactly
x_i+S: if a translation sends this point into E, its image of E
must be E by disjointness. Thus there are R/s0 such cosets, and
they are precisely the A-cosets covering this entire orbit of
blocks. The distinct blocks are E+t, t in T.

Group the A-cosets by orbit and put them in the chosen i order.
Within each coset a controlled affine change gives the local fields

    x_i + t + s  ->  (i,t,s),            t in T, s in S.

The prefix indexing the coset is unchanged in this step. Transpose
to order (t,i,s), keeping s as a contiguous cell. Equivalently,
each orbit is an aligned power-of-two range after sorting orbits
by nonincreasing size, and a controlled bit permutation exchanges
the i,t fields in that range. The order (i,s) on E is not yet
the desired labeling. Use the arbitrary permutation of R labels
giving that labeling, **once across every t**, by string swaps
on the low k bits controlled by the orbit prefix and not by t.
This is exactly transport by the chosen t in each translation coset.
The cases S=0 or T=0 just have an empty field. In the stated regime
T is in fact nontrivial.

There are N/2^ell cosets and at most that many orbits. Reorder the
resulting N/R blocks in a common order grouped by component, in
particular pairing E with P(E). The overall price on either side is

    poly(n) ( R N/2^ell + N/R ).                                 (3)

This works even if the stabilizers, the orbit sizes, and the number
of cosets per orbit are different on the two sides.

## 4. Factoring the list of return maps

Here is the saving in (2). Given the actual u=|U|/R residual
permutations on R labels, include an extra identity for the following
bookkeeping. Until all are identity, take the first point z moved by
some current residual. Group the list by the image of z, choosing one
representative g_y per image y, with identity for y=z. Replace each
residual f by

    g_(f(z))^(-1) f.

These are again in H and fix this point and all earlier points.
At each nonempty round the subgroup of H fixing the earlier points
has at least two images of z. Passing to the subgroup also fixing z
therefore at least halves the order (its cosets correspond to the
images). There are at most log2 |H| rounds. This is a bound only:
the algorithm works on the explicit lists and chooses no generators
or presentations of H. Stop and discard a candidate if it exceeds
the round budget. Equivalently compute the exact number of rounds
(at most R) and select the best candidate in this component.

Print the rounds in reverse execution order. In one round group the
u blocks by the chosen representative. For each of <=R groups of
size v, transpose the v by R array, permute its R intervals of
length v by the representative, and transpose back. Undo the
grouping of whole blocks. Thus one round costs

    poly(n) (u + R^2),

not poly(n) u R. The extra identity is not a block to be printed.
There are at most N/2^ell components since each includes an A-coset.
Summing (3) and these charges with at most R^(1/2) rounds gives

    poly(n) (N/R + R N/2^ell + R^(1/2) (N/R + R^2 N/2^ell)),

which is (1). For polynomially many rounds the stronger price follows.
Compose the input alignment, (2), and the inverse output alignment.
Apply the final correction to P and pad as in Section 1. All searches,
tables, and computations on lists have bounded poly(N) cost, including
if all candidates fail. No group-order theorem is needed.

## 5. A connected example with N rooted types

Take n=4k, ell=3k, and use points (a,z) with k-bit z. Use A and
B the full translations on the first field only. Set

    P(a,z) = (a, H_a(z)),          H_0 = identity.

At distinct nonzero indices put the k translations by single bits
and all elementary CNOTs on z. Add one duplicate nonidentity at
another index if necessary so that the number of nonidentity indices
is odd. Use identity at the others. These are polynomial-size
positive words, for example by controlled gates and the borrowed
bit convention (a spare z wire is available for k>=3). More
generally any choice of affine local permutations with the indicated
generators present, an identity majority and odd support works for
the graph argument.

The blocks of fixed a are permuted. Going from a=0 to a=b by the
input translation and back by the output color applies H_b to z.
Thus the return group contains the translations and every elementary
linear addition, and all its elements are affine. These generate
the full affine group by binary elimination, which is 2-transitive
by taking a nonzero difference vector to any other. In particular
the graph is connected, both conditions of Section 1 apply for
large k, and just one pair seed suffices.

Nevertheless a color-preserving automorphism must be

    (a,z) -> (a+c(z), f(z))

by commutation with A, for f a permutation. Commutation with the
other colors makes c invariant under every H_(a+b)^(-1) H_a,
so c is constant by transitivity. On the output side the induced
automorphism is (a,z) -> (a+c,g(z)) by the same reasoning, whence

    H_(a+c) f = g H_a.

Some a has H_a and H_(a+c) both identity by the strict majority,
so g=f. The nonidentity support is preserved by adding c; odd size
forces c=0. Thus f commutes with the full affine group. Commuting
with translations makes f a translation itself; commuting with all
linear changes makes its offset zero. The automorphism is trivial,
so the connected graph has N rooted types. This separates the test
from the rooted count **on these charts**, not from all possible
Q26 searches over other charts.

## 6. Multiple cuts, including the local slot path

Here is a table-only way to join independently named cuts. Take
ell>=3k as above and a dictionary of poly(N) charts on the n-bit
points. A chart specifies a free elementary abelian action of rank
ell by explicit commuting involutions; it need not give an ordering
of the orbits or a circuit realizing the action. Verify freeness
by all products. Include input translations on a fixed ell-space
and the pullback of output translations by P. Generate all charts
and their order from the table and parameters alone, for example
by a fixed interpreter with independent O(n)-bit local indices.
It is **not** enough that the individual charts have polynomial-size
circuits in n if they cannot be listed this way.

For each chart C number the orbits deterministically, choose one
origin in each, and let L_C send x to (orbit number, translation
coordinates from that origin). Use linear coordinates at the input
end and linear coordinates composed with P at the output end. Take
separate end vertices even if their actions coincide. We may fix
the two linear coordinates to be identity by using low ell bits.
There is no parity requirement on the L_C themselves. In particular
changing one orbit origin is even for ell>=2 and cannot be used
to fix parity. Use the discrepancy convention below.

For a pair of vertices work with the table

    Q = L_D L_C^(-1).

Use the two low translation spaces in these coordinates. If
Sections 1-4 apply with the round budget, put an edge between
them. Keep the ideal realization of Q together with its approximate
legal word, **without** an individual sparse even correction. Q
may be odd. In addition, use the following simple edge:

* If the two listed actions have >=2^k elements in common as
  permutations on the original points, select a k-dimensional
  subspace of the intersection by enumeration. In the two labelings
  its actions are translations. After two invertible linear
  changes identifying corresponding bases with the low k positions,
  Q commutes with every such translation. It has form
  (i,z) -> (pi(i), z+c_i), by looking at z=0. Whole-block
  rearrangement and the controlled offsets cost poly(n) N/R,
  including any parity omissions. The circuit for neither L_C
  nor L_D is required.

Find a shortest path using only the computed data, with deterministic
ties, and accept a path of length <=R^(1/4). The ideal maps telescope
to P, while price and discrepancies sum to poly(n) N/R^(1/4).
Now the one exact even correction is legal. This gives December B
at eventual length 2^floor((1-lambda/8)n) under the path condition.
The enumerations are still polynomial in N even for a graph on
polynomially many vertices with exponentially many possible paths.

In particular, for a sequence of prefixes F_t on n wires, the chart

    { F_t^(-1) T_a F_t : a in the low ell-space }

has a cheap edge to the next one whenever F_(t+1) F_t^(-1)
uses <=32 wires: every translation avoiding those positions passes
unchanged, giving intersection rank >=ell-32. This suffices for
large k. More generally one needs only k independent common
translations, with no restriction on the intervening length. The
algorithm does not need the actual prefix tables, chart numbering,
or a single common sequence of intermediate charts across spellings.
This observation concerns ordinary n-wire paths, not a projection
from the larger dirty-register construction to n wires.

**Remaining issue.** A compact rule supplying enough charts from the
endpoint alone is missing. Taking them from one spelling gives a
short path but not a common dictionary. A local contraction can change
one prefix action, and a shortest path on a spelling-dependent list
need not be stable under that change. Nor is there a guarantee of
large blocks with the desired return maps on a single pair of charts
for an arbitrary polynomial-length endpoint. This does not yet give
the two-alignment bridge of [the local path](../review-q9-q11/local-path.md)
or an unrestricted comparison.
