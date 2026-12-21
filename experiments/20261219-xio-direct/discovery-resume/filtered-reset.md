# Resetting endpoint tests by transporting the continuation trees

21 December 2026 on 146675c with direct drafts.
[Q211, especially Section 5](../binary-transport.md),
[review](q211-audit.md), [checkpoint](filtered-tree-checkpoint.md),
[contract](../plan.md). The tree step was also found in Q211;
use its coset and color operations throughout. This note concerns
the **next** step: carrying the quotient from one test into the
next, including overlapping tests and actual omitted edges.
**Unconditional algorithm and separation; general width open.**

Use the direct binary schedule of Q211, m=O(h n^3), N=2^n,
n>=4, arbitrary fixed polynomial h>=1 for the positive n-wire
NOT, CNOT and two-control Toffoli source, distinct wires,
unordered controls. Execution order, rightmost acts first.
All inputs below are public tables. The binary tree can also
use optional short-word involutions if their full printed costs
are charged. No circuit describing the target is needed in the
construction.

## 1. Keep the locations, not just a distance

First, in Q211's growing interval keep a set H of sources
of the **inverse** graph, with the witness invariant

    C(z)=R^(-1)(z) for z outside H,       C=A P^(-1) B.        (F1)

It suffices that some retained node admit such a completion.
At the empty interval take H empty. For the new letter a:

* R -> a R removes a from B=B_rest a. Thus C becomes
  C a^(-1), and the holes become a H.
* R -> R a removes a from A=a A_rest. Thus C becomes
  a^(-1) C, and the holes stay H.

These updates apply to every generated child. Before a merge
one may enlarge H to any public superset within budget. Use
one H per node for the entire merge. If two equal full tables
have different hole sets, **do not** identify them on that
basis alone. Either keep both, or enlarge to a common set
within budget. In the color comparison delete exactly H.
Then g maps the source holes to the destination holes, and
k C g^(-1) satisfies (F1) at the destination. This proves
the invariant even at every intermediate vertex of a chain.
In particular:

1. A filter may now require **exact** agreement on any tested
   subset of the nonholes. Filters may differ on incident
   edges provided every completion satisfying (F1) at the
   vertex passes each one. The argument is edge by edge.
2. The final correction costs the final number of holes, not
   the sum of their sizes over the layers. A budget b can be
   spent early and carried forward. This does **not** permit
   deleting b unrelated new points per layer at that price.

## 2. A direct compiler: add one address, then forget its state

There is a different way to use the Section 5 transporter,
with no outside frontier. Work on the actual schedule from
input to output. Choose a set Y of output names to keep;
leave b=N-|Y| holes, 0<=b<=floor(sqrt(N)). A word of
action S labels a leaf by the injection

    p : Y -> X,    p(y)=S^(-1)(y),     X={0,1}^n.

The desired tests are p(y)=P^(-1)(y) for y in Y. Choose
any order, even adaptively. At each round the maintained
object represents the **entire** tree of words passing the
tests so far, with dead branches removed. Arity, multiplicity
and leaf injections must be represented exactly, but the
order of siblings and the names of the chosen gates need
not be present in this representation. Section 4 recovers
the actual gate names.

Fix a public 2-group G on Y, possibly trivial. Use a layered
binary DAG with an edge e carrying permutations r_e on X
and l_e in G on Y. A child leaf value p gives its parent
the value

    r_e p l_e^(-1).                                          (F2)

Start with the untested schedule, one state per layer and
one edge for each raw choice a with r_e=a^(-1), l_e=I.
The terminal value is the inclusion of Y in X. This is
the inverse-product convention: a is the first letter
of the remaining word.

To add the test p(y)=x, start at the root with (x,y).
Along e pass to the child with

    (r_e^(-1) x, l_e^(-1) y).                               (F3)

Check at the leaves and trim dead branches. Keep both
edges even when they go to the same state. At most N|Y|
copies of each old node are needed; at most N when G is
trivial. The new test was *not* on the current state of
an original track. It was on the actual leaf value of
the parent, so (F3) works through all earlier renamings.
For a fixed number of new tests at once the cost multiplies
by their fixed power, not by the number of earlier tests.

Now coalesce same-height nodes U,V if their unfolded trees
admit a rooted isomorphism carrying every paired leaf by

    p_V = g p_U k^(-1),       k in G,                         (F4)

for one common pair of relabelings. For now take g on X.
An incoming edge to U may point instead to V with labels

    r_e g^(-1),    l_e k^(-1).                               (F5)

Substitution in (F2) preserves the entire parent leaf
labeling up to the tree bijection. No adjustment of the
root is needed: there is only one root. Repeat (F3) and
(F5) through the requested probes. A polynomial cap on
the **reduced** width after each round suffices for bounded
polynomial work, including the expansion before reduction.
This is a way to combine many simultaneous tests without
keeping all their probe coordinates. The reduced width
is a charged quantity, not asserted to remain small.

## 3. Punctures and overlapping child supports

With holes, using permutations of all X directly in the
self-group proof would be incorrect: already at the identity
leaf one could permute X minus Y arbitrarily. Here is an
exact implementation of (F4) that avoids that problem.
Put

    A_U = union of p(Y) over all leaves of U.

Compute these sets bottom up by unions of r_e A_child.
Require only a bijection g:A_U -> A_V. Extend arbitrarily
to X when writing (F5); values off A_U never enter the
represented labels. In particular these arbitrary extensions
are not included in the group. A node consisting of one
inclusion leaf now has self-group diag(G) on Y and Y.

For two nodes of equal arity try the at most two child
matchings. With e paired to f, suppose the child pair
is (g_e,k_e). The exact gluing requirements are

    g r_e(z) = r_f g_e(z)        for z in A_child(e),
    k l_e(y) = l_f k_e(y)        for y in Y.                  (F6)

Necessity follows on the child leaf images, which cover
its active set. Conversely (F6) and (F2) prove (F4).
The global k is in G since l_e,l_f,k_e are in G.
Here is how to perform the gluing without enumerating any
child coset.

* Take the direct product of the child solution cosets on
  **disjoint tagged copies** of their active sets and of Y.
  An empty child answer kills that matching. On each side
  identify tagged input points exactly when they map to
  the same parent point by the respective r's. Identify
  tagged output points by the respective l's. Never mix
  input and output types.
* Preserve this equivalence relation in both directions
  by Q211's two-color test on ordered pairs of tagged
  points. Use the source and destination relations as the
  two colorings; number the sets for the coset calculation.
  This is one action of a 2-group on a polynomial square.
  It enforces equality **and noncollision** of the
  proposed images from different children.
* A successful representative descends to the two quotient
  sets, which are precisely A_U and Y on the source side
  and A_V and Y on the other. Descend its right stabilizer
  generators too. This gives the entire answer for the
  matching since descending is compatible with composition.
  Forget the tagged square after the operation.

Combine the matching cosets as in Section 5 of Q211.
The same groupoid argument applies to active bijections.
More explicitly, a self-isomorphism of the binary tree and
the value of k determine g uniquely on the union of leaf
images. Compatible such pairs form a subgroup of the
product of the binary-tree automorphisms and G. Tree
automorphisms form a 2-group by recursion on the two
children, with at most an additional factor two for their
exchange. Thus the image self-group of (g,k) is a 2-group.
No restriction on the number of inactive points is needed
for this calculation. The restriction on b above pays
for the eventual literal correction.

For fixed G and a fixed accepted action-labeled tree this
is minimal width among the representations (F2) with that
tree up to rooted label-preserving isomorphism. Indeed any
two occurrences reaching the same DAG node differ on the
remaining labels only by the two products of edge
relabelings above them, hence satisfy (F4). Conversely
(F5) realizes all such identifications. This minimality
does not concern other trees for the same set of actions,
or other gate schedules.

## 4. Recovering a literal word

Store the DAGs before and after each reduction, along with
the edges of the test expansion pointing back to the
previous reduced DAG. Take any final path. At a single
reduction the expanded and reduced roots are matched with
identity relabelings. Compute the cross-entries of Section 3
between the two DAGs. Given a prescribed parent pair (g,k),
try both child matchings. In (F6) the child pair is now
forced on the active sets:

    r_f^(-1) g r_e,    l_f^(-1) k l_e.

Check domains, bijectivity and membership in the respective
child cosets, for instance by intersection with a singleton.
At least one matching works. Follow the selected path edge
back to its mate, carrying this child pair down only that
path. This recovers a path of the expanded DAG **with the
same root injection**. Erase the test coordinates to get
the previous path. Undo one reduction at a time; no
recursive expansion of all earlier subtrees is called for.
The original untested DAG has the actual gate choices.

If the width never exceeds N^c for fixed c, the expanded
layers have size at most N^(c+2) when using single tests.
There are at most N rounds and m+1 layers per DAG. The
pairwise coset calculations, storage and path recovery are
polynomial in N,m, including for large groups. One can
choose the next test by trying all remaining ones and
taking the smallest observed resulting width. On promised
tables the correct full leaf never disappears in this
exact procedure. Overflow, not a random draw of a true
path, is the remaining issue.

After all tests the recovered word agrees on P^(-1)(Y),
hence has at most b errors. For the direct schedule use
the verified correction and padding of Q211 Section 4:
append P S^(-1) on at most b moved points, using evenness
and O(n^2) gates per point; public length
max(floor(N^(3/4)),m+h+1000 n^2 ceil(sqrt(N))+6).
Use its small-n conventions. Verify the whole result.
On overflow use the padded source, preserving every-tape
correctness only. On nonoverflow the answer is a function
of the table with fixed public ties, hence identical even
given unequal spellings and over polynomially many calls.
There is no private spelling in an edge label. The arbitrary
relabelings in (F2) are internal compiler data, not gates.

## 5. A width separation with interacting tests

Here is a scaled version of Q211's four-point example.
It separates the procedures for a **specific schedule
and growth order**. It is not a statement about all orders
or about synthesis by other means.

Take L=n^2, d=ceil(log2 L), n>=d+3, and L patches indexed
by distinct d-bit strings. In a patch use two more bits
as four local states 1,2,3,4 in Gray order. Repeat the
action on every setting of the remaining n-d-2 bits,
so each point of the four-point example has

    M=2^(n-d-2)

copies there. Let a=(12), b=(23), c=(34) within each
patch and use subscripts for the patch. In execution order
use optional b_1,...,b_L, then the optional triples
a_i,b_i,c_i for i=1,...,L. Each token is one optional
involution with a short positive NCT implementation: toggle
the differing Gray bit controlled on the patch bits and
the unchanged local bit, complementing controls in pairs
as needed. At least one unused wire remains. Q211's dirty
toggle gives O(n^2) literal gates per enabled token, hence
O(n^4) in all. This is the binary **macro** game; not a
claim for independent optionalization of every gate in
the macro. Take the public target to have action b_i^p_i
in each patch, with arbitrary bits p_i and identity
elsewhere. It has a short word.

**All-raw prefix growth.** At layer j<=L the 2^j first
block choices are distinct, and each can be completed.
Even unrestricted terminal permutations and punctures of
size less than M/8 cannot merge any two by the all-raw
game. In particular this covers a floor(sqrt(N)) budget
eventually. The argument must account for the possibility
of relabelings mixing the patches.

For binary optional involutions every all-raw winner admits
a bijective response at each node: in (211.1) an element
of J can use the two identical replies to the respective
raw letters (I for I and a for a), and an element of zJ
can exchange them. This holds also before restricting k
to a coset, by using the unrestricted winning groups.
Thus each uniform suffix below a prefix is sent to the
uniform suffix below the matched prefix. For every such
matched pair, the mean number of agreements of its full
outside action C with R^(-1) is preserved under transport
of both tables, up to at most the number of punctures when
changing to the proposed new inverse table.

The outside consists of the still unchosen first-block
bits, all triples, then mandatory P^(-1). Assume a match
between two distinct first j choices. Pick any outside
prefix through the remaining first-block bits and its
mate under the asserted tree bijection (empty if j=L).
The resulting **two complete first-block strings** still
differ among their first j bits. Let i be their last
difference over all L positions, possibly i>j. Extend
the matched prefixes to just before triple i. Earlier
patch actions are now fixed, so their contribution to the
difference of the two conditional means is an integer
multiple of M. Later patches have identical means since
their first-block bits agree and their triples are still
uniform on each side. It would not suffice to compare
the unconditional means: patch differences could cancel.

At i the mean number of agreements for complete first bit
r_i is M times the mean number of fixed points of
c^z b^y a^x b^(r_i+p_i) for independent fair x,y,z.
Indeed move P^(-1) to the other side of the comparison
and cyclically permute factors inside the fixed-point
count. The two four-point sums of fixed
points over eight choices differ by one: in the first
multiset a c is a double swap, whereas the second has an
extra 3-cycle in place of that type. Explicitly the first
types are one identity, three transpositions, two 3-cycles,
one double swap and one 4-cycle; the second has one identity,
three transpositions, three 3-cycles and one 4-cycle.
Thus this patch contributes plus or minus M/8. Outside
the patches all points are fixed. The total difference
cannot be smaller than M/8 in absolute value. This proves
the claimed nonmerge by the conditional uniformity above,
including if the relabelings themselves mix patches.

**Ordinary simultaneous tests.** In each patch test the
desired inverse images at points 2 and 3 of just one copy.
For a first-block choice r_i the outside triple must act
as b_i^(p_i+r_i). Indeed a move of 2 to 1 cannot be undone
in that triple, and c would move one of the tested points
to 4. The b choice is then forced. The accepted full raw
language has 2^L prefixes at the central cut with pairwise
disjoint, nonempty continuations. A deterministic DAG on
the **original gate labels** recognizing this language must
keep at least 2^L distinct states there. The probe intervals
overlap; a simple reset on disjoint time intervals would
not suffice.

**Successive transport.** Add both probes for each patch
before going on to the next. With G trivial the reduced
width is at most a constant at every round. To see it,
exhibit a representation of each action-labeled tree.
For a completed patch the first choice is still binary,
but the later three slots are unary on every path. Both
first edges can have identity label, and the unary slots
can carry the same constant total b_i^p_i independent of
the first choice. The true patch action is constant and
all other patches commute with it. Unstarted patches retain
the original binary edges. For the one partially tested
patch store the path in its at most four binary positions,
at most 16 states per level. This gives the required tree
including arities and every leaf injection. By Section 3
the algorithm's reduced width is no larger. All remaining
tests on other copies and local points then pass. This
works with no holes. The compiler does not need to be told
the constant labels used in the proof of the width bound.

## 6. A second mode for interacting constraints: add a whole system

The order of tests might produce a large intermediate tree
even when the simultaneous conditions simplify each other.
There is a way to try the entire system without making
the tuple product in (F3). It has a different width charge.
It also works on a DAG already reduced by earlier rounds.

At U use the rational feature column

    f(p) = (1, [p(y)=x] for x in A_U, y in Y).

One may tensor through any fixed order, using consistent
features at every node. Let L_U be the span of f(p) over
the actual leaves. Each edge e to V induces a coordinate
injection M_e by (F2), extending by zeros for unused input
points. In particular M_e L_V lies in L_U. Compute L_U
from the child bases by ordinary elimination, retaining
independent actual columns. The self-group K_U computed
in Section 3 preserves L_U by permuting feature coordinates.

Suppose the new batch requires A f(p)=0 at the root for a
polynomial-bit rational matrix A. This includes **any**
collection of point requirements: use [p(y)=x]-1 for
each required pair. For example, with second moments one
can require equality of two different Boolean events or
forbid two specified hits from occurring together. Use
only requirements known to preserve at least one desired
path. For the direct compiler, any batch of the address
equations for P works.

Start at the root with Z=L_root intersect ker A. At any
node the current test means f(p) in Z, with Z a subspace
of L_U. Pass to V with

    Z_e = L_V intersect M_e^(-1)(Z),                         (F7)

where the inverse denotes preimage. This equivalence
is exact on every actual leaf. Discard if the constant
coordinate vanishes on the whole subspace. At the final
layer check actual membership; an affine combination of
leaves is never used as a realization.

**Merge during expansion, before descending.** At the
same old node V keep only one reached subspace per orbit
under K_V. To compare Z_e with a previous representative W,
color all ordered pairs of feature indices by the entries
of the rational orthogonal projector onto each of Z_e,W.
Use Q211's color test for K_V on these ordered pairs.
This tests equality after a coordinate permutation exactly,
because an orthogonal projector determines its subspace
and conjugates equivariantly. With degree-one coordinates
present the action of the active pair on features is
faithful for nonempty Y and A_V. Obtain a witness (g,k)
carrying Z_e to W. By definition it comes with an
isomorphism of the **old** child tree. It restricts to
one between the two filtered trees, including when those
trees are empty. Redirect to W using (F5). Different
incoming uses of the same old V may require different
isomorphisms; no compatible global permutation of its
DAG states is asserted.

Process one layer at a time, then delete dead states
backwards and reduce the resulting trees by Section 3.
For recovery, first undo this last reduction as in Section
4. To lift a surviving path through the batch construction,
work upwards on that path. Its suffix already lifts to
an old child path satisfying W. Apply the **inverse**
of the stored (g,k) via the old child self-cosets, by
the same forced-child procedure of Section 4. Prefix its
mate by the old e. This preserves the represented parent
injection and makes the old child meet (F7). There are
at most m transports of a path of length at most m per
batch, not a branching reconstruction.

Thus the additional charge in a batch is the maximum,
over layers, of the sum over old nodes V of the numbers
of different reached K_V-orbits of Z. Enforce a separate
polynomial cap before descending each layer. Each kept
state creates at most two proposals. There is **no factor
N raised to the batch size** in a proposal. Each reached
representative has a description as L_V intersect the
kernel of the root equations pulled back along one path
of original edges, by M_e L_V subset L_U. Keep one such
path, so ranks and projectors can be recomputed by minor
bounds from the original entries with polynomial bit
length. The projector for a basis matrix B of columns is
B (B^t B)^(-1) B^t, or zero for an empty basis.

In particular (F7) forgets equations already implied by
the old continuation span. It handles arbitrary overlaps:
two different tests inducing the same subspace are
indistinguishable on those leaves. Even tests equivalent
only after simultaneous permutation of their coordinates
can merge. This is a sufficient identification, not a
claim that every equivalent Boolean predicate has equal
linear sections. At the other extreme, imposing **all**
images at once with no holes generally leaves only a
target line or zero, and this one-shot search can again
have the many distinct orbit states of prefix growth.
Use separate capped trials for batches and single tests;
neither bound is assumed to imply the other.

## 7. First gap

For unrestricted sources one would need a way to select
tests and schedules keeping the successive reduced trees
polynomial, or another exit before overflow. Many constraints
can release all of their state at once in Section 5, but
I do not know that the same is true when the tested
portions interact by noncommuting updates. A small number
of probes alone does not give the bound. I have not
established unrestricted B.
