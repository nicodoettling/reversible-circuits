# Selecting by pair displacements, or bypassing selection by row packets

20 December 2026. **Keep, partial; author proof.** [December B](../plan.md),
N=2^n, binary addition, rightmost acts first. Only the explicit endpoint
table is used. Fix b nonzero and C=P^(-1) T_b P. Use any constant-size
seed as in [orbits](../binary-route/orbits.md) Section 1 containing C;
try all such seeds in fixed order. Let R be its rooted equivalence.
C permutes the R classes: transport roots along the C edge of a rooted
isomorphism and apply involutivity. Neither test below requires translating
the seed component partition or its diagonal orbit partition.

## 1. Literal selection

Form the linear space

    D = span { (Cx+x)+(Cy+y) : x R y }.

Test that no two distinct members of an R class agree modulo D. Compute
H, the translations preserving R as a relation, by scanning the table.
If dim H >= ell, take the first ell independent directions in H.
**Proved:** the resulting rooted count for C and T_L is at most the
number of R classes. Indeed along a pair of paths from x R y with
identical letters the two positions remain related, and their difference
modulo D remains x+y modulo D. If one path returns to its root, the other
ends in its own root's class with its own root's residue, so returns too.
The two loop languages thus coincide, which gives the rooted isomorphism
by mapping the endpoint of each word to its counterpart. This applies to
the requested colors only. No freeness or component-size test is needed.

For the split P=F3 F2 F1 suppose in z=F1(x) coordinates the seed colors
commute with translations K of dimension q and the actual R classes
are exactly the K cosets there. Write

    F1^(-1)(z)=Mz+c+e(z),      e(z) in E,   dim E <= t1,

where t1 counts Toffolis. This follows by propagating their target
directions through the later affine parts in the inverse word. Then
D <= E since related points differ in z by the same element of K
before and after C. The residue test succeeds if MK intersects E
trivially. H contains the n-2t1 or more input translation dimensions
propagating as translations through F1. Thus this selects an actual
L, even if the seed components do not fill cosets. Take ell=k and
q>=k using [additive rooted synthesis](../binary-route/rooted.md)
or ell=9k and q>=2k with [Q25](../rooted-types.md).

## 2. Bypassing L with ambiguous rooted classes

**Proved sufficient condition.** Keep the split and common K symmetry
of the seed, but allow every R class to be a union of up to f K cosets
in z, for fixed f>=1. No transversality, H, or separation within these
classes is needed. Put a=2t1 and u0=f(q+t1). There is a deterministic
poly(N) construction of C on the same wires with positive NCT length

    poly(n) ( 2^(2f) N/2^q + 2^[u0 + f(2a+2u0)] ).                (1)

Use the hypotheses only for the price proof. Call the preimage of a
K coset a packet. All within-packet differences lie in the same unknown
V=MK+E of dimension <=q+t1. For a class B put S_B=span(B+B).
Its image modulo V has dimension <=f-1, by subtracting a basepoint
from one representative per packet.

Start U=0. Whenever S_B has rank >=f modulo U for some B, add f vectors
from it independent modulo U. A nonzero combination lies in V and
outside the old U. Thus dim(U intersect V) increases at least one per
step, and u=dim U<=u0. At termination every B meets <=2^(f-1)
cosets of U. This is a greedy **common row space** from the partition,
not identification of V. All choices use binary elimination with fixed
ties. Use linear coordinates with U low and call its cosets rows.

For each B split the directed edges (x,Cx), x in B, by the ordered
pair of source and target rows. There are <=2^(2f-2) chunks per B
since CB is a class. Keep only increasing row pairs, and within a
single row keep increasing low endpoints. This retains each matching
edge exactly once. Index a nonempty chunk by its literal list of low
endpoint pairs in sorted order and a flag for same versus distinct rows.

To bound the dictionary, the full directed edge set from one packet
is a translate in X times X of

    { (M h+e(z+h)+e(z), M h+e(z'+h)+e(z')) : h in K },

where z'=F1 C F1^(-1)(z), by commutation. The function e has a period
space of codimension <=a: propagate differences in the inverse word
requiring both controls unchanged at every Toffoli. Hence there are
<=2^(2a) shapes. **For a nonempty intersection with a specified row
pair**, choose a surviving edge as origin. Its two low offsets cost
2u bits; recentering at it just chooses a new z,z' already counted
among the shapes. Keep precisely the shape vectors whose two high
parts are zero, translate the lows and apply the ordering rule.
Thus each contributing packet has <=2^(2a+2u) possible low lists.
A chunk is a union of at most f of them, so the dictionary has size
O_f(2^[f(2a+2u)]). In particular no high offset per occurrence is
charged in the dictionary.

For one distinct-row list, occurrences have distinct source rows and
distinct target rows, by disjointness and nonemptiness. Their undirected
row graph has degree <=2; greedily color edges with three colors to
obtain matchings. For a same-row list the rows are already distinct.
For m occurrences in one matching move the ordered row pairs to
(2i,2i+1), i<m (single rows to i). This and its inverse use O(m)
row swaps by fixing requested positions successively. Partition [0,m)
into O(n) aligned binary intervals. Per interval do each requested
low swap with fixed high prefix, including the row parity bit as part
of the swapped strings in the paired case, ignoring the free index
bits. This acts identically on all copies there. Undo the row moves.
Per list the price is poly(n) times its occurrences plus poly(n) 2^u.
The row swaps and string swaps use single-bit paths and borrowed-bit
flips as in [Q24](../orbit-copies.md) Section 1. If no spare exists
omit a fully controlled flip at cost two discrepancies, as in Q25
Section 2. Discrepancies add under composition; repair the final even
residual by Q24 (n>=4, C has N/2 swaps). This covers singleton lists
and internal edges without assuming odd full-register swaps. Summing
over <=N/2^q classes proves (1). The compiler can simply price the
actual lists and verify the word; no packet labels are inputs.

## 3. Margins and missing step

For example k=floor(n/1000), d=floor(k/100), f=2. For a spelling with
<=1.0001n Toffolis and unrestricted affine gates fill the outside pieces
up to floor(.02n) and floor((n-d)/2) respectively. Then t2<=.48011n+O(1).
Use the split colors of orbits Section 1. For a common commuting K with
.03n<=q<=.04n, u0<=.12n, a<=.04n; the second exponent in (1) is
<=.76n. The split supplies at least .03978n-O(1) commuting dimensions,
but **not** the asserted bounded ambiguity for any such K. Shrinking
K can destroy that property. If suitable seeds exist for d independent
b, either successful rule at price poly(n) N/2^k feeds the deterministic
assembly, verification, finite exceptions and fallback in Q24 Section 2,
with eventual public length 2^floor((1-1/200000)n) and identical words
on all qualifying equivalent descriptions. Generation is bounded
poly(N,s) for fixed seed size and f. Empty additional seed colors give
one R class for C alone, generally failing both tests.

**Unresolved:** obtain sufficient seeds from the split alone. The second
rule gives synthesis, not an actual L. These are alternatives to the
loop test of binary-route/rooted Section 5 and do not replace the
unconditional control-count guarantee of [Q26](../two-charts.md)
Sections 4-5. No general unrestricted-affine count theorem is claimed.
