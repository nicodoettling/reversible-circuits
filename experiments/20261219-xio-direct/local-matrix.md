# Q35. A fixed alphabet, two neighboring slots and one input bit

20 December 2026. **Author proof of a general reduction and of a
weak local construction. Unresolved at the required error.** Use
[comparison B](plan.md), N=2^n, any fixed polynomial input bound.
The goal is the entire word, not uniformity on a fiber. This takes a
different route from the [auxiliary-register path](review-q9-q11/local-path.md).
All intermediate computations here read an address; no extra address
bits are used. The auxiliary matrix dimension is **constant**. The
new local construction is unconditional. The application to B through
the [array](binary-route/array.md) and [outer](review-q9-q11/outer.md)
proofs retains their separate premises.

## 1. Scalar target and move

Use n/4<=h<=n-3 and the scalar family SC of the array note, with
rightmost action first. Its common bounded-fan-in depth bound is o(n).
By the whole-product commutator construction used in [Q29](shift-bit.md)
Section 1 this gives a list P(x), x in {0,1}^h, of length L=2^o(n),
with common padding. Each letter is a constant or one-bit choice of
even five-point permutations, interpreted here as permutation matrices
over F2. Its whole product is I or a fixed 5-cycle Z according to
the bit. Equivalent circuits give identical products at every x.

Use ten channels of five binary coordinates. A slot is a matrix
in G=GL(50,2) depending on at most **two** address positions.
Record the actual support (drop irrelevant positions in sorted
coordinates) and table canonically. Blank means I. All of this is
a finite choice of tables apart from address indices. The move is

    (..., A, g, ...)   <-->  (..., A g, I, ...),                    (35.1)

where g is an ordinary binary elementary transvection, constant
or controlled by one address literal, and the union of supports
of A,g has size at most two. The rest of the list stays untouched.
Use the same padding length throughout.

For a 5 by 5 matrix M write X_ij(M) for I with M added in block
(i,j), i!=j. Let D_i(P) act by P on channel i and identically
elsewhere. The initial layout is the padded list

    D_0(P) X_01(I) D_0(P)^(-1),                                   (35.2)

writing out the factors of P and reversing for the inverse. Its
product is X_01(P). Read an entry of that block on which I and Z
differ (negate if necessary).

**Path theorem.** Any two such roots from equivalent programs are
joined by at most 2^(h+o(n)) moves (35.1) through lists of one public
length 2^o(n). Construction takes bounded poly(N) time. This is a
theorem about entire matrix products, not just one accepting entry.

**Local calculus.** We may replace any bounded fragment by any
equal bounded fragment depending in total on at most two variables.
Here and below equality of small tables is pointwise. To justify
this, elementary additions generate G by elimination (a row swap
is three additions). A one-bit gated addition is allowed. To gate
one addition on two literals u,v use the commutator of the
additions at (a,b) and (b,c) controlled by u and v, with distinct
a,b,c, to obtain the (a,c) addition controlled on uv. Thus any
two-position slot has a bounded expansion in the allowed g's,
by cases on the at most four assignments. A list of g's contracts
from the left, sliding each next one across blanks. Reverse to
expand. Here is the workspace convention from the
[internal review](binary-route/matrix.md). Pad on the right.
Unpack a root from right to left, sliding the elementary expansions
to the far right of the available space, then pack the elementary
letters at the left. Keep logical slots expanded between bounded
equalities; their boundaries are bookkeeping only. To change one
fragment, open a constant gap by moving only elementary letters,
contract to the common result and reverse for the new expansion.
Empty and identity fragments both contract to a blank. Restore
packing. Reverse unpacking at the final root. A constant times
maximum logical length plus constant slack suffices. Unpacking
takes at most quadratic work and each bounded equality at most
linear work in layout length.

Consequently bounded replacements on combined support <=2,
including commutations of single commuting letters with this
support bound, are legal. Invert a derivation at the level of
bounded equalities, not by assuming that inverting a single move
is a single move. Insert long inverse pairs a letter pair at a
time. When commuting long words we always give a derivation. A product
identity on many variables is **not** a move.

## 2. A balanced path marker

Here are details of the algebra needed to avoid an exponentially
long marker. We use [U,V]=U V U^(-1) V^(-1). A path has t edges,
t a power of two, with one matrix on each edge. In the intended
case every edge label is a scalar 0,1 or literal times the five by
five identity. Temporarily allow general binary block matrices
depending each on at most one position. The left and right ends
are disjoint sets of one or two channels each. At an end of size
two use the corresponding rectangular first or last matrix; for
one edge both ends can be doubled. Interior vertices are single
channels. Products use the indicated rectangular dimensions.

At a leaf use the identity plus the edge matrix in its indicated
row and column channels. At an internal node choose a middle
channel outside the two current ends, and use the commutator of
the recursively formed left and right halves meeting there. The
children may reuse older indices not in their own ends. The word
length is t^2. By ordinary block multiplication its **value** is
the identity plus the ordered matrix product at the outside ends.
The following are statements about **derivations by (35.1)**:

1. All legal choices of middle channels are interchangeable. The
   word is an involution (possibly identity).
2. A sum in any single leaf label can be split into the product of
   two full words with that label replaced by its two summands.
   Use sums and summands on at most one common variable there.
3. Two paths commute if the terminal matrix of the first times
   the initial matrix of the second, and conversely in the other
   order, vanish on their shared channels. Precisely, contract just
   the ending and starting channel sets of the respective matrices,
   using zero for unshared indices, leaving the other matrix indices
   free. Empty intersection suffices. For example paths with disjoint
   outer ends, or common sources but separate sinks outside the
   sources, commute. Internal indices need not be disjoint.

To prove this, induct on dyadic size m. At size one the first two
rules are small tables. Before proving 1 and 2 at m, establish 3
for all pairs with total lengths <=m. For two leaves use direct
multiplication; their two off-diagonal cross terms vanish. Otherwise
split a larger path, whose size is <=m/2. By rule 1 already proved
there choose its middle channel outside **all** the two paths'
ends (at most eight channels). Both children satisfy the vanishing
condition with the partner: any new end is disjoint and the
inherited boundary label is unchanged. Slide the partner through
each of the four factors of the commutator using smaller total
length; inverse commutations follow by inversion and cancellation.
Restore the original choice. This proves 3 up to the needed size.

For rule 1 at m, write the marker as K_j=[A_j,B_j] with j the
middle channel, and compare j with another legal k. By rule 3
the A's commute across choices, as do the B's and each A with
the opposite B. By rule 2 at half size, A_j A_k is the left half
with a **doubled terminal port**, duplicating its last matrix in
the two column blocks. The corresponding B_j B_k has a doubled
initial port, duplicating in the two row blocks. In applying rule 2
one may pad a single port by a zero block: choose all the relevant
internal channels legally for the wider port first. The resulting
letters with the zero block dropped are identical and legal for
the narrow port, so the half-size rule 1 suffices. Now the two
wider halves commute by rule 3: their middle contraction is the
sum of two identical products over F2; the outside ends are
disjoint. Expanding their commutator and commuting across choices
gives

    I = [A_j A_k, B_j B_k] = K_j K_k.

At least three middle channels are available. Applying the same
identity to all three pairs gives equality and self-inverseness
for every choice. Choices below the top are free by induction.

For rule 2 at m suppose first the affected label is on the left.
Apply half-size splitting to get [A A',B]. The identity

    [A A',B] = A [A',B] A^(-1) [A,B]

uses only insertion and cancellation. The just-proved rule 1
at m lets the commutator [A',B] use a different middle channel
from A. Now both halves commute through A by rule 3. To put the
summands in order, [A',B] also commutes through [A,B]:
use different middle choices on the two full commutators and
commute their **halves**, not the full paths by a larger induction.
On the right use [A,B B']=[A,B] B [A,B'] B^(-1), with the same
change of middle. This proves rule 2. A marker with a zero leaf
collapses to identity by successive cancellations. There is no
assumption of a presentation theorem for a matrix group over a
function ring.

For a cost bound, the rule 3 recursion at one scale multiplies
a call into four on halving a larger path. The sum of the two log
lengths drops by one. Its recursion tree has polynomially many
nodes in m; a node can use a bounded number of already proved
rule 1 derivations at sizes <=m/2, plus polynomially many ordinary
letter insertions or cancellations. Rules 1 and 2 at m use a
bounded number of these calls and of smaller derivations, with
rule 1 first. Thus a common upper bound for both moves before
blank transport and maximum length grows at most by a polynomial
in m per dyadic scale, hence is 2^O(log^2(m+2)). In particular a
conservative computable bound can be fixed from these recurrences;
no optimization or shortest-proof search is needed.

## 3. Changing one fully guarded computation

Use t the next power of two >=h. Root ends are channels 0 and 1.
For a partial assignment put its literal times I at every specified
position and I elsewhere, including padding. Denote the marker by
H. For no assigned variables it is an expansion of X_01(I), by
contracting the constant child products from the bottom. For each
next free bit, H is locally equal to H_0 H_1 for its two extensions,
by rule 2 applied to 1=(1-x)+x over F2.

Suppose now every bit is fixed to w. For one of P's letters U(x_r)
we claim a derivation

    D_0(U(x_r)) H D_0(U(x_r))^(-1)
         = D_0(U(w_r)) H D_0(U(w_r))^(-1).                         (35.3)

Color each of the t-1 internal vertices **before** edge r from
{2,3,4}, and each at or after its right end from {5,6,7}. In
the balanced recursion each choice must avoid just the two current
end colors, so three suffice. Make this choice by rule 1. Let
D act by U on channels 0,2,3,4. Conjugation of H by D is locally
the same as by D_0(U): the action on 2,3,4 commutes through H
by first choosing internal indices avoiding those three entirely,
then commuting letterwise and restoring the colors. This works
both for U(x_r) and for the constant U(w_r).

Distribute conjugation by D over the colored leaves. To the left
of r both channels see U so the scalar arrow is unchanged. To the
right neither does. At r the only new coefficient is U multiplied
by the literal for w_r. It equals the same literal times U(w_r).
Every individual equality sees at most two positions. Undo the
distribution for the constant U(w_r) and remove the extra actions.
This proves (35.3) along the allowed moves, including r=1,t.

For a whole P, one cannot just apply (35.3) at the next letter
outside a nonconstant inner product. Instead, once the inside
letters have become one constant permutation C, write U C as
C (C^(-1) U C). Apply (35.3) to the conjugate letter, still a
one-bit matrix, and combine the constants. Induct from the inside
out. The result is D_0(P(w)) H D_0(P(w))^(-1). For equal P and Q
this is the same expression for both. Reverse for Q.

At a partially specified assignment split H as above, inserting
the inverse pair of the surrounding program so there are two
guarded expressions. Recursively change the first, then the
second, then rejoin with the new program. Only h siblings are
held simultaneously. With the marker bounds above the length
is <=(L+1) poly(h) 2^O(log^2(h+2)), and at most 2^h times such
a bound in local operations suffices before blank transport.
One can preallocate e.g. (L+1)^3 2^ceil(log2(h+2)^4) times a fixed
polynomial in h for large h. Even moving blanks across the entire
layout for every local operation preserves the claimed bounds.
Finite smaller h can use direct tables. This proves the theorem.

## 4. A short exact issuer with vanishing local change

**Unconditional construction.** Fix rational 0<lambda<1/8. For
large h let

    b=floor(lambda h),   s=h-3b.

Cut the list into blocks, with an internal cut after exactly the
positions congruent to a common random residue modulo b, truncating
at the ends. Each block contains at most b slots. Independently
let S consist of s cyclically consecutive address positions starting
at a random residue modulo h. In the ideal analysis both residues
are uniform. At every boundary of blocks, except the two outer
ones, use a fresh independent uniform table R_i from x_S to G.
Put R_0=R_last=I at the outside. For block products B_i in printed
order form the full tables of

    T_i(x) = R_(i-1)(x_S)^(-1) B_i(x) R_i(x_S).                     (35.4)

Use only the canonical truth tables on their actual supports
(drop every irrelevant input). **Do not print the source support,
the R's, or any intermediate block products.** Each table uses
at most s+2b=h-b inputs. Multiplication in printed order telescopes,
on every tape, to the actual product.

Take the specified output bit of the ordered product. Matrix
multiplication on binary 50 by 50 inputs has constant Boolean
depth with binary fan-in, hence the tree above the block lookups
has depth O(log(layout length + 2))=o(n). Single-bit lookups cost
poly(n) 2^(h-b) whole-product five-state letters, by XOR of the
disjoint tests of true addresses. Unfolding the tree, including
the commutator overhead, costs 2^o(n) per lookup in total
multiplicity. Thus the result can be padded with identity
instructions to 2^floor((1-lambda/2)h) letters, at fixed public
length, with bounded poly(N) generation, verification, coins and
space. This is correct as a whole product on all five states.
Outside the two source roots the function can simply be the same
specified bit test of the product. Finite cases use full tables.

Consider (35.1). If there is no cut between the changed slots, the
affected block product is identical, and all outputs couple exactly.
If there is a cut but g is constant or its position is in S, write
the two incident original blocks as B_i and g B_(i+1) and the
new ones as B_i g and B_(i+1). On the new side set

    R'_i = g^(-1) R_i.

This is still a uniform table on S, independent of all others.
Both changed tables (35.4) are then identical. Their canonical
supports are identical too, even if a slot became blank. In
particular the law of the **entire** resulting program agrees
conditionally, not just its evaluations. The ideal total variation
per move is at most

    (1/b) (1-s/h) = 3/h.                                          (35.5)

A constant g gives zero here. More generally, the first factor
alone follows from the random cut even without masks. One can
also omit the cuts and take single-slot blocks with s=h-b-2,
obtaining a bound (b+2)/h. This gives another interpretation of
the role of the masks.

Use a uniform n^2-bit integer reduced modulo the requested count
for each draw, with a fixed enumeration of G (finite, independent
of n). Each TV error is <=count / 2^(n^2) by counting the two
possible preimage sizes. The total additional comparison loss on
both sides is poly(N) 2^(-n^2). This bounded version never aborts,
and correctness is unchanged. The fixed group size and the time
bounds make this a theoretical construction only.

## 5. Sufficient missing step

It would suffice to get a single bounded issuer with the same
kind of subtable length bound for **some** constant saving, exact
root functionality as in Section 4, and complete-list change
beta negligible in N under (35.1) on the layouts of Sections 1-3.
A computational proof with nonuniform poly(N) tests is sufficient;
both layouts and root descriptions can be fixed in the test. This
is a missing construction, not a new assumption. No utility at
intermediate layouts is necessary for the reduction, only a common
format and comparison there.

By Section 3, the one-call scalar gap is at most

    2^(h+o(n)) beta .

A polynomial number of fresh calls costs its additional multiplicative
factor with the enlarged nonuniform size covering the remaining
calls. The list is the entire issued object, including all its
instructions, before any such hybrid. If exactness is only with
negligible failure on honest roots, verify on every address and
all five states and fall back to the original short program on
failure, charging just the two endpoint failure probabilities.
This meets SC at its final constant saving; the earlier array and
outer handoffs then apply with their own independent dependencies
and costs as recorded in [the ledger](report.md). In particular
the 50 matrix coordinates are **not extra reversible output wires**.

**Gap.** (35.5) tends to zero, but multiplying by the path bound
does not even give a nontrivial estimate. It is not a bound for
the simulation task in [Q14](vanishing-cover.md): there the whole
selected square must be simulated from its true table and the other
rows' descriptions. Here the comparison is only at a particular
local transfer, and depends on a cut at that position. Repeating
independent publications does not turn it into Q14. No use is
made of a hardness claim or an unproved amplification rule.
