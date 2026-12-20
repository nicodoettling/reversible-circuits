# Q25. The ordinary rooted count suffices

20 December 2026. **Author result, unconditional, restricted.**
Use the [December B](plan.md) convention. This sharpens the type
statistic of [Q24](orbit-copies.md) and the [internal repetition
construction](binary-route/copies.md). It can use the entire
color-preserving automorphism group, including odd factors. It
does not require a prescribed group law for the vertices or a
list of their names as part of the output.

## 1. Statement

Let N=2^n, k>=3, R=2^k, ell>=9k, ell<=n. Let C=P^(-1) T_b P
for b!=0 with given endpoint table P, or any fixed-point-free
involution. Give its edges one color. Also color by a basis of a
specified ell-space L of translations on the n bits. Other colors
can be any specified permutations (follow inverses as well), at
most poly(N) in number. Isomorphisms preserve every color, and a
rooted isomorphism maps the specified point to the specified point.
Let U range over unrooted component types and write

    A_U = Aut(U),        T = sum_U |U| / |A_U|.                     (25.1)

This is the number of **rooted** types: the automorphism action
is free since fixing a vertex forces fixing every neighbor and
hence every vertex. In particular |A_U|<=N. All the groups can
be tabulated by trying the root images and following the colors
as in Q24 Section 1. Use fixed tie choices throughout.

**Theorem.** There is a bounded deterministic poly(N) table
construction of a positive n-wire NOT/CNOT/Toffoli word acting
as C everywhere, of length

    poly(n) ( N/R + R T ).                                         (25.2)

A union of components of total size E0 may be omitted when
computing T at additive cost poly(n) E0. This permits charging
few common rooted types plus exceptional points. No subgroup
or descriptor computed by the proof has to be handed to the
evaluator. The only other group theorem needed below is the
odd-order theorem, identified in Section 3.

For comparison B take fixed rational 0<lambda<=1/9, k=floor(lambda n),
d=floor(k/100), ell=9k. Test candidates in a deterministic polynomial
list on the table as in Q24. For d independent b it suffices to have

    T<=N/R^2,            E0<=N/R.                                  (25.3)

The selection, D2.1 assembly, literal leading length
2^floor((1-lambda/200)n), small-size exceptions, public verification
and fallback of Q24 Section 2 then apply verbatim, with k (not ell)
as the saving parameter. This gives exact functionality on every
tape and identical words, including when both descriptions are
given and there are arbitrarily many independent calls, for the
qualifying endpoints. The table condition is not proved in general.

## 2. Rearrangement on a binary register

Identify all n-bit points with the ordered integers [0,N).
The following operations are **ideal permutations**. For each
elementary operation with poly(n) cost one can emit positive
NCT gates on the same wires with discrepancies on poly(n) points.
The errors add, not multiply: permutation disagreement count is
invariant under pre- or postcomposition by permutations. At the end
only, compare to C on the full table and append the exact sparse
even correction of Q24. This convention handles parity without
assuming an odd permutation of the whole register is available.

* Addition of a fixed integer modulo 2^j on any j selected wires
  is a sequence of <=j suffix increments, each done from the
  highest changed bit down by flips on lower bits all one. The
  zero-control case is NOT. A mixed-control flip with an unused
  wire costs poly(n) by Q24. Only a flip specifying **all** other
  wires may require omission, costing two discrepancies. This
  suffices for translations modulo N and for increments on a
  half conditioned on its high bit.
* Reverse an even contiguous interval of length 2m. Translate
  modulo N so the interval becomes [-m,m) modulo N. Pair x and
  -1-x for 0<=x<m. These are bitwise complements. By adding the
  high bit into every lower bit, the matching becomes a high-bit
  flip on lower strings in [0,m). Partition that set into <=n
  aligned binary blocks and use one mixed-control flip per block.
  Undo the linear change and translation. For length 2m+1 center
  the interval at 0. Take the even reversal on [-m,m) and
  conjugate it by incrementing the nonnegative half [0,N/2)
  modulo N/2. Since m<N/2, this pairs -j with j for j=1,...,m
  and fixes zero. Empty intervals do nothing.
* A list of u contiguous pieces partitioning a range can be
  permuted as whole pieces in poly(n) u price and discrepancies.
  Repeatedly move the next desired piece to the front of the
  unfixed suffix, exchanging it with one contiguous intervening
  range by three reversals. In particular two disjoint intervals
  can be exchanged in this way, preserving internal order, even
  with a gap between them. To exchange with a cyclic offset,
  split the two equal-length intervals at the corresponding
  wrap, using a constant number of pieces.
* A row-major u by v rectangle in one contiguous range can be
  transposed at cost and discrepancies poly(n)(u+v). Partition
  the row indices and column indices separately into <=n+1 runs
  of power-of-two lengths. Split each row into runs, then group
  these <=(n+1)u pieces into contiguous rectangles, keeping their
  internal row-major order. Within each rectangle translate its
  start to zero modulo N. Conditional on the high bits being
  zero, permute the two low fields of bits as blocks by controlled
  wire exchanges, and undo the translation. A controlled wire
  exchange is three controlled additions of one bit into another,
  subject to the same fixed high bits. Use the same omission rule
  when there is no spare. Empty bit fields require no exchange.
  Each such rectangle is now column-major. Reorder the <=(n+1)v
  column pieces into the requested transpose. This count does
  **not** operate once on every entry of the rectangle.

Offsets, ties, addresses and the decomposition of every interval
are determined at the compiler. If a resulting interval list is
not initially a partition, include its gaps as additional pieces.

## 3. A finite-group size choice

We use the following elementary consequence of the
[Feit--Thompson odd-order theorem, Chapter I, Section 1, unnumbered
Theorem](https://www.math.uni-bielefeld.de/~rehmann/DML/Planning/essen/feit-thompson.pdf#page=3).
The statement checked in the source is for **all finite groups**
of odd cardinality, with conclusion solvability. We use only that a
nonabelian finite simple group cannot have odd order: its commutator
subgroup is nontrivial and normal, hence the whole group, precluding
solvability. This is a cited theorem, not an audit of its proof.
We give details of the much weaker size estimate needed here so
no effective classification or small-time group input is required.

For every group of composite order m supplied by its full table,
one can deterministically find a proper subgroup of size at least
m^(1/3)/2 in poly(m) time. To check for a proper nontrivial normal
subgroup, take the generated subgroup of all conjugates of each
nonidentity element in turn. If such a subgroup H exists this
finds one, since the closure of any nonidentity element of H stays
inside H. If |H| meets the bound use H. Otherwise if m/|H| is
composite recurse on the quotient and take the preimage. This
multiplies the lower bound on size by |H|^(2/3) relative to the
requested one. If the quotient instead has prime order p, the
order of any lift of a nonidentity element is a multiple of p,
so powering it supplies an element of order p. This subgroup
is proper and large enough since p=m/|H| and |H| is small.

It remains to consider a simple group of composite order. An
abelian simple group has prime order, so this is nonabelian and
of even order by the cited theorem. Take any involution by inverse
pairing. If its centralizer is large enough use it; this is proper
because the center is trivial. Otherwise its conjugacy class I
has size >2m^(2/3). Among the |I|(|I|-1) ordered distinct pairs
of involutions in I some product g!=1 occurs at least
|I|(|I|-1)/(m-1) times. Each first factor is distinct for this
fixed product and conjugates g to its inverse. Their quotients
by one fixed such factor therefore give at least that many elements
in the proper centralizer of g, more than m^(1/3)/2. Scanning pairs
suffices. The normal subgroup recursion halves the order or better,
with polynomial work at each step.

Consequently any explicit group of order >=R contains a
deterministically selectable subgroup Q with either

    R<=q=|Q|<=R^4,   or   Q cyclic of prime order q>R^4.           (25.4)

While the order exceeds R^4 and is composite use the proper subgroup
above: (R^4)^(1/3)/2>=R for R>=8, and each step at least halves the
order. A prime-order group is cyclic by divisibility of orders.
All this concerns just finite permutations on the given table.

## 4. Using the full rooted count

On the entire set of m_U copies of type U choose isomorphisms
to the representative, and act by the direct product of A_U
and a cyclic permutation of the copies. This group acts freely
and commutes with every color. Its order m_U |A_U| is at most
the total size of the copies. If this order is <R, set aside all
its copies; the price in points is at most R |U|/|A_U|. Together
with any declared exceptions this leaves out <=R T+E0 points.
Otherwise choose Q by (25.4), acting on the copies. Its action
is still free. We process each such type separately. There are
at most N/2^ell types since an entire L-row lies in each component.

Choose linear coordinates (z,v) with the ell low bits giving L.
As in Q24 (24.3), Q acts on these rows by row permutations and
per-row offsets. In each Q-orbit of rows choose a base row. Its
stabilizer B maps injectively into the v translations: it acts
by offsets, and fixing a vertex forces the identity. Write
|B|=2^j. Use representatives g_i for the rows in this orbit,
0<=i<q/2^j. Reorder all outer z labels to put each row orbit in
a contiguous range in that order. At each row remove the offset
of g_i and change the v basis, identically throughout this orbit,
so that B gives its last j bits. Points in this range now have
labels

    (i, w, t),         |w|=ell-j,     |t|=j.

If h_t is the stabilizer element for offset t, that point is
g_i h_t applied to the base point with labels (w,0). The global
outer-row permutation, the offsets, and the controlled linear
changes all cost poly(n) N/2^ell by Q24, using another v bit as
needed. Spare rows remain whole. These are exact operations.

**Moderate q.** Fix the same numbering of Q throughout this type.
First put t before w within v, with controlled wire exchanges.
There is now a q by 2^(ell-j) array, with rows in the order
(i,t). Reorder its q contiguous rows by the chosen number of
g_i h_t, then transpose by Section 2. The result is a list of
intervals of length q, each one point orbit with the Q label in
the same order and Q acting by left multiplication. This costs
poly(n)(q+2^(ell-j)) per row orbit. The total q term is at most
R^4 N/2^ell; the other term counts exactly the point orbits and
is at most N/R. In particular no per-vertex change of coordinates
was charged as a row operation.

**Large prime q.** Here B is trivial since q is odd. Order the
q rows by powers of a fixed generator, with this numbering for
the type. After the same offset removal, transpose the q by 2^ell
array directly. The q terms now count the actual outer rows, so
sum to <=N/2^ell. Again the other terms count point orbits.

## 5. Realizing the matching

In these ideal coordinates, on each point orbit C has the form

    (i,g) -> (i',g h_i)

for a fixed h_i in Q: apply commutation to the point named by
the identity. The quotient map pairs point orbits or fixes them.
On distinct paired orbits the shifts are inverses. At a fixed
orbit the shift is a nonidentity involution. Thus in the large
prime case there are no fixed orbits, and each pair of intervals
just exchanges with a cyclic offset. Cost and discrepancies
are poly(n) per pair by Section 2.

For moderate q group the distinct pairs by the shift on the
first orbit (fixed ordering), and group fixed orbits separately
by shift. There are <=2q groups per type. Each occurrence of a
group needs the identical permutation on q or 2q positions.
By a piece permutation of the point-orbit intervals, make each
group's occurrences consecutive, with the two paired intervals
adjacent in the stated order. For u occurrences, transpose this
u by q or u by 2q array. Now each requested local transposition
just exchanges two intervals of length u. Do at most q of these,
then undo the transpose. Thus the group costs poly(n)(u+q).
Including arrangement and undoing, the sum is at most

    poly(n)( N/R + R^8 N/2^ell ) <= poly(n) N/R.

There is no cost assumption about efficient instructions for the
group law of Q. Undo all ideal alignments by reversing the actual
words in the corresponding order. Their errors on the inverse are
the same as on the forward operations. Including the skipped points,
the discrepancy from C is bounded by the expression in (25.2)
plus poly(n) E0. The emitted word and C are even, so the exact
residual has the same cost by Q24 Section 1. This proves (25.2).
All operations used polynomially many table scans and polynomial
bit lengths in N at fixed public constants.

**Scope.** Any free group of order >=R^2 commuting with the colors
implies T<=N/R^2: rooted type is constant on its point orbits.
This is just a sufficient witness, not needed at the compiler.
The bound also applies when different components exhibit unrelated
symmetries. Unlike the bound with the power-of-two part of the
automorphism order, no further divisibility hypothesis is needed.
The price is the larger translation dimension ell>=9k. Unlike
selecting the symmetries of a specified graph, selecting that
many good translation colors without a supplied list is still
open. For the Toffoli split of Q24 one can reduce lambda to
1/1000 so ell<=g and the hypothesis (25.3) holds on witness
directions, but this does not find them.
