# Ordinary rooted types at additive cost

20 December 2026. **Keep. Author proof and independent check.**
Use [December B](../plan.md), N=2^n, positive NOT, CNOT and
two-control Toffoli with the usual distinct wires, rightmost acts
first. All group actions here are permutations of the known
table used only to arrange a circuit. No security premise.

**Improvement.** In [Q25](../rooted-types.md) write T for the
ordinary number of rooted types and ell for the dimension of
the specified translation space. I get a deterministic literal
word for the matching C of length

    poly(n) ( N/2^ell + T + E0 ),                                  (1)

where E0 points in a union of components may be set aside before
computing T. In particular take ell=k and T<=N/2^k, not ell=9k
and T<=N/2^(2k). No subgroup size theorem is needed. The two
changes are to keep a largest row stabilizer in a field of bits
throughout the rearrangements, and to batch optional factors
of shifts rather than whole shifts. Section 5 gives an additional
constant-seed selection test. I do not have a proof of success
from the Toffoli budget alone.

## 1. Review of Q25

Checked Q25 SHA-256
b2e1d0ac20986eaff89366afc1661e1c0db7280537e20d9cd4d362e3c091d6db.
No blocking error found. I checked the use of the odd-order
theorem as stated there, not a proof of that theorem; it is
unnecessary for (1). For Q24 and D2.1 see [copies.md](copies.md),
Section 1, including the two prior campaign source pins.

* Q25 Section 2: adding 2^i flips the higher bits on the
  **original** lower carry pattern by proceeding downwards.
  The only omission needed is a flip on a full specification
  of the other n-1 bits, of support two. After centering the
  even reversal, complement pairs have the same low bits after
  XOR with the high bit, so the range test is just [0,m).
  In the odd case the increment sends the partner j-1 of -j
  to j for 1<=j<=m; the predecessor of zero in the positive
  half was not moved because m<N/2. Full even length N is
  allowed. Each interval move by three reversals is a move of
  whole pieces, independent of their lengths. In transposition
  there are O((n+1)u) input pieces and O((n+1)v) output pieces,
  not uv. No assumption on alignment of their original starts
  is needed after a cyclic translation.
* Section 3: normal closures detect a proper nonidentity normal
  subgroup if one exists. A quotient lift has order divisible
  by the prime quotient order and hence an appropriate power
  has precisely that order. In the simple case the stated
  theorem gives even order. For the counted product xy=g of
  involutions, x g x=g^(-1); quotients by a fixed such x
  centralize g. The number of choices exceeds m^(1/3)/2
  since |I|>2m^(2/3) and |I|-1>=|I|/2. Both centralizers
  used are proper by trivial center. Each proper subgroup
  step at least halves the size, and R^(4/3)/2>=R at R>=8.
* Section 4: a row stabilizer acts as offsets and maps
  injectively to the inner translations. With t placed before
  w, the q rows are exactly the pairs (i,t). The field swap
  may be controlled on each original outer label separately,
  at most q controls per orbit even with nonaligned starts.
  The other transpose dimension counts point orbits, not all
  representatives again. In the large prime case the row
  stabilizer is trivial and the q term counts original rows.
* Section 5: on a fixed point orbit the shift is a nonidentity
  involution, impossible at odd prime order. The moderate
  case charges O(q) groups per type, O(q) rearrangement
  overhead per group in addition to occurrences. This gives
  R^8 N/2^ell<=N/R at ell>=9k. After undoing arrangements,
  the full-domain discrepancy is at most the sum of those
  on individual operations and the set-aside mass. The actual
  product is even, as is the fixed-point-free involution for
  n>=4, so the final sparse correction is legitimate. Passing
  exact C_i of price poly(n) N/2^k to D2.1 uses k, not ell.

## 2. Layout of a type

Assume n>=4, 0<=ell<=n. As in Q25, include C, an ordered
basis of the ell translations, and optionally poly(N) further
permutation colors, following inverse edges as well. Isomorphisms
preserve the individual labels. Omit only whole components in
computing T. In the proof it suffices to work on the retained
copies, taking their actual multiplicities. A fixed-point-free
involution C on the table suffices; no list for C need be given.

Use the ideal interval operations of Q25 Section 2, costing
poly(n) gates and discrepancies per elementary move. A transpose
of u by v carries a payload of 2^j consecutive positions per
entry at the same poly(n)(u+v) price: scale every cut by 2^j
and leave the low j bits alone during each power-of-two
rectangle's bit permutation after translating its start to zero.
An affine bit permutation inside an arbitrary contiguous interval
of length 2^a likewise costs poly(n): translate its start to zero,
condition a linear elimination and offsets on the high bits being
zero and translate back. The no-spare omissions of Q25 are still
charged. If a length is u 2^a and the same affine map is wanted
in each consecutive length-2^a entry, split u into <=n+1 binary
runs and apply the same procedure leaving the run index alone.
All these are **ideal** permutations with explicit approximations;
we correct only once at the end.

Choose linear coordinates (z,v) with the ell low bits v giving
the translation space. For one retained type U of multiplicity m
let

    Q = Aut(U) times the cyclic permutation group on its m copies,
    q = |Q| = m |Aut(U)|,       p = m |U| / q = |U| / |Aut(U)|.

Choose the same identification of each copy with U throughout.
This **whole** group acts freely and commutes with every color.
The action is tabulated as in Q25. There are p point orbits.
An element maps a z-row of 2^ell vertices to another by a v
offset, so Q also acts on the set of rows. For each orbit Y
of rows take one base row and its stabilizer B. The offset map
identifies B with a binary linear subspace: it is additive on
the stabilizer and injective by freeness. Write b=|B|=2^j.
Then |Y|=q/b, and this part of the type has 2^(ell-j) point
orbits. With t the total number of rows of this type,

    sum_Y q/b = t,        sum_Y 2^(ell-j) = p.                    (2)

Choose **one** largest such stabilizer B0 in this type, of
size b0=2^j0. Give it fixed linear coordinates. Fix a list
of representatives r_i for the cosets B0 r_i in Q, numbered
0<=i<a=q/b0. Our desired common ordering of Q is

    (i,z0) for the element z0 r_i,          z0 in B0.

Here and below z0 denotes both the element and its j0-bit name.
Important for the count: a<=q/b for every Y, so even one charge
of a **per row orbit** fits t. We never need a charge of q per
row orbit.

## 3. Converting to the common order

We show how to lay out all the points of Y as

    (w,i,z0),       |w|=ell-j,     0<=i<a,     |z0|=j0,            (3)

with w indexing point orbits and (i,z0) as above, at price
poly(n)(q/b + 2^(ell-j)). Mixed-radix tuples mean consecutive
integer positions in lexicographic order, not separate registers.

Start with the familiar Q25 row alignment. For a representative
g_i of a coset g_i B the corresponding row is the image of the
base row by g_i. Remove its offset, and use a v basis in which
B acts by the last j bits. The j-bit value now represents the
element d of B in g_i d, independently of the other ell-j
bits w. Equivalently, for each w take the base point x_w with
last j bits zero in that basis. The row entries are g_i d x_w.
This needs one whole-row permutation and one affine map per
row, poly(n) times the number of rows. We choose the coset
representatives and the row order as follows.

Split Q into double cosets B0 g B. For each fixed g set

    D = B intersect g^(-1) B0 g,      D0 = g D g^(-1),   |D|=2^c.

Choose linear complements F of D in B and E of D0 in B0.
Every element of this double coset is uniquely

    e g d f,         e in E,       d in D,       f in F.           (4)

In fact write the left B0 factor as e times an element of
D0, push the latter through g, and split the right B factor.
Two choices of e in the same coset modulo D0 must coincide;
then d,f are unique. Thus e indexes exactly the input cosets
e g B and f indexes exactly the output cosets B0 g f.

Place the input rows of this double coset together in linear
e order using g_i=e g. A change of basis on the last j bits
per row gives (d,f). This interval of length 2^(j0-c+ell)
then has order

    (e,w,d,f)   ->   (f,w,z'),      z'=e (g d g^(-1)) in B0.

The arrow is **one linear change of bits on this interval**.
Conjugation identifies the two elementary abelian subspaces
linearly, and E complements D0. It is not a table permutation
on all the elements of the double coset. Now g f = z_f r_i
for one z_f in B0. On the contiguous range for this f add
z_f to z', obtaining exactly the name z0 of (4) in our fixed
order. The interval for each f has length 2^(ell-j+j0).
All double cosets together give exactly a such intervals.
Reorder them by i. We have (i,w,z0); transpose a by 2^(ell-j)
with the low j0 bits as payload to obtain (3).

The numbers of input rows, double cosets and output intervals
are bounded respectively by q/b, q/b and a<=q/b. The transpose
adds only the other term in (2). The offset and bit changes
do not depend on w. Hence for each fixed w the representation
of Q is the **same left regular action**, with the same names
in every point orbit of this type. All table choices require
only enumerating elements, comparing images, and binary basis
changes on explicit row offsets. Initial row reordering can
include omitted components as unused rows. Subsequent interval
operations are local to the retained ranges.

## 4. Many shifts in a common order

In (3), a fixed right multiplication by h sends

    (i,z0) -> (i', z0 + c_i),          r_i h = c_i r_(i').

It permutes the coset indices with an affine offset on their
payload. The same multiplication on any u selected point orbits
of this type can be done in poly(n)(p+a) price and discrepancies.
Move the selected intervals together by a permutation of the
p point-orbit pieces. Transpose u by a carrying the j0-bit
payload. On each of the a consecutive ranges apply the common
offset to its u payloads by the binary-run rule of Section 2.
Permute the a ranges, undo the transpose and undo the selection
arrangement. This works also for a=1, j0=0 or u=1. Skip u=0.

We need potentially different h on every point orbit. Here is
the batching argument, using only the explicitly tabulated
permutations of this type. Start S={1}. Choose g maximizing
|S union Sg| and replace S by this union while |S|<=q/2.
Indeed sum_g |S intersect Sg|=|S|^2, so the new size is at
least 3|S|/2. After O(log(q+1)) choices S contains more than
half the elements. Its elements have names as products of
optional factors in the **one common order** of chosen g's;
store one such name per element during the unions. For every
h some x in S has x h in S by cardinality. Write h=x^(-1)(x h).
Thus one common list consisting of the reversed inverse factors
then the original factors suffices, with a choice of which
positions to skip for each h. All searches are simple scans of
tables of size poly(N); the list length is O(n+1). The case
q=1 needs no factors.

The actual C commutes with Q, so on its p point orbits it sends

    (i_point, g) -> (pi(i_point), g h_(i_point)).

Apply the different right multiplications first. At each list
position use the preceding selected-orbit operation with the
corresponding subset. The order here is chronological: right
multiplications by h1 then h2 produce g h1 h2. Finally permute
the p point-orbit intervals by pi. This also handles a fixed
point orbit with an internal matching. Neither the number of
distinct shifts nor q itself multiplies the printed cost.

By (2) and a<=t the total price per type after the common input
row arrangement, including undoing its local coordinates, is
poly(n)(t+p). Across types sum t<=N/2^ell and sum p=T. The
global arrangement and inverse cost poly(n) N/2^ell. These
bounds also count every elementary discrepancy by bi-invariance,
including on the inverses of actual approximations. The ideal
procedure is C off the E0 set-aside points. Compute the true
residual from the full table and append the exact sparse even
word as in Q24. This proves (1), including gates and repetitions
on the original n wires. The work bound is polynomial in N at
fixed polynomial color bound, with fixed order for every tie.
In fact only the parity of the target was needed for the last
step: the same construction applies to an even permutation as
one of the colors if inverse edges are included. No parity is
assumed of the ideal individual interval moves.

## 5. Selecting translations by the loops they change

For comparison B take k=floor(lambda n), 0<lambda<=1/8 fixed,
d=floor(k/100). It suffices to find for d independent b a
specified ell>=k and graph as above with T+E0<=O(N/2^k).
Use (1) on the distinguished C_b. These are exact words
of cost poly(n) N/2^k on the original wires. Consequently
the D2.1 assembly checked in copies.md Section 1 gives eventual
length 2^floor((1-lambda/200)n). Every choice including ties
and padding can be made from the table and public parameters.
All equivalent spellings in the passing class have identical
complete outputs even for multiple calls. Use the same public
cutoff, full verification, spare-length and positive padding
rules as Q24, with the original spelling padded on ordinary
large-size failure. Length and correctness, not the comparison,
are asserted outside the class. The main branch needs d>=2
and 6d+3<=n; n=0 uses the empty word and n=1 cannot have one
length for both parities.

Here is a test for a constant-size seed as in [orbits.md](orbits.md)
that permits nonfree action on its components. Let G act by the
seed colors, including C_b. Write x~y for the old rooted relation,
T0 for the number of these classes and D(x,y) for the diagonal
G-orbit of (x,y) when x~y. The space H consists of translations
preserving ~ and permuting the partition D on such pairs. These
are the two table tests in orbits.md Section 2; write h=dim H.
In particular H acts on seed components by using diagonal
points. Put

    S_x = {a in H : x+a in Gx},
    S_xy = {a in H : (x+a,y+a) in D(x,y)}    for x~y.

They are stabilizers and S_xy is contained in S_x intersect S_y.
For L<=H the following is an **exact** test for survival of a
pair of roots after adjoining the translations in L:

    x~y still holds   iff   L misses (S_x union S_y) minus S_xy.  (5)

Indeed on D a new word acts by its total translation a because
seed letters fix each D class. A loop at x must have a in S_x.
If a in S_xy the final pair lies in D(x,y) and so the loop
fixes y too. Use the same argument with the roles reversed.
Conversely if a in S_x but not S_xy, follow T_a by a seed path
returning x+a to x. It cannot return y+a to y, as the inverse
path would put (x+a,y+a) in D(x,y). The S_y case is symmetric.

For each nonzero a in H compute the rational weight

    w(a) = sum_(x~y) 1{a in (S_x union S_y) minus S_xy} / |[x]|,

where pairs are ordered and [x] is the old rooted class. Then

    T_new <= T0 + sum_(0!=a in L) w(a).                          (6)

In fact, if an old class of size u splits into l classes of
sizes v_i, the number of separated ordered pairs divided by u
is u-sum_i v_i^2/u >= u-max_i v_i >= l-1. Sum over classes and
use (5). More strongly, keeping a largest resulting part in
each old class omits at most the same weight bound in points.
For (6) one need not actually delete those points, which might
not form whole components.

For h>=k, minimize the conditional expectation of the right
side for a uniform k-space of H, choosing independent vectors
in public order among minimizers as in orbits.md Section 3.
Given i<k fixed dimensions the future inclusion probability
outside their span is (2^k-2^i)/(2^h-2^i); inside it is one.
Thus the output has

    T_new <= T0 + (2^k-1)/(2^h-1) sum_(a!=0) w(a).                (7)

All weights and tests take poly(N) bit work (even the product
of class-size denominators has O(N log N) bits). The algorithm
can also evaluate the exact T_new before acceptance. For seed
components of size <=m, the weight sum is <=2N(m-1), since
|S_x|<=m and zero lies in S_xy. In particular it suffices that

    T0 <= N/2^k,      h >= log2(m)+2k.                            (8)

This gives T_new<=3N/2^k. Unlike requiring a free action on
components, (7) can even have zero additional charge when
S_x is large: if each return of a root transports every
equivalent root along the same seed path, S_x=S_y=S_xy.
For instance this holds with all binary coordinate flips as
seed colors and C an ordinary translation, where m=N. The
general test can use any deterministic poly(N) list, in
particular every choice of a fixed number of auxiliary seed
translations or conjugates with arbitrary nonzero indices.
It never enumerates k-tuples unless k itself is fixed.

**A more asymmetric budget.** As in Q24 let c=1/10000 and
take k=floor(n/50). Fill outside pieces of a witness with
<=(1+c)n Toffolis up to floor(.012n) in the first piece
and floor((n-d)/2) in the third. The middle then has
t2<=.4882n+O(1). The first-piece translation space has
dimension at least .976n and the third-piece inverse one
at least d. For b and a fixed number of auxiliary colors
from the respective spaces, orbits.md Section 1 gives

    T0 <= 2^(2t2) <= 2^(.9764n+O(1)),
    m <= 2^(t2+O(1)) <= 2^(.4882n+O(1)).

Thus h>=.53n suffices for (8) eventually. More generally the
rooted-count budget requires just 2t1>=k+d+2cn with rounding
slack when the exterior pieces are filled. There is no
assertion that h is large just because the first-piece
translation space is large.

## 6. Two charts

The same saving applies directly to the setting of
[Q26](../two-charts.md), including unequal translation dimensions
ell_X, ell_Y. With the matching P between the two spaces,
T counted on the input side only, the price for even P is

    poly(n) ( N/2^ell_X + N/2^ell_Y + T + E0 ).                    (9)

Use the common Q on both sides of each type, as in Q26, **without**
passing to a subgroup. Choose B0 to be a largest row stabilizer
among the row orbits on **both** sides together. Its elements
have a binary basis from the side supplying it. The double-coset
proof uses no requirement that B0 itself stabilize any row on
the other side: it is just a subgroup of the same Q there.
In particular a<=q/b holds separately for every orbit on both
sides. The common output labels (3) and Section 4 apply to the
bijection between point-orbit lists since P intertwines the
two actions. Arrange the types in the same order and the
set-aside parts at the end; the processed lengths agree by
type. Use identity between the two set-aside intervals. Undo
the output coordinates and correct the sparse even residual,
as in Q26. This proves (9) with no assumption that the two
coordinates have identical row orbits or lengths of rows.

Thus k bits on each side and k middle bits of translation
compatibility suffice instead of 9k,9k,2k. In the **existence
only** argument of Q26, each of the three capacities becomes
floor((n-k)/2): their sum is 1.5 n-1.5 k+O(1). The reason is
that a k-dimensional free middle translation action commuting
with the colors gives T<=N/2^k. For fixed k=floor(lambda n),
0<lambda<1, an actual public list that passes these price
tests gives direct public length 2^floor((1-lambda/2)n)
eventually by the verification and padding in Q26. This is
not an algorithm to select spaces at the stated sum of
capacities.

**One joint list rule.** Work on the input table, with a seed as
in Section 5. Compute spaces H_X,H_Y whose shifts on that table
(ordinary input translations and conjugated output translations)
preserve the two seed relations there. Suppose the actions of
these spaces on the set of diagonal classes D commute across
the two sides. One can test this on bases. This is a sufficient
table condition, not an assertion about arbitrary seeds. Assume
h_X,h_Y, their dimensions, are at least k. For a pair (a,b)
write W_(a,b) for the permutation T_a P^(-1) T_b P. Use the
weight w(a,b) of Section 5 with x+a replaced by W_(a,b)(x),
and likewise for y. The same proof of (5) applies: every new
word on D acts by the pair of its translation sums because the
induced actions commute, and each pair is realized by a word.
In particular w(0,0)=0. It is not necessary for W_(a,b) to
be an involution on points.

Choose independent uniform k-spaces for the expectation, and
put p_i(0)=1 and p_i(v)=(2^k-1)/(2^h_i-1) at nonzero v in H_i,
i=X,Y. Conditional expectation as before selects actual bases
with

    T_new <= T0 + sum_(a,b) p_X(a) p_Y(b) w(a,b).

Indeed the inclusion probabilities multiply also after fixing
prefixes of the two bases. Conditional estimates for all pairs
are table scans, polynomial in N. If the bound or the actual
count is O(N/2^k), (9) applies. Keep extra seed colors in the
graph, or drop them since rooted equivalence then only coarsens.
Without induced commutation one may instead apply (7) twice
recomputing the second space and relations on the augmented
seed; this only asserts success when the resulting counts pass.

## 7. Scope and boundary checks

All claims here are at author proof scope. For q=1 the point
orbits are singletons and the permutation of their intervals
alone suffices. For trivial row stabilizers the double-coset
alignment reduces to arranging ordinary rows. At the opposite
extreme B=B0=Q there is a single coset, and right multiplication
is just translation in the payload. Nonconjugate row stabilizers
are allowed: the overlap D in (4) can have dimension zero or
fill B. An omitted union of components need not be invariant
under automorphisms exchanging copies with retained components;
the construction only uses the retained multiplicities and
does not mix in omitted copies.

**Proved:** (1), the loop test (5)-(7), (9), and the consequences
above. **Unresolved:** from the Toffoli split alone, produce a
qualifying table seed or other deterministic list for enough b.
The new price removes an alignment loss, not the need to
choose good colors. No unconditional conclusion for arbitrary
polynomial-length spellings follows here.
