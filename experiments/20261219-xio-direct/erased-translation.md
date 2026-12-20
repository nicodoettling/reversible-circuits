# Q51. One translation on a random half of the addresses

20 December 2026. **Author proof of a conditional reduction.** No new
assumption. The goal is [December B](plan.md), not uniform sampling.
Use [the binary recursion](binary-route/xor-leaf.md), including its
definitions of G, k, M, P, L, C, and the five-state whole-product
interface of [Q48](xor-translation.md). N=2^n, M=2^(b+o(n)),
k=2^floor(b/2), n/4<=h<=n-3, b=ceil(h/2). Rightmost acts first.
This note does not provide the general short issuer. It gives two
sufficient **algorithm design** targets with just one translation,
and a class where the second algorithm can be given explicitly.

## 1. An erased translation with no private coefficient

Use the single fixed table rule

    G(x) = F(v) + R(u_1) + R(u_2) + R(u_3),
    x = (v,u_1,u_2,u_3).

All arithmetic on records is binary. There is no public parameter in
G, and no coefficient key bit. Choose S by including each address
independently with probability 1/2. For nonempty S let j=min S and set

    D_S(x)_i = G(x)_i + G(x)_j,               i in S except j.    (51.1)

An issuer gets S, a string V on this punctured set, one x and a bit
a. Ask for the Q48 format with price 2^o(n) M^(1-gamma), gamma>0
fixed, common syntax and poly(N) bounded generation. Ignore the
reading at unused addresses. An empty set or singleton needs no
program; issue the prescribed constant padding there.

* For x uniform, V uniform conditional on S and independent of x,
  fix any i. The probability of i being used **and** of a wrong
  reading for D_S(x)_i on mode 0 must be <=1/(8P). This probability
  includes the random S. A conditional bound given use also suffices.
* For independent uniform x,y independent of S set
  V=D_S(x)+D_S(y). Given S,V,x,y the complete issuances on (x,0)
  and (y,1) should have gap <=1/(32C) eventually at every nonuniform
  poly(N) size, averaged over this experiment.

In particular the issuer has no access to the complement of the
translation. Fixed public preprocessing of the permitted kind
may use S,V. A short algorithm meeting these requirements would
supply the binary leaf. No property of R on related keys is needed.

**Proof.** In that leaf let the inputs be U,W,x,c,a, so the desired
table is T=G(x)+cU+aW. Split the addresses into S_0 and S_1 by
the bit of U. For each nonempty S_b, let j_b be its first address.
Print T_(j_b) explicitly. Use the erased issuer with key x, mode a
and V_i=W_i+W_(j_b) on the other addresses in S_b. To read at i,
use the appropriate part, XOR its anchor bit back in and handle
the anchor itself directly. The ordinary V is uniform given S_b
since subtracting the first bit and retaining that bit is a
bijection. Each S_b individually has the prescribed law.
The two error contributions cost <=1/(4P). No conditional claim
on the entire U is made.

In the leaf comparison, write the other key as y,c'. Then

    W = G(x)+G(y)+(c+c')U.

The anchors are identical between the two descriptions, even if
the coefficients differ. The restricted V is D_(S_b)(x)+D_(S_b)(y)
on each part. Change one subprogram at a time. From the selected
challenge sample c,c' independently, reconstruct U from b and S_b,
and compute the complete W by the displayed equality using x,y.
Run the other subprogram with its prescribed side and fresh coins.
This produces exactly the whole context without using the selected
sign. In particular supplying both keys matters: two comparisons
only of marginal outputs without keys would not justify this
hybrid. The total gap is <=1/(16C). Each issued subprogram uses
**only** its own local public columns; the larger reduction knows
how to recompute the full observation. No independence of the
two subsets or of the two uses of x is needed.

Public selection, anchor flags and two bit operations have fixed
depth over the Q48 program readings. Taking constants and two
copies preserves the exponent. The anchor at a row-dependent bit
is a row lookup, not an M-bit table per row. Every column and
anchor **position** is shared across compiler rows. The recursive
and array handoffs, including fixed-length verification for every
tape and multiple fresh calls, are unchanged.

This is not a reduction to (48.1) on an *unpunctured* domain.
The second branch does not receive the missing bits of the full
translation, and they cannot just be supplied by the proof.

## 2. A fixed predicate on independent label arrays

Here is a different sufficient problem with no generator in its
specification. It allows arbitrary public lists; the implication
only needs lists from a particular constant number of partitions.
Use the same global M,k. Fix a positive constant r and a Boolean
predicate f on r bits. There are r disjoint vertex sets of size
K=O(k) each, with independent uniform binary labels X. A public
list E uses a subset of the M addresses, assigning to each used
address one vertex of each part. Repeated edges are allowed.
Write f_E(X) for the corresponding string of answers.

Given E, V on its addresses, X and a mode, publish a program in
the same format. For independent uniform X,V require per-used-bit
error <=p on mode zero. For independent uniform X,Y and
V=f_E(X)+f_E(Y) require gap <=q between the two whole programs
on (X,0) and (Y,1) given E,V,X,Y. The bounds are for each fixed E.
One may use public controls such as the vertex indices. Prices
are measured in M, not the actual size of E. There is no correctness
requirement on arbitrary marked inputs. We will need only finitely
many predicates of fixed arity, with p,q small **constants** and
a fixed saving gamma common to this finite list.

**Sufficiency.** Apply directly to the binary leaf, without the
anchors in Section 1. Each H_U(x,c)_i is a publicly specified
function of at most d' distinct private positions for a fixed
d'>=1, by locality in Q48. Take r=d', K equal to the full binary
key length. Pad any support to r distinct positions in a fixed
public way (K>=r eventually). Set w to the least power of two
>=r. For each of B independent trials, give every key index an
independent uniform color among w possibilities. Assign each
address to the first trial in which its r positions have distinct
colors. Failure at a fixed address has probability

    (1-(w)_r / w^r)^B,         (w)_r=w(w-1)...(w-r+1).

Choose fixed B making this <=1/(8P). Issue a constant zero for
unassigned addresses. Within a trial partition by the sorted r
colors and by the truth table on their ordered inputs. There
are at most

    A = B binom(w,r) 2^(2^r)

groups. Use one program per group, with V the restriction of W.
Use p<=1/(8P), q<=1/(16CA). These large constants are not claimed
practical. For every fixed U and coloring, each group has r
independent arrays in the selected positions: the color classes
are disjoint. Map each active position to its original vertex
index in its own part, filling all unused array entries with
independent uniform bits. The ordinary W is uniform independently.
The union of coloring failure and the one selected reading error
costs <=1/(4P). The truth table is public; no classification is
based on the actual values read.

In the comparison fix U and coloring first, independently of
the keys. On the active group W restricts exactly to
f_E(X)+f_E(Y). Given the two supplied arrays, copy the coordinates
for the active original indices and choose the other original key
bits independently on both sides. Compute full W and every other
publication in its prescribed mode with fresh array fillers.
This is the conditional context, even when other groups repeatedly
use active positions. Sum the A gaps. The same argument applies
if a group is empty by using fixed padding. There is no need to
supply U to the inner issuer. Only E,V and the fixed predicate
are its public instance.

Choose the color banks once per leaf, shared across all rows.
All routing flags, supports and public preprocessing for the
constant number of programs can be computed once from those
banks and U,W. Context simulations resample them consistently
with the actual challenge. The extra Boolean depth and number
of calls above the subprograms are constants. Thus Q48 packing
has the same fixed power saving. No random coloring has to
succeed on all addresses simultaneously: the binary recursion
uses only per-address utility. As before, only endpoint verification
uses all addresses and it gives exact functionality on every tape.

## 3. A constructive subcase and the remaining task

For affine f and any E this last problem has an exact deterministic
solution. The desired ordinary table lies in the span of the
constant and the rK public incidence columns. In a comparison
the two requested tables coincide and are in this same span.
Use a fixed ordered independent basis, publish the unique
coordinates of the requested table and use canonical padding
if it lies outside the span. Compute the coordinates by ordinary
binary elimination. Evaluation does not need rK additional
public table controls: use the original incidence columns
(the basis is a subset), testing a vertex index for equality
with a fixed index. XOR the selected bits using the fixed
whole-product parity implementation. This costs K poly(n)
letters at fixed r, and works also for constant predicates.

More generally, expand f in multilinear monomials. For each
nonempty monomial on parts J, count the distinct projected
tuples of vertices on J in E. If the sum of these counts is
<=M^(1-gamma), the indicator of each such projected tuple is
one public incidence column. A fixed assignment gives one bit
per tuple. The same ordered-basis publication works at that
price times poly(n), including repeated edges and redundant
columns. The needed projected tuple lists and basis depend on
E alone. They can be used as a common order of letters in
packing; to make this literally uniform across rows, copy
the coefficients into the full ordered list with zeroes at
nonbasis positions and pad to the public cap. No canonical
choice of vertex labels from the answers is needed.

For a nonlinear predicate with many projected tuples, this
does not give the requested bound. In particular a monomial
using every part and a list of M distinct edges contributes
M to that count. The outstanding step is a short publication
algorithm with the stated **comparison**, either for the
specific erased rule of Section 1 or for the requisite
nonlinear lists of Section 2. Neither reduction assumes such
a comparison as a security premise.

## 4. Nonlinear predicates with short canonical publications

**Proved subcase.** The count in Section 3 is not necessary. There
are two broader classes that allow an exact canonical algorithm
even when every edge is distinct and f has a monomial involving
every part. In both cases the program is determined by the
requested answer string T=f_E(X)+aV and public E alone. This
suffices for perfect comparison, since the two T's coincide.
Only the mode-zero T must be represented correctly. No assumptions
are used in this section.

### Simultaneous linear equalities

Suppose one color b of f is defined on the binary cube by a
fixed system of affine equalities over a fixed prime field:

    f(z)=b   iff   h_l(z)=0 for all l.                            (51.2)

This includes a conjunction of any number of signed literals,
parity, the indicator of a prescribed Hamming weight (take a
prime larger than r), their complements and intersections of
equalities using the same field. The system can have redundant
or zero forms. In particular every predicate on two bits works:
the smaller color class has size zero, one or two and any two
points form an affine line over F2.

Give the ambient space one coordinate for the affine constant
and one for each vertex of each part. For each edge i and test l
let h_(i,l) be the **public** row in this space supported on the
constant and the vertices of i, with the indicated coefficients.
From T alone compute the span L of h_(i,l) over all i with
T_i=b and all l. Mark an edge b iff every one of its rows is
in L. This correctly represents any realizable T: the positive
rows are included by definition, and if T_i differs from b then
some h_(i,l) is nonzero on the constant-augmented original
label vector, whereas L vanishes on that vector. The algorithm
does not use this witness or need any binary solution of a
constraint system.

Printing a basis could cost order K^2. Instead, choose a fixed
complement coordinate projection rho with kernel L, e.g.
nonpivot residuals after elimination in a fixed order. Only
the O(M) public rows matter. Compress rho to O(log M) coordinates
preserving which of those rows map to zero. Here is a deterministic
procedure. On the nonzero residuals, choose a linear functional
leaving at most a 1/p fraction zero, where p is the field size.
A uniform functional has that expectation. Fix its coefficients
one by one in the given basis, minimizing the conditional
expectation and breaking ties by residue order. Each residual
still having a nonzero coordinate in a free position contributes
1/p; otherwise its contribution is already fixed. Retain the
zeros and repeat until none remain; even with repeats this takes
at most ceil(log_p(1+number of rows)) rounds. Pad to that public
count. For empty systems use the empty projection.

Print only the resulting images of coordinate vectors, O(log M)
fixed-field entries each. To evaluate an edge add the appropriate
multiples of its vertex images and the constant image and test
each resulting coordinate for zero. This uses r constant-depth
field operations per coordinate, with O(log log M) further
bounded-fan-in depth above the lookups to combine the tests.
For a row-specific array of images, use equality of the public
vertex index with each possible position to select the entry.
The price per lookup is K poly(n) whole-product letters: each
index equality has O(log n) depth and distinct position flags
are disjoint so they can be combined by parity. Full price
K poly(n) follows by fixed-state Boolean conversion and the
stated depth. Elimination and conditional expectation have
bounded poly(N) cost, including on arbitrary T. The deterministic
program is identical in the two presentations. In particular
this handles the r-fold product even when Section 3 counts M
different tuples.

### Real threshold predicates

Suppose f is a fixed linear threshold on its r input bits.
Choose fixed integer weights b_0,...,b_r with

    (2f(z)-1) (b_0+sum_j b_j z_j) >= 1

on the cube, possible by a slight shift away from ties and
rational approximation on a finite set. Put B=max(1,max |b_j|).
For each edge i use the real vector a_i with ones on its
r vertex coordinates and on the affine coordinate, multiplied
by (2T_i-1). There is a vector h in the box [-B,B]^(rK+1)
with a_i dot h>=1 for all i whenever T is realizable: use
b_0 and b_j times each binary label. We only need a bounded
score representation, not the label vector.

Start the score vector at zero. In fixed order repeatedly
choose the first edge with a_i dot u < 1/2 and update

    u <- clip_box( u + a_i / (2(r+1)) ).

Each such step decreases its squared Euclidean distance to h
by at least 1/(4(r+1)): before clipping, the linear decrease
is greater than 1/(2(r+1)) and the quadratic cost is
1/(4(r+1)). Coordinate clipping cannot increase distance to a
point in the box. Thus after at most 4(r+1)(rK+1) B^2 updates
a realizable table must pass. Use fixed padding on a failed
final check. All coordinates remain on the same constant grid
with denominator 2(r+1), in the fixed box. The construction is
bounded poly(N) and deterministic, and the score test on the
r looked-up grid values and affine entry has constant Boolean
size depending on f. Price is again K poly(n). No general
linear-programming algorithm or precision convention is needed.

Both constructions extend unchanged to constant-size feature
lists on **tuples** of parts when the total number of distinct
projected tuples used as features is sublinear by a power as in
Section 3. Treat each tuple with its feature type as one vertex,
and replace equality to a vertex index by equality to a constant
list of such indices. A given assignment supplies the witness
feature values; these need not be mutually consistent in the
printed projection or score representation. In all variants the
public list order, lengths, number of coefficients and placement
are fixed before seeing T.

## 5. One remaining universal predicate

The many tasks in Section 2 can even be replaced by **one**
function at the price of further constant losses. Let r be the
fixed locality bound there. Take r binary address bits and
2^r data bits, returning the selected data bit. Use a separate
part for every one of these r+2^r positions. For a predicate f
of Section 2 use the given list on the first r positions, and
in each data part use the same fixed vertex on every edge.

For utility condition the distinguished data labels to be the
truth table of f; for comparison do it on both independent
assignments. All other data positions are filled independently.
For the comparison, from an unconditioned record a test can
check the event on the supplied arrays, return zero outside it
and run the desired test within it. Its gap is the conditional
gap times the probability of the event. The utility event costs
a factor 2^(2^r), the comparison event 2^(2^(r+1)), both constants
independent of n. Accordingly divide the bounds p and q in
Section 2 by these factors. There is no conditioning of a
cryptographic challenge or search for a rare input in the
algorithm: insert the fixed labels and draw the free ones.
The resulting fixed lookup predicate still needs a short issuer
on general lists. In particular the two proofs in Section 4
are not asserted to cover it.

## 6. Removing the highest-degree feature for every predicate

One consequence of Section 4 is useful on dense lists. For
fixed r>=2, let D be the sum of the numbers of distinct projected
tuples on the r subsets of size r-1. If D<=M^(1-gamma), every
predicate has an exact deterministic program of price
O((1+D) poly(n)) in this interface. The full list might have M
distinct entries. Do not count projected tuples with multiplicity.

Indeed let s(z)=2f(z)-1 and chi(z)=(-1)^sum(z). If s=chi or
s=-chi use the parity case of (51.2), working only on the active
vertices, whose count is O(1+D). Otherwise let a,b be the positive
counts where s chi is +1,-1 respectively. On the first set put
g=b s, on the second g=a s. Then g has the required sign and
integer margin >=1, and

    sum_z g(z) chi(z) = ab-ba = 0.

The coefficient of the full monomial in the multilinear
interpolant of g on the binary cube is precisely this sum times
(-1)^r, by inclusion-exclusion. Thus g is a real threshold score
using only proper subsets. Every smaller projection is the image
of a projection of size r-1. Apply the score construction of
Section 4 with the product of the selected binary labels as each
tuple feature. The empty-list case uses a fixed dummy.

In particular K=O(M^alpha) with alpha(r-1)<1 suffices irrespective
of E. For r=3 the same conclusion holds when all three pair lists
save a fixed power even if K is larger. Neither bound follows for
the general local generator in the reduction. This argument saves
one degree, not repeated degrees: the score learner needs the
actual signs at its input, not signs for its unprinted features.
