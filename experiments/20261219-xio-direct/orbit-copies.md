# Q24. Repeated component types give short exact words

20 December 2026. **Author proof, unconditional, restricted.**
Use the [December B](plan.md) convention. No public annotations,
ancillas, symbolic gates or input-dependent length are used. The
combinatorial input is the [seed selection note](binary-route/orbits.md).
There is a useful sufficient statistic for synthesis even without
its seed conditions: *the total size of one copy per type*, not
the number of copies or the largest component alone.

## 1. One translation conjugate

Let P be the given permutation table on n bits, N=2^n, b nonzero,
C=P^(-1) T_b P, where T denotes translation. For any specified
k-dimensional subspace L of input translations, draw the graph
whose edge colors are C and the translations by a fixed ordered
basis of L. All are involutions. Isomorphisms preserve each color
individually; they need not fix a root. Write

    S(C,L) = sum over unrooted component types U of |U|.           (24.1)

**Lemma.** For k>=2 and n>=4 there is a deterministic table
construction of a positive n-wire NOT/CNOT/Toffoli word for C
of at most

    poly(n) ( N/2^k + S(C,L) )                                    (24.2)

letters. It takes poly(N) bit work. Any labeled isomorphism
commutes with translations by *all* elements of L on its domain.
Hence a new basis for the same L does not change S.

To prove this, choose linear coordinates (z,v) with the k last
bits giving L. Each component is a union of whole rows z, where
one row has 2^k points. Number the rows of each type by the rows
of its representative. A color isomorphism from a copy to the
representative has form

    (z,v) -> (r(z), v + a(z)).                                    (24.3)

Indeed translate the point (z,0); the r are distinct by injectivity.
There is no need to evaluate the functions r,a as general n-bit
tables. To find the isomorphism, try each image of a fixed root
in the representative, then follow all colors simultaneously,
checking consistency and bijection. A connected component admits
at most one map for any given root image, so ordinary table scans
and fixed tie choices suffice. This determines all representatives
and all relabelings in polynomial time in N.

Within each type, write the multiplicity as a sum of distinct
powers of two. Divide its copies into the corresponding groups,
and for a group of 2^j copies give them numbers 0 through 2^j-1.
For every row r of the representative allocate a block of 2^j
consecutive outer row numbers **starting at a multiple of 2^j**.
Allocate across all groups and types in decreasing j, breaking
ties canonically. This fills the outer row space exactly, since
a type on u rows with multiplicity m requests um rows. All prior
allocations at a block start are multiples of its size. The
assigned row for copy i and representative row r is the block
start plus i. This construction needs neither a power-of-two
component size nor a separate type register.

Apply the v offsets of (24.3) controlled by each old z, then the
permutation of outer rows just described. This change of coordinates
and its inverse cost poly(n) N/2^k: a mixed control for an offset
has at least one unused v wire, and any permutation of the outer
wires uses at most N/2^k swaps of outer strings, each with a spare.
For a controlled flip use the positive borrowed-bit recursion in
[Q21](balanced-pool.md) Section 2, using NOT conjugations for
negative literals. For each string swap go along a single-bit path
then reverse all steps except the last. Linear wire changes use
elimination and three CNOTs per wire swap.

For j>=1 all copies in a group now require the **same** matching
on the remaining n-j wires, independently of the j low row bits.
For a representative edge, use a swap of the two strings formed
by the respective block prefixes and v labels, omitting precisely
those j bits. This swap has at least one spare, acts on all 2^j
copies at once and touches no other group. Even if different groups
omit different sets of bits, each completed swap is supported in its
own group. At most n+1 groups per type gives poly(n) S total cost.
The j=0 groups left over contain at most S points altogether.
Their combined matching is even: C has N/2 transpositions and all
already applied groups have even sign. Implement the whole leftover
by pairing its transpositions and using the sparse even rule, not
by assuming a single transposition on n wires. Concretely a pair
of disjoint swaps is a product of two 3-cycles. A specified 3-cycle
costs poly(n): align its three points with the all-ones vector and
two distinct one-bit neighbors by an affine map. Partition the
coordinates into two balanced sets separating the two named bits.
Flip each of these bits controlled by all bits of the opposite
set. The supports of the flips intersect at the all-ones vector
alone, so their commutator gives the triple or its inverse. Each
has a spare at n>=4. Undo the alignment. Undoing the row and
linear changes finishes the proof. Only the definitions of the
graph and table entered the choices.

A useful variant charges all points of any additional component
types as exceptional. If the rest have at most R rooted types
and size at most m per component, then S<=Rm+exceptions. A union
of components on which rooting gives the asserted bound suffices:
choose one representative from this union for each type present
there. Conversely, an individual large orbit need not invalidate
(24.2) if replicated often enough.

## 2. Passing from conjugates to the endpoint

Fix rational 0<lambda<=1/8, k=floor(lambda n), d=floor(k/100).
Use a deterministic public list of candidates computed in poly(N,s)
time from P, separately for every b. Keep b if it has a candidate
L of dimension k with

    S(C,L) <= N / 2^k.                                              (24.4)

This includes a qualifying candidate of larger dimension: take
a k-subspace, since deleting colors can only split a representative
into smaller components whose combined size is the old size, with
identical splittings on isomorphic copies. Changing a basis first
does not matter. One may also take a directly computed sufficiently
large space of commuting translations, using the simpler form in
D2.1 below. Select d linearly independent passing b by scanning
in fixed order. They may use **different** subspaces L.

**Claim.** When this succeeds the full comparison-B result holds
with zero gap and eventual length 2^floor((1-lambda/200)n).
This passes the *actual words* of Section 1 to D2.1, not a choice
of unprinted coordinates. The only previous-campaign dependencies
here are the deterministic parts of direct/orbits-v1.md (D2)
Sections 2-5,7 and direct/orbits-v2.md (D2.1), at the path and
uncommitted base 1172f72 in the plan. SHA-256 rechecked:

    3f1e63071ad744a2b9a65b4af16959ebdde7fece58c6053a8d34f06ec31afe14
    ad335878dd065a27d0e727c1314f495bdf8e1775463fc24ea79fac42fabf45a2

Here are the interface and costs. D2.1 requires exact C_i for
the chosen b_i, not normalizing words. Every product C(t) of
the corresponding subset costs poly(n) N/2^k, by (24.2). The
products are a free additive action by independence. Use its
phase given by the index t of the least image, and its orbit
coordinate chart R with c(R(j,z))=j and C(t)R(j,z)=R(j+t,z),
as in D2 Section 4. Set D=2^d, p=6d, J=2^p (the bin size called
P in D2.1). D2 Section 3 gives its pinned-bit cost
poly(n) N/2^floor(k/2): the inputs of the probe are exact
permutations, the averaging is implemented by scanning the table,
and all probe disagreements are repaired. Phase bits use at most
poly(n) D^3 copies per probe by D2 Section 4. The phase sort of
Section 5 then costs poly(n) J^4 D^3 N/2^floor(k/2), including
comparisons on the three borrowed bin bits. The completed
block table is within E=DN/sqrt(J)+6N/J of the arranged permutation.
D2.1's assembly uses at most O(dD) copies of the sort or inverse
and exact C_i, plus replicated suffix words and a repair on at
most N/D+(4dD+1)E points. Thus the total price is at most

    poly(n) (N/D + D^28 N/2^floor(k/2)) <= poly(n) N/D.

Indeed floor(k/2)>=50d and J=D^6. Use d>=2 and p+3<=n
eventually. Full verification and positive padding with at least
six spare slots, direct fallback on failure, and the same finite
exceptions as [Q22](threshold-layers.md) give exact functionality
on every tape even outside the class. In particular at n=1 one
cannot prescribe a common length for both endpoints. On passing
tables all choices including the complete expansion and padding
are deterministic functions of the endpoint and public parameters.
Unequal descriptions and any number of fresh calls therefore give
identical complete words. Generation is bounded poly(N,s).

## 3. What is known about selecting the directions

For instance fix g=floor(n/10), lambda=1/80, k=floor(g/8), and
c=1/10000. If an endpoint has some spelling with <=(1+c)n
Toffolis and unrestricted affine gates, split it as F3 F2 F1
with at most floor((n-g)/2) in F1 and floor((n-d)/2) in F3,
filling these capacities up to the total. Then

    t2 <= (g+d)/2 + cn + O(1),             d+2cn <= g/32

eventually, where t2 counts Toffolis in F2. By Section 1 of
[the selection note](binary-route/orbits.md), in the coordinates
after F1, a g-space of input translations becomes translations
and for each b in a d-space the conjugate C_b becomes a translation
conjugated by F2. For **any** k of those independent translations
the colored components have size <=2^(k+t2+1); the rooted types
number <=2^(2t2). The latter follows since translations from a
space of codimension <=2t2 commute with every color. Hence the
witness bound S<=2^(k+3t2+1) satisfies (24.4) with slack.

The existence of a suitable space in those coordinates does not
itself yield comparison B. A choice using the supplied spelling
need not be common to equivalent inputs. Enumerating all bases
of linear size is not a polynomial-in-N search. Two **constructive**
sufficient cases are:

1. The witness space contains k coordinate directions in the
   actual input coordinates, or a suitable subspace is in a fixed
   polynomial-in-N list. For coordinate spaces try all subsets;
   test (24.4) directly, without access to the witness.
2. Use the fixed-size seed search and the diagonal pair tests in
   Sections 2-4 of the selection note. For example its Section 4
   coset conditions suffice, with the displayed parameters, for
   each of d independent b. The weaker mass variant also suffices
   when a seed has m<=2^(.55g), dim H>=.9g and at most
   2^(2t2) rooted types. Indeed the exceptional mass is then
   <=N 2^(-.22g), and good components after selection have size
   <=2^k m with no more rooted types than before. Their sum with
   the exceptional charge is <N/2^k eventually. The final test
   remains (24.4).

No rank or uniqueness condition is imposed on the targets of the
middle gates. Unlike a dictionary of displacements, this test
permits arbitrary colored matchings within each representative.
The orbit criterion still depends on finding a good L. Neither
the seed test nor the general deterministic list is proved to work
for every short spelling, including every spelling at the linear
Toffoli bound above. This is a restricted construction, not a
general removal of the excluded assumption.
