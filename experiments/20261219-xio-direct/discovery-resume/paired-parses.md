# Discover both orderings at once

21 December 2026 on 146675c with the direct drafts.
[Checkpoint](row-routing-checkpoint.md), [routed residuals](
row-routing.md), [Q182](../phase-labels.md), [Q121](
../universal-graph.md), [December B](../plan.md).
**Unconditional table synthesis and guarantee against hidden
hierarchies. Not a proof of coverage on every short source.**

Here neither row membership nor the menu of coordinate changes
within a row needs to be enumerated as a list of programs.
The idea is to allow a *different ordering of the same center*
when comparing it with each row. This enlarged search can
optimize two unknown orderings jointly. In the proof only,
one may compare everything in a single unknown coordinate
system. The cost of the center table is paid once.

## 1. One optimization problem

Use the Q121 table s(u)=(-1)^f_Z(u) with k=floor(n/3),
H=2^k, alpha=1/16, any fixed c>=1. Put

    a=floor(k/8), b=k-a, R=2^a, C=2^b, W=2^a.

Use a public poly(N)-size collection of states, subsets of
the H addresses of sizes 2^j, a<=j<=k, with the whole domain
as root. A state may be split into **any listed ordered pair**
of disjoint states of equal size covering it. The list can
include every pair satisfying this test. Each leaf at j=a
has a list of bijections from that leaf to [W]. All tables
and lists are computable in bounded poly(N) bit work. Dead
states are discarded from the bottom up. Include at least
the ordinary bit splits. Only leaves need cheap expressions;
see Section 3.

Take an arbitrary unreported parse, i.e. recursive choices
at all the visited states. The first a splits on a path
give the row, the remaining splits followed by a leaf
bijection give the column. This is a bijection with
[R] x [C]. Let u_x(i) be the actual address at column i
in row x. Define

    V = max_parse (1/H) sum_i | sum_x s(u_x(i)) |.              (P1)

This is the best agreement with unknown signs on the C
columns over **all** parses. Even ordinary subcubes with
independently ordered children give more than polynomially
many parses. The states are just available sets; a state
does not specify which descendants or ordering are used.

We print a conditional signed bit with correlation at least
V-tau-tau^2/2 for any fixed inverse-polynomial tolerance
0<tau<=1. It costs 2^(7k/8+o(n)) positive gates. The same
algorithm can maximize over a poly(N)-size list of public
state systems. The printed bit may outperform (P1); it
need not arise from one parse.

## 2. A paired recursion

For any residual e in [-2,2] on the address table, suppose
a parse and column signs have correlation >tau with e.
For that parse put w(i)=mean_x e(u_x(i)). Then

    mean_i |w(i)| > tau,
    mean_(x,x',i) e(u_x(i)) e(u_x'(i))/2
         = mean_i w(i)^2/2 > tau^2/2.                          (P2)

Consequently one actual center row x' suffices. Threshold
its table e/2 as in Section 2 of the routed note. Some
threshold retains at least the average in (P2). The key
is that the center lookup can be stored on the **actual
addresses of the center state**, not their column numbers.
It is a ternary function h on that set of C points.

Try each center state of size C and each of at most C+1
thresholds on it. For each, compute the following maximum
for equal-sized states A,B of sizes W through C, with B
inside the selected center:

    max sum_(u in A) e(u) h(v(u)),

where v matches equal column numbers in two independent
parses of A,B. At leaves scan the two lists of bijections
and take the best matching via equal indices. At a larger
pair, maximize

    value(A0,B0) + value(A1,B1)

over all listed splits of A and B. Ordered splits include
the desired orientations. The recursion is exact by
separability after the two choices. At every size-C
state A use its value against this center. For the upper
part of the source parse maximize just the sum of child
values. Backtrack the best choices at the root and over
centers and thresholds. This is bounded polynomial time
in the state, split, leaf-list and table sizes by storing
one value and choices per subproblem.

Each source row now matches bijectively to the same
center, but the center splits can differ by row. Hence
the search includes the coherent witness of (P2) without
requiring the maximizing matchings to be coherent. The
H-normalized value of this vote is at least tau^2/2.
This proof does not set the unknown column signs equal
to the signs of one random row.

Apply the clipped walk and the reversible reverse-threshold
calculation of [routed residuals](row-routing.md) Sections
3-4 with gamma=tau^2/2. This takes at most ceil(2/tau^2)^2
updates. The same proof gives the claimed additive accuracy.
With a single search starting at e=s one can instead use
the center signs directly and obtain at least V^2, by (P2)
without the division by two. This latter version already
discovers **one** partition: the transported center address,
with at most C classes. The printed sign can be refitted
by majority over each such class.

## 3. What is required of the states

For each usable pair of leaves with their bijections require
formulas of size 2^o(n) for membership in the source leaf
and for each bit of the corresponding address in the other
leaf on members. Unrestricted values of these latter formulas
off the leaf are fine. Generation must be uniform and bounded
poly(N). There is no such evaluation requirement for splits
or upper states.

There are exactly H/W matched source leaves in a backtrack.
On the Q182 fixed slot, XOR into a zero k-bit workspace
each of the k target bits gated by the corresponding leaf
membership. The conjunctions are formulas; exactly one leaf
contributes at every address. Use Q130 Section 1 as in
Q182 Section 4 with a constant bank for each formula and
reverse its temporaries. Then look up h by C equality
tests on the k-bit result. No factor C multiplies the
leaf scan. Only the computed threshold transition needs
to be retained; reverse the lookup and scan. Per vote
the price is

    (H/W+C) 2^o(n) = 2^(7k/8+o(n)).

Only k+O(log n) slot bits are needed since the walk has
polynomially many steps. Localize by the Q182 commutator
with the restored slot. The price fits 2^floor((1-alpha)k)
eventually. In the one-pass version each target-address
bit is also an XOR of the leaf conjunctions. They themselves
are a Q182 dictionary: the coefficient 1/2 on all terms
of a given bit gives that bit's phase. There are C labels,
and with fixed eta the formula contribution to (182.6) is
2^(7k/8+o(n)), e.g. beta=1/32 works. Equal-center labels
cannot be merged across a differing bit. There is no need
to solve a phase system to implement this particular code.

**Explicit family.** For every positive NCT word Q on k
positions of length <=d=floor(n/ceil(log2(m+2))) with
m the number of n-wire symbols, and every restriction of
Q(u) to constant bits, use the inverse image as a state
when its size is allowed. At leaves take the remaining
bits in order as the index. Include affine maps from any
poly(N) menu on either side. Membership, extracting free
bits, inserting the destination's fixed bits and applying
the other inverse use formulas of size poly(n) 2^O(d)
=2^o(n): a literal gate costs bounded depth and affine
bits have balanced XOR formulas. There are at most
(m+1)^d 3^k restrictions before extra charts. Including
every allowable split permits a change of spelling and
restriction at **each child** with just the indicated
set identity; no common wire order is required. Each
length-d window of any n-wire source uses at most 3d
positions and its action after injection into k positions
is in the menu for large n. No such statement is made
about its action after projection through arbitrary U.

For a further nonlinear chart use the full endpoint:
choose one of the oriented middle tables B^(-1) P A^(-1)
from [routed residuals](row-routing.md) Section 5. Take
its ranks on a section X(x0,y,v0), now with |y|=b, to
obtain a permutation of C indices. Apply this one common
permutation to the last b question coordinates before
the entire search and calculation. There are poly(N)
choices. The ledger cost is additive: at issuance a
permutation of C points takes <C string transpositions
using a spare, then the changed addresses feed the
calculation, then undo the permutation. Conjugate the
localized reader, leaving the slot condition alone.
This uses a paid lookup, not a call to P on the reader.
This common change is outside the individual leaf
formulas and is not charged to them in the one-pass
dictionary count.

## 4. Start from any small partition

Let l be **any** partition of the question into m nonempty
classes, not supplied to the compiler, with score S from
(182.4) on these classes. It can be a proof-only phase
image, with no bound on the largest fiber. A column naming
one l value predicts by its best sign on that value.
If some parse matches l to these names except on a fraction
delta of addresses, (P1) is at least S-2 delta.

The following separates pure frequency balance from the
cost of aligning addresses. Use the affine shuffle

    u -> A u + B     in GF(2^k),  A!=0,

enumerated over all pairs. The R rows are the first a
bits in these new coordinates. For the proof let p be
the global distribution of l, p_x its frequency vector
on row x. Any two distinct inverse images in a fixed row
are uniform ordered distinct points: the two prescribed
values determine A,B. Thus for each label i the variance
of p_x(i) is at most p(i)/C, by the nonpositive covariance
of distinct draws. By Cauchy-Schwarz,

    E_(A,B,x) ||p_x-p||_1 <= sqrt(m/C).

Take a reference row r minimizing ||p_r-p||_1. Name the
columns in any order with histogram p_r. With **free**
permutations in each row the minimum average mismatch is

    delta0 = mean_x ||p_x-p_r||_1/2,
    E_(A,B) delta0 <= sqrt(m/C).                              (P3)

Indeed match the minimum of the two counts independently
for every label and biject the leftovers. For m<=2^(3k/4)
this is <=2^(-k/16). This estimate applies to a partition
selected from the **whole answer table before the shuffle**,
also under the actual Q121 law. The shuffle is our own
enumerated coordinate change, not a resampling of (121.1).

Let delta1 minimize this mismatch using the row parses
with the same histogram of names, allowing their common
order to change. With the affine menus in Section 3, the
compiler's signed guarantee is therefore at least

    S - 2 sqrt(m/C) - 2 E_(A,B)(delta1-delta0)
      - tau - tau^2/2.                                        (P4)

This follows by taking the best shuffle, since (P1) does
not require the optimizer to know any names. In particular
**balance is free, the extra mismatch is not**. With
only two labels one may take l=f itself; (P3) then has
no implication about cheap alignments. Accounting for
this distinction is necessary even at m=2.

## 5. A phase application without known labels or moves

Here is a sufficient condition eliminating the extra
mismatch by shuffling **blocks** instead of addresses.
Write u=(z,v), |v|=a. Suppose there are d different
length-W strings of labels such that on each block z,
the string l(z,.) is one of them after an independently
chosen allowed leaf reindexing. These strings, the type
indices, and the reindexings are all unknown. A version
in which the description is wrong on a fraction nu of
addresses is also allowed.

Use the shuffle of (P3) on the k-a bits of z instead.
There are I=C/W blocks per row. Apply (P3) to the d types.
For unrestricted **block** permutations use the following
separate paired step. A binary tree alone does not give
the full symmetric group.

For each fixed source row and center row form the I by I
matrix of best leaf-pair values from Section 2. Maximize
the total on a perfect matching. For completeness, from
an optimum matching of cardinality j, use the alternating
directed graph with free edges going left to right with
their weights and matched edges right to left with
negated weights. Find a maximum weight path from an
unmatched left vertex to an unmatched right one. There
is no positive cycle by optimality. Relaxing edges for
at most 2I-1 steps and removing repeated cycles suffices.
Flipping that path yields an optimum of cardinality j+1:
the difference with any such matching decomposes into
alternating paths and cycles. Pair each decreasing path
with an increasing one, leaving one increasing path;
all paired and cardinality-neutral components have
nonpositive total gain by j-optimality. Start at zero.
This proves polynomial work for the extra pairing step.
Use these independent row matchings in place of the
lower parse recursion. The proof of (P2) and the price
are unchanged: the benchmark now allows arbitrary block
order within each fixed row, using one leaf order per
block. Include this solver in the deterministic menu.

Match blocks of the same type to each other. Order the
blocks according to a reference row's type list, and
use the hidden reindexings to put each matched pair in
the type's common order. The unmatched blocks cost at
most their full mass. Thus (P1) for the enlarged search
averaged over the block shuffle is at least

    S - 2 nu - 2 sqrt(d/I).                                    (P5)

For the inexact case name columns using the ideal
strings and use the original optimal signs on l.
Errors in the description cost their mass once; the
reference order itself need not use noisy observations.

For example, consider **any** hidden tuple of phases
whose values in a finite abelian group have the form

    l(z,v) = a_z + L(g_z(v)),

where L is additive from the a binary bits and the
g_z are hidden permutations. Require that a translation
of the input of L after g_z is an allowed leaf order,
e.g. allow the short words of Section 3 followed by
arbitrary XOR shifts. No assumption on how the a_z
vary with z. Every block fills one whole coset of
im L. For any chosen representative of that coset
absorb the difference from a_z by a translation.
Hence d=m/|im L| suffices. For m<=2^(3k/4) and
|im L|>=2^(k/16) this gives sqrt(d/I)<=2^(-k/32).
It is the number of ordered block types **after**
reindexing that matters, not the number of distinct
unreindexed rows. More general types need not arise
from additive phases. The algorithm runs on s alone,
with no test for the displayed representation.

## 6. No image-size condition on the additive update

The following stronger calculation is useful when there are
many different updates. Permit unknown additive maps L_j,
all into the same group, and an arbitrary choice j(z).
Assume at most m<=2^(3k/4) observed labels of

    l(z,v) = a_z + L_(j(z))(g_z(v)).

Keep the leaf menu of Section 5. Put B=2^floor(k/32)
and let d_big be the sum, over j with |im L_j|>B,
of the number of different cosets actually used for j.
There is **no bound on the number of small-image maps**;
they can all be different. There is a deterministic reader
of price <=2^(29k/32+o(n)) with correlation at least

    S - tau - gamma - 4 sqrt((1+d_big)/I),
    gamma=tau^2/(8 ceil(sqrt(B))).                             (P6)

In particular d_big <= m sum_(j:|im L_j|>B) 1/|im L_j|,
so the square-root loss is exponentially small for e.g.
at most 2^floor(k/64) large-image maps. The maps, offsets,
rank choices and leaf orders are neither supplied nor tested.
The benchmark here is the original optimum signs on l.

**Large images.** On blocks with |im L_j|>B use the type
argument of Section 5. For each fixed j there are at most
m/B observed cosets for it. Give all remaining blocks a
single dummy type with value zero. Thus, writing h_big
for the benchmark on large-image blocks extended by zero,
some tried shuffle has a column function agreeing with
h_big except on a fraction

    delta <= sqrt((1+d_big)/I).

Ternary column functions are allowed in (P2), which only
needs absolute values at most one. For **any** walk
residual, replacing h_big by this column function costs
at most 4 delta in correlation. If the correlation of
h_big exceeds tau/2+4 delta, Section 2 with the block
matching rule gives a vote of value >=tau^2/8. One can
just try all shuffles in each search step.

**Small images.** Let h_small denote the remaining part,
again extended by zero. On a nonzero block, in the true
g_z coordinates its sign is invariant under translation
by ker L_j. In the orthonormal basis of binary characters
(-1)^(r dot v) only characters trivial on that kernel
can have a nonzero coefficient: translate the sum by a
kernel element to see this. These characters number
|im L_j|<=B, by choosing a basis extending a basis of
the kernel. Orthogonality follows by cancellation and
there are W characters. The coefficient l1 norm is
therefore <=sqrt(B) by Cauchy-Schwarz.

On each block try all allowed g_z, all W characters and
both signs, and also the zero function. A positive
correlation with h_small on that block gives at least
1/sqrt(B) times that correlation on the best choice by
the expansion. Nonpositive contributions need not be
taken. Thus if <e,h_small> exceeds tau/2, one obtains a
vote of value at least tau/(2 sqrt(B)). The vote is a
single parity per block, not a sum over all B frequencies.
Print by gating its formula with the block equality,
for total (H/W) 2^o(n). No assumption is made that the
true g_z is independent of z or of the question.

**Join before taking the walk.** Use the better vote
in each step, with the shrink test unchanged. If residual
correlation with the full benchmark exceeds tau+4 delta
one of the two cases applies and gives >=gamma. The
stopping proof therefore gives (P6). Use ceil(sqrt(B))
in gamma for rational arithmetic. The number of steps
is O(B/tau^4); names take <= k/32+O(log n) bits, still
fitting together with the k-bit transported address.
The extra permutation-completion cost quadratic in the
number of steps is smaller than the claimed price.

## 7. A simpler general phase criterion with adjustable blocks

There is a different trade if the update need **not**
be additive on v. Take a fixed 0<lambda<=1/4, leaf
width t=floor(lambda k), arbitrary allowed permutations
g_z of t bits, and any hidden label system

    l(z,v) = a_z + F_(j(z))(g_z(v)),                            (P7)

with unrestricted offsets, maps to an abelian group and
at most D0 distinct F_j. No program for a_z or F_j
is needed. If m labels are observed, for one fixed j
there are at most m distinct offsets: evaluate at the
preimage of one fixed argument of F_j. Thus there are
at most m D0 block types. This holds for arbitrary
additive phase tables whose entire dependence on the
last block satisfies (P7), including unknown phases.

Use [routed residuals](row-routing.md) with **one block
as a row**, 2^t bins, G=m D0 (or a public upper bound),
K=1, no exceptions, uniform profiles and all allowed
g_z as permutation routes. Use a single trivial chart
with G occurrences. The lookup signs can now be any
functions on the types. The proof of (R2) is unchanged.
For the short-word/affine leaf menu the per-row chosen
bin is computed by gating the t individual bit formulas
with the block equality and accumulating on the chosen
slot, then doing the common lookup. The occurrence
register uses ceil(log2(G+1)) bits, the bin t bits
and the walk O(log n). This gives price

    (2^(k-t) + G 2^t) 2^o(n)                                  (P8)

and signed score >= S-tau-tau^2/4. It suffices that
max(2^(k-t),G 2^t)<=2^((1-alpha-beta)k) for fixed
beta>0. For example lambda=1/8, alpha=1/16, m<=2^(3k/4)
and D0<=2^(k/32) fit. This case does not need the
shuffle or the large/small split. No unreported sequence
of m D0 prototypes is enumerated. The same argument
works whenever the type count itself has this bound.
In particular (P7) is a sufficient structure of an
unreported partition, not a requirement on the question
compiler's input.

## 8. First missing step

Take tau=(n+1)^(-c)/4. It would suffice that (P1), with
the best of the public parsings or block choices, averages
at least 3(n+1)^(-c)/2 for **every** fixed polynomial
source bound under (121.1) with that c. One route is
(P4) with a bound on the excess mismatch, another is
(P5). Short windows supply legitimate changes of leaf
coordinates and the endpoint supplies the common charts.
The missing implication is that these operations align
enough of the **fiber sums** of the full spelling.
The count of windows does not imply a bound on d or
on delta1-delta0. This remains unresolved.

Under that score lemma, subject to the Q121 transfer, the
price and determinism give comparison B with eps=1/16000000,
bounded poly(N) generation for each fixed polynomial
bound on positive distinct-wire n-bit NCT words, rightmost
first, same n wires and exact on every tape, eventual
length 2^floor((1-eps)n), identical whole outputs including
unequal-length equivalent spellings and with both inputs
given and polynomially many fresh calls. Keep the Q121
verification and finite conventions. No such conclusion
is drawn from (P3) alone.
