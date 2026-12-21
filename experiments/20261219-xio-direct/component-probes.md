# Q134. Correcting a probe by simultaneous alternating-group selection

20 December 2026, resumed fork at 146675c. **Author proof of a
constructive implementation lemma.** This improves the uniform
multiplier of [Q108](exact-probes.md), not the status of the
[comparison B question](plan.md). The printed program can reveal
the spelling of the supplied word.

## 1. Statement

Use N=2^n, positive NOT, CNOT and two-control Toffoli with distinct
wires, rightmost acts first. Let Z be any supplied word of length
L=poly(N). Fix r>=3 of its input bits and choose one bit of its
output. With the remaining n-r bits as context, perform a specified
three-cycle on the r-bit register exactly if the output bit is one
on the pinned input. All other points are fixed; no actual input
bits need to have the pinned values. The register may initially be
in any state. A fixed affine injection of the context is allowed.

**Claim.** Deterministic bounded poly(N,L) work suffices for a
literal word on the same wires with cost

    (L+1) 2^O(sqrt(n) log(n+2)).                                  (134.1)

In particular, for a sequence of nested probe operations, each
including a poly(n) multiplier and addition of poly(n) gates, depth
o(sqrt(n)/log(n+2)) still costs only (L+1) 2^o(n), provided the
input to each operation is a single word of the preceding size.
Additional multiplicities must be charged separately. This statement
does not convert a family of exponentially many distinct addresses
to one short query.

Three changes from Q108 matter. Use the raw, possibly faulty trials
only by **conjugating triples**, so eight labels per row suffice
even without fixed points. Encode the tuple by all its deviations
from the correct action, charging the total, not a dense array.
Finally select generators for **all component sizes at once**.
No stage for one size needs the output of a stage for another size.

## 2. Sparse errors before powering

First take r=3, with row labels a,b,c,u,v,w,d,e in that order and
the pinned value named a. For larger r apply this case leaving the
additional pinned bits in the context. To isolate the desired
setting, commute the resulting simultaneous triples with one
fixed triple of r-bit patterns meeting the desired triple in just
one point and disjoint from all other copies. Two unshared patterns
can be chosen with that same additional setting. Relabel the
result by an affine permutation of the r bits. The same relabeling
works for r=3; two different nonzero differences over F2 are
independent. Complete an affine input injection to an affine
permutation before Z. These steps use the polynomial-cost local
triple implementation of [Q24 Section 1](orbit-copies.md).

Write log for base two, and choose

    B = max(2,ceil(sqrt(n)/ceil(log(n+2)))),
    J = 2B+1,  p = ceil(2n/B),  s = 8,  H = 8B.

Use [Q108 Sections 2-3](exact-probes.md) **only through the raw
trials**, not their powering, anchor or correction arguments. Here
are the needed details with the smaller value of s. For requested
bit j put V=Z^(-1) (y -> y+y_j t) Z with t nonzero and t_j=0.
Choose t by table scans so at most 4s moved points have a partner
in the same row, by averaging over t. Exclude all such rows and
individually supply their correct local actions in each trial.
Exclusion does not change V.

Link two rows when V has a pair between them. The simple row graph
has degree <=8. In each of J trials color active rows by p bits. An
edge between active rows of equal color is a defect, indexed also by
the trial. Mark both endpoints and the rows of V(a),V(b),V(c) of
each endpoint, including excluded rows. Defects are adjacent when
their marks intersect. Use the forest construction of the
[incidence review](review-q9-q11/probes.md), Section 2:

* Forbid connected B-sets of possible defects forming a forest in
  each trial. There are N 2^O(B log(B+1)) such sets at most, by
  traversals in a graph of degree O(J). Independent random binary
  multilinear polynomials of degree <=2B-1 for each color bit give
  independent values on up to 2B rows: distinguish one row from
  the others with a product of distinguishing literals. Thus the
  probability for each set is 2^(-pB), by forest independence.
  The expected count is o(1). Fix coefficients by conditional
  expectation using linear equations for each event. This uses
  poly(N) work, since the number of coefficients per bit is
  at most (n+1)^O(B). For the finite startup range use direct
  tables of triples.
* Keep a spanning forest of the actual defects in each trial
  for analysis. Edge marks are unions of fixed endpoint marks.
  Connectivity and the marked unions are unchanged. Each resulting
  cluster therefore has <B retained edges across all trials; if
  there were more, a connected B-set could be grown. There are
  <=2(B-1) endpoint occurrences counted by row and trial. Use
  singleton clusters elsewhere. Clusters have at most H rows.

Let G be the desired product of (u a v) in the true rows. In each
trial visit colors in order. With M,L0,T the products of (a b c),
(a u v),(u v w) on the participating rows of one color, use

    (product of (u a v) on those rows) [[V M V^(-1), L0], T]^(-1),
    [X,Y]=X Y X^(-1) Y^(-1).

An unpaired participant (no incident defect in this color) interacts
with no other participant, even via V images. If its a moves the
inner commutator is trivial there. Otherwise it gives (a V(b) u)
and the outer one gives (u a v). Thus the net action is G there
and restores the external points used by that participant. A faulty
participant can affect only its six named points and the three
listed images. These are all in its mark. Consequently the raw
trial words A_i preserve each cluster C, have strict majority G as
whole permutations there, and satisfy the stronger bound

    sum_i |{z in C : A_i(z) != G(z)}| <= 18(B-1).                 (134.2)

Indeed factor out the disjoint unpaired operations in each color
and compare to its ideal color product. Each defective endpoint
costs at most nine positions. Hamming distance is bi-invariant,
so composition, including the individual excluded-row operations,
costs at most the sum. The A_i need not be even on subcomponents.
Row color equality has a binary formula of depth O(B log(n+2)):
expand the polynomials, balance the XORs and test the p bits and
exclusions. As in the incidence review, conditional triples via
commutators cost 4^depth times poly(n). Thus trial cost is at most

    (L+1) 2^O(p+B log(n+2)).

## 3. Use only triple conjugates

Put D=(u b c), E=(a d e) simultaneously in all rows. For each
trial use the individual triples of A_i D A_i^(-1) as three-element
sets. Form components by joining each such set and joining each
whole row. They refine the clusters and have m points, 8<=m<=8H.
The A_i themselves need **not** preserve these components. But
every local row triple and every conjugated triple preserves them
and is even on each. In particular

    M_i = [A_i D A_i^(-1), E]

has a strict majority value on each component, namely the product
of (a b d) on its true rows. To see it, on the containing cluster
more than half the trials are exactly G. On a false row D and E
commute, and on a true row G D G^(-1)=(a b c). Restrict the
resulting equality to the component. This is a majority of group
elements, not separate votes at individual points.

Choose O(n) binary linear hashes of the row index into
ceil(log(4H^2)) bits such that on every cluster some hash is
injective. A random hash has collision probability <=1/8 per
cluster by the union bound. Greedily minimize the sum of colliding
pair counts on as-yet-unseparated clusters by conditional expectation,
then drop separated clusters. Repeat until none remain.

For each hash form one tuple consisting of all row triples for
each hash value, and for each i and value the conjugate by A_i of
D restricted to that value. These operations are literal words;
restriction is on the **source** row before conjugation. Products
over values give the unrestricted D conjugates and E, so each M_i
is a word in the tuple. On a component with an injective cluster
hash this tuple generates Alt(m): it includes the individual row
triples and each individual conjugated triple there. Alternating
groups on intersecting triples generate the alternating group on
their union by the overlap argument of Q108 Section 5. Thus the
component definition gives precisely the connectivity needed.

## 4. Simultaneous selection

Here is the finite interpolation rule needed at each node. A tuple
of arity k lives in Alt(m), with 8<=m<=M. Given a list of U actual
tuples (one or more m allowed), prescribe answers only on tuples
generating their Alt(m), equivariantly under isomorphism of marked
groups. For one output coordinate a single word in k letters and
their inverses suffices, of length and construction cost polynomial
in k,U,M! with absolute exponents, apart from computing the
prescriptions themselves. There is **no** prescription on a
nongenerating tuple. Its output automatically belongs to the
subgroup of its entries.

In fact, for two surjective evaluations with distinct kernels,
the second kernel maps onto the first alternating group by
simplicity: containment would give a surjection between the
two simple groups, hence an isomorphism and equal kernels.
This reasoning includes unequal sizes, whose orders differ.
Breadth-first search in the pair of evaluations finds any
desired triple on the first and identity on the second, or
detects equal kernels, in poly(k,M!) cost. Keep one tuple per
kernel. To prescribe a triple on a representative and identity on
all others, use a balanced commutator tree over the rival kernels.
Work down from the requested triple via
[(a b c),(a d e)]=(a b d). At each leaf solve just a pair as
above. Every rival vanishes at some leaf and hence at the root.
With no rivals use ordinary search. At most O(U^2) copies of
leaf words occur per tree. Multiply for the O(M) triples of each
requested even answer and all representatives. This is the
pair construction of the [finite-word review](binary-route/probes.md)
without the small-image requirement. No estimate polynomial in M
alone is being asserted.

Apply it first to each hash tuple on all actual components. The
arity is poly(B). The **number of distinct inputs**, after indexing
points in each component locally, is at most 2^O(B log(B+1)).
Indeed encode the containing cluster using O(B) rows in fixed local
order. Give their truth bits and hash values, then the list of
exceptions (trial, point, image) from (134.2). This determines
all hash tuple entries there. A subset and relabeling to specify
the restriction to one component still take O(B log(B+1)) bits.
This is counting only: compute actual tuples on the full table
and deduplicate. The hidden description of a cluster need not be
printed.

For a generating tuple, output three entries:

1. two generators of its alternating group, selected by the first
   pair of words giving generators in a fixed length-lex ordering;
2. the majority of the M_i, or identity in the absence of one.

The first choice is equivariant: enumerate shortest first words
for group elements by breadth-first search, then test pairs in
fixed order. Two generators exist: for odd m take the long cycle
and (1 2 3); for even m take the cycle on 1,...,m-1 and (1 2 m).
The conjugate triples overlap and cover. Both selections are
polynomial in the tuple arity and M! and depend only on marked
group operations and equality. On nongenerating inputs the first
two outputs cannot generate the group, regardless of the third.

Merge the returned triples along a balanced binary tree of hashes.
On the joint six entries, when they generate Alt(m), output the
left triple if its first two entries generate, else the right if
its first two entries generate, else three identities. This is
again equivariant. On nongenerating joint inputs the output stays
inside a proper subgroup. Hence at every node its first two
entries generate exactly when some descendant leaf generated;
in that event the third entry is correct. A failed projection
cannot turn into a spurious winner, even if two losing triples
together generate the whole group. The number of distinct joint
inputs at any merge is at most M (M!)^6. Use M=8H throughout.
At the root every component has a winner. The third entry,
relabelled by a rowwise affine permutation, is the requested G.

Crucially, the words at each node are computed for all actual
restricted tuples together. No component identifiers occur as
literal controls. Each round can compute the next restrictions
by evaluating the obtained words. Including each repeated copy,
the leaf and each merge increase length by at most
2^O(B log(B+1)). With O(log(n+2)) levels the log multiplier is

    O(p + B log(n+2) + B log(B+1) log(n+2))
       = O(sqrt(n) log(n+2)).

All enumeration sizes, word lengths relative to L+1 and table
operations are bounded by poly(N). Negative occurrences simply
reverse a positive word. This proves (134.1). For n<3 there is
no such pinned triple query. At n=3 individual swaps follow by
conjugating a Toffoli with NOTs. At other bounded exceptional
sizes direct controlled triples suffice. All choices, including
deduplication and ties, can be deterministic. The construction
does not assume any distribution of inputs or of the answer bit.
