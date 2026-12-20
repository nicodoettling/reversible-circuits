# Publish a joint row space, with one column panel per boundary

20 December 2026. **Keep, partial; author proof.** [Checkpoint](elementary-checkpoint.md).
Use [December B](../plan.md), the [Q35](../local-matrix.md) ordered
matrix products and [Q45](../row-transfer.md) scalar handoff. The
printed scalar program consists of constants and one-bit choices
in A5, rightmost acts first, with whole product identity or the
specified cycle. The underlying application is to positive NCT on
the original wires, not uniform sampling. No additional premise.

* **Proved:** an alternative joint publication with exact invariance
  under an elementary panel transfer. For the actual [Q46](../rectangular-transfer.md)
  seed programming this removes the local beta term entirely, but
  obtaining the requisite short **utility** on ordinary panels is
  open. It is not a one-entry publisher for (46.4).
* **Proved:** an actual short, exact compiler for a restricted
  family of transfer schedules, without PRGs. In particular a
  column may undergo arbitrary additions along specified directed
  paths of literal controls. Only **one side** of each transition
  pays for such paths; there is no product of two dictionary sizes.
  The sufficient path condition below is not known on general Q35.

## 1. Invariant data

Use N=2^n, n/4<=h<=n-3, b=floor(h/2), I=2^(h-b), J=2^b,
d=50, T=2^o(n), and one matrix layout B_1,...,B_T per row. All
equalities below are over the binary field at each of the J addresses.
Let X_i be d by w_i, with w_i=poly(n), X_0=X_T=I_d. At slot i
compute the table of subspaces

    R_i(j) = row span [ X_(i-1)(j) | B_i(j) X_i(j) ].             (E1)

Use only canonical row spaces, for instance reduced echelon bases.
There is no Y panel. Under the Q35 move (A,g) -> (Ag,1), set
X_i' = g X_i. In slot i the matrix in (E1) is unchanged because
g^2=1. In slot i+1 the new matrix is g times the old matrix on
the left. Thus **every table R is identical**, even at deficient
ranks, and even given both panel presentations. More generally
the change B_i' = D_(i-1)^(-1) B_i D_i, X_i'=D_i^(-1) X_i
with invertible D_i and D_0=D_T=I preserves all R.

Here is the conversion back to a transition when all panels have
rank d. Select the lexicographically first d independent columns
on each side and take their two square submatrices L,R in *any*
ordered basis of (E1). Read L^(-1) R. A common invertible left
multiplier has no effect on the selection or value. If Q_i is
the first basis of columns in X_i, the result is

    Q_(i-1)^(-1) B_i Q_i.                                         (E2)

The right selection in one slot agrees with the left selection in
the next because B_i is invertible. Hence the product telescopes
with no accumulated error. There is no need to identify the original
rows or their coordinates in a canonical basis. At T=1 this is
just the graph [I | B_1].

## 2. Concrete short publication

Take a dictionary of R<=J^(1-gamma) binary column tables, gamma>0
fixed, identical across the I rows. These tables may be arbitrary
bounded poly(N) functions of common public data, even the public
columns at several boundaries; they must not depend on a private
slot or on a private panel. Different slots can have different
dictionaries. The letter accounting below pays for the tables.

For each fixed row and slot form by linear elimination all vector
functions f on j with w_(i-1)+w_i coordinates in the dictionary
span and satisfying

    f(j) in R_i(j) for all j.                                     (E3)

The actual compiler inputs here are full tables. Form the equations
using the canonical spaces in (E1) and a fixed ordering of coefficient
variables. The observable test is whether evaluations of (E3) span
R_i(j) at every j. Take d stages of b+1 linear combinations each.
At each stage, at every still deficient address seek one increase
over the span at the beginning of that stage. A uniform combination
of the full solution basis succeeds at any such address with
probability >=1/2. Serving half the unserved addresses per choice by
conditional expectations suffices: for unfixed binary coefficients
failure is a system of linear equations. After b+1 choices no
unserved address remains. This gives d(b+1) rows which realize all
the spaces when the test passes. Use deterministic ties, fixed
dimensions and zero defaults on any failure. The construction,
including the test, depends only on the common dictionary and (E1).

Publish the coefficients of just these selected rows, or directly
print their scalar evaluations as follows. For each coefficient use
an I-entry row lookup and for its feature a J-entry column lookup.
AND each pair and XOR over features. Disjoint equality tests and
the linear-price whole-product XOR of [row-route](row-route.md)
Section 5 give price poly(n)(I+J) R per resulting bit. In particular
the choice of the linear combination is not a per-cell lookup.
Among the selected rows choose the first basis and implement (E2)
by trying all fixed-d minors with parallel first-success tests.
There are poly(n) candidates, so bounded fan-in depth O(log n)
above the feature sums suffices; use defaults if either rank fails.
The ordered d by d products add O(log(T+1)) depth. Thus total
prepadding price, including all unfolded copies, is

    2^o(n) (I+J) R <= 2^(h-gamma b+o(n)).

A common bank rather than a fixed control alphabet is permitted
here because this is the **joint** packed issuer. The R separate
column lookups are explicitly charged. For common low-degree
monomials one may instead print the row's expression in poly(n) R
letters before packing. Bounded generation and all table operations
take poly(N,s) time and space. Run exact verification and fallback
as in Q45 on the two ordinary endpoints, not during the comparisons.
Any fixed SC saving below gamma/2 fits.

## 3. What this does for the actual seeded panels

Use w_i=d+n^2 for 0<i<T. Take the X columns independently as in
(46.1), with each public column shared across all rows. For one
move in a single row program **all** the w_i public columns at its
cut, one at a time by (46.3) with D=g. Keep every old key until
all the columns have been programmed. This costs <=w_i eta:
at one introduction the auxiliary seed for that column is not
needed by any other object, and an independent uniform challenge
gives an ordinary public column even given its old seed and mode.
Regenerate all rows using the same public columns. This argument
does not require the other columns to be ordinary: generate any
previously programmed ones with both independent seeds.

Change **all** the keys at that cut in the selected row together
with the two slots. Equation (46.3) gives exactly X_i'=g X_i,
keeping every public column. Sections 1-2 couple the entire
unverified list identically. In particular neither a proof for
a single changed column nor any accuracy on this draw is needed.
Restore all columns one at a time at cost <=w_i eta using the
opposite challenge as in Q46. All comparison terms use only the
same ordinary black-box generator input with enlarged test sizes.

Writing u for a uniform bound on probability of any inadequate
fit (E3) on the ordinary roots, one sufficient one-call bound is

    2^(h+o(n)) 2w eta + 2u
        + 2 I J (T-1) [w eta + (2^d-1) 2^(-w)],   w=d+n^2.

The final term is Q46's rank calculation; full verification failures
are charged only at ordinary roots. The tests may know both input
descriptions, and fresh repetition multiplies this bound with
room for the other calls. At a single j one may instead require
that the span actually selected there suffice, allowing utility
analyses with more elaborate postprocessing. No such error change
is used in the displayed bound. In particular we do **not** infer
small u from the generator premise or from compact evaluation given
the individual seeds.

## 4. A family with a complete construction

For each inner cut prescribe a common public space V_i of functions
from the b-bit address to binary d-columns. Require:

1. The constant columns belong to V_i. For every allowed transfer
   g at that cut, multiplication by g preserves V_i. These
   requirements are simultaneous, not selected after seeing the move.
2. The scalar coordinates of V_i lie in a public span of at most
   J^(1-gamma) functions, with the space and basis constructible
   in poly(N,s). Use a constant space at either end.

The transformation now needs no cryptographic premise at all.
In each supplied row let P_i=B_1 ... B_i and form the linear space
of column tables P_i V_i. Select d(b+1) columns H_i in this space
spanning d dimensions at every j by the same deterministic procedure
as in Section 2, starting from the canonical basis in ambient table
coordinates. The constant columns guarantee success. Set

    X_i=P_i^(-1) H_i,       H_0=I_d,   H_T=P_T.

Use X_0=X_T=I_d as before. Under one allowed move only P_i changes,
by P_i'=P_i g. Consequently its **space** and its selected H_i are
identical. The X_i transform as required, so Section 1 applies.
More generally equality of the spaces P_i V_i on the two layouts,
and of their final products, suffices: (E1) is simply the row
space of [H_(i-1) | H_i] at each address. These H are internal
tables; no unpriced table is printed.

For utility, every column of X_i belongs to V_i. Use both neighboring
scalar dictionaries and also all monomials of degree <=2 times
their features in the dictionary of (E3). This enlarges the size
by at most poly(n), since every B_i has at most two address
positions. The d actual rows in (E1) now witness the spanning test
at **every** address. Therefore Section 2 is exact on every row,
and yields identical lists whenever equivalent roots are connected
by allowed moves. The proof does not need to find the connecting
path. It holds also when intermediate layouts are not supplied.
One can alternatively issue a local randomized version: sample
columns uniformly in V_i and reindex them by g. Uniformity is
preserved by invertibility. With w=d+n^2 columns, at each address
uniformity on d bits follows from the constants; rank failures cost
at most I J (T-1)(2^d-1)2^(-w). The deterministic construction
avoids even this failure term.

**Explicit schedule test.** At a cut draw an arc b' -> a labeled c
for every allowed I+c e_(a,b'), c a literal or 1. Start with 1
at every vertex and close the binary spans by multiplying a source
function by the arc label and adding it at the destination. This
terminates after <=dJ dimension increases and is ordinary table
linear algebra. The direct sum over vertices gives V_i: adding
c times coordinate b' to coordinate a preserves the space in both
directions. One sufficient condition is that every walk product
that is not identically zero uses <=floor(delta b) different
address bits, for a fixed delta<1/2. Indeed the spans are generated
by these products, of degree <=floor(delta b). Then R including
the two-bit slots costs <=poly(n) 2^(b H_2(delta)), with no **sum
of adjacent degrees**. The resulting SC saving can be any fixed
positive value below (1-H_2(delta))/2. Directly checking the
dimensions also permits high-degree products in small spans.

For example allow the full elementary alphabet within one side
group of coordinates using the first third of address bits, and
independently within a disjoint group using the next third. Allow
only one-way arcs out of both into a final group, these arcs
carrying any literal; within the last group allow only constants.
There may be arbitrary repeated transfers, cycles and use of
every literal at this cut, but any walk uses at most b/3+O(1)
bits. The groups and addresses can change again at the next cut.
Even simpler, with an acyclic directed graph at each cut one may
use arbitrary literals on every arc, and all degrees are <=d-1.
These are statements about **allowed transfers**, not restrictions
on the number of printed slots or on their local truth tables.

**First open step.** For the unrestricted Q35 paths there is no
bound here on the dimensions in Section 4. With all control labels
on both directions of one edge, alternating the directions can
already generate every squarefree monomial, so that particular
span bound is unavailable. For Section 3 a sufficient missing
lemma is a short common dictionary, or another short synthesis of
the invariant joint tables, giving the required ordinary utility
on the actual roots. The joint construction proves the comparison
step separately; it does not claim both properties for unrestricted
inputs or a solution of (46.4).
