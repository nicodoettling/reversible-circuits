# Exact synthesis at a cyclic cut

20 December 2026. [Checkpoint](feedback-checkpoint.md),
[previous recurrence](recursive-cut.md), [December B](../plan.md).
**Unconditional partial result.** Changing the free layers to
centralizers of single cyclic shifts gives an exact table algorithm
for an alternating three-layer product. It finds *all three factors*
in the same model, not just some implementation. More generally the
unrestricted recursion can operate on paths of single permutations
with a decidable two-edge join. I have not obtained overlap for
arbitrarily long paths.

## 1. A universal format

Use N=2^n, any fixed polynomial bound on positive n-wire NOT, CNOT,
two-control Toffoli words (distinct wires, rightmost acts first).
Take disjoint fields of k and l bits with a=2^k, b=2^l. Let S,T
increment the respective fields cyclically, fixing all other bits.
Allow k+l<n. Write C(S),C(T) for the corresponding centralizers
on the full set of N points. A member of C(S) is exactly

    (z,u) -> (f(z), u+c(z) mod a),

where u is the k-bit field and f is an arbitrary permutation of
the other bits. Inspect u=0 then commute with S to see this.
In particular all choices in a layer are free, even if they have
no short source spelling. Render at cost poly(n) N/a: implement the
offsets before f. For each fixed z split a constant addition into
increments on binary suffix registers, highest affected bit first
within each increment. A fully controlled flip might have no spare
wire; omit just such flips, charging two discrepancies apiece as in
[Q25 Section 2](../rooted-types.md). The permutation f uses string
swaps with an unused wire. The other type costs poly(n) N/b.
These are ideal layers: an individual one may be odd. Disagreements
add by invariance under permutations. At the end compute the residual
on the entire table and correct the even permutation by sparse triples
as in [Q24 Section 1](../orbit-copies.md), once, at polynomial cost
per discrepancy. The target is even at n>=4.

Take e.g. k=l=floor(n/3); the remaining bits are ordinary uninitialized
wires. Every original gate can be moved off the first field into its
complement by swapping its involved first-field wires with at most
three uninvolved remaining wires, then moved back. Both moving
permutations are in C(T); the gate off the first field is in C(S).
Thus **all** original inputs fit an alternating word of polynomially
many layers. This also works for balanced fields with no remaining
wires: to swap one bit of each bank first move both bits to the
respective high positions by separate local permutations, then use
three CNOTs between those high positions. Adding half the target
modulus conditional on the other high bit is in the target shift's
centralizer. Undo the local permutations. This implements the same
move-off argument with constant overhead.

## 2. A table-only algorithm for C(S) C(T) C(S)

Given a table P, put S'=P^(-1) S P. Seek a permutation R that
commutes with S and S', satisfies R^b=1, and induces permutations
with **all cycles of length b** on both the S-orbits and the
S'-orbits. Orbits in this paragraph mean the actual sets of a points.
This is necessary and sufficient for

    P = U2 V U1,    U1,U2 in C(S),    V in C(T).                 (1)

Indeed take R=U1^(-1) T U1; then P R P^(-1)=U2 T U2^(-1).
Conversely the pair S,R acts as disjoint copies of a regular
a by b grid. From a base point the strings S^i R^j x are all
distinct for 0<=i<a, 0<=j<b, by the induced row cycle condition.
Number these grids onto those of S,T to obtain U1 commuting with
S and carrying R to T. Use S,P R P^(-1) similarly, taking the
opposite identification to get U2 carrying T to P R P^(-1).
Then U2^(-1) P U1^(-1) commutes with T as required. Numberings
and all choices below use least table order.

**Construct R.** Make the graph with the two directed colors S,S'.
Partition into connected types, respecting both colors. Between
connected copies, try every image of one base vertex and propagate
both colors and their inverses, checking consistency and bijectivity.
This lists every isomorphism in poly(N) time, including the full
automorphism group of a representative. Fix identifications to
that representative. A commuting R permutes the copies of each
type and acts between them by such isomorphisms.

For each type with m copies, call c<=m allowed if c divides b and
there is a representative automorphism g satisfying

    g^(b/c)=1 on points; all induced cycles on BOTH families
    of rows in this copy have length b/c.                       (2)

Test by direct scans. In a cycle of c copies under a valid R, the
c-step return is such a g: every row must first return to its own
copy and takes b steps to return to itself. Conversely arrange c
copies in a cycle with identity identifications except for g on
the wrap. Then R^b=1 and every row cycle in either family has
length b. No compatibility between different types is needed.
Consequently one just tests whether m is a sum of allowed sizes
with repetition, by integer dynamic programming (or divisibility
by the least allowable size, since all divide a power of two).
Construct using these cycles, or reject if impossible. This proves
the exact test and synthesis, including unequal bank sizes, single
copies and arbitrary unused coordinates. In particular it avoids
enumerating an exponential number of choices of isomorphisms across
the copies. The order test on points prevents an extra offset on
returning to a row.

All work is bounded poly(N). The three-layer output is identical
for every spelling of a qualifying P. In contrast with a test that
only renders a short circuit, (1) can also be fed to the next
round of the same recursion.

## 3. What remains for unrestricted inputs

Use a bipartite graph of explicit permutations. Left vertices are
conjugates of S, right vertices conjugates of T. An edge means
commutation and the regular grid property above. Use side tags
even when a=b. The prescription in Section 2 with S replaced by
any left vertex and S' by any other is a polynomial-time **common
neighbor algorithm**, also on the opposite side by symmetry. It
needs neither of the original spellings. Do not list the graph.

Write a capacity-t state as

    C(S) C(T) C(S) ... C(T) C(S)

with t occurrences of C(T), identities allowed. Equivalently, a
path of 2t edges from S to P^(-1) S P suffices, with a prescribed
P. For each edge choose a bijection F taking its two vertices to
S,T by grid numbering. Use F as the prefix after the corresponding
layer, starting at identity and ending with P after the extra last
layer. The ratio of consecutive prefixes centralizes the standard
shift at their shared vertex; at the two ends this is S. Conversely
pull back the shifts at the layer boundaries by the actual prefixes;
the consecutive vertices are simultaneous conjugates of S,T.
This explains why the graph concerns whole words, not only a
coordinate prediction.

Pad t to a power of two O(s(n)+1). At a balanced split the shared
left vertex is the **single table** U^(-1) S U for the first child
U. Two U's with this table differ on the left by C(S). Replace U
by the deterministic cycle numbering taking its vertex to S and
compensate in the free end factor of the other child. This preserves
both capacities.

In the path model one can do better. Replace any interior vertex
by the least of its odd powers in table order. These are precisely
the generators of its cyclic subgroup, and every such replacement
preserves both neighboring grids: it just permutes one coordinate
in each grid. Keep the two outside vertices oriented as specified.
Renumber the edges after the changes. Thus no extra layer or
enlargement of the centralizers is needed.

Thus the precise remaining operation can be stated without any
circuit syntax. Given a path of 2t edges between left vertices,
return another path of that length with the same ends. For all
paths with those ends require overlap >=2^(-ceil(C n/floor(log2(n+2))))
on the law of the middle **cyclic subgroup alone**, for fixed C, in
bounded poly(N,s) work. At length two this is solved exactly above.
If achieved at larger dyadic lengths, apply [recursive cut Section
3](recursive-cut.md) directly on paths: replace the path, normalize
the middle generator, recursively refresh both halves, concatenate,
and repeat n^2 divided by the overlap bound times. Given equal
middle subgroups the recursive
endpoint pairs agree. The same induction gives exp(-n^2/2) distance
of full paths and total polynomial work. Grid numberings, rendering
and final correction are deterministic postprocessing. Length is
poly(n,s) N/min(a,b), hence e.g. pad to 2^floor(3n/4) for the
one-third fields with [Q32](../fixed-subcubes.md) finite conventions.

**Actual local update at every length.** In one pass replace all
odd vertices by the canonical common neighbor of their adjacent
even vertices. This preserves validity, length and ends and makes the output
identical whenever the even subsequences agree. One can next
replace all interior even vertices, again simultaneously. This
removes arbitrary choices at either parity in its own update, but
I have no proof of middle-vertex overlap for paths with unrelated
even subsequences. The four-edge case is the first dyadic
length not settled by the two-edge argument. No conclusion that
alternating the updates mixes is used.

## 4. Earlier binary variant

For the [checkpoint](feedback-checkpoint.md) model fix the read
schedule x_i += y_j and all address tables x_t on the input records.
Before each read allow y += F_t(x_t), with one last such layer.
At every read require all unmodified address bits equal, and equate
the change in x_i to the initial y_j plus the sum of all j-th
function entries addressed through that read. Equate each terminal
payload change to its analogous sum. These are linear equations in
the unknown table entries, necessary and sufficient by induction.
Choose free coordinates zero in fixed elimination order. This removes
all payload spelling given the addresses, but does not choose the
internal address tables from the endpoint. The cyclic version above
gives the stronger actual local synthesis.
