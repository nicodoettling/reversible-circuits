# Pointwise rank-one transport, with no interpolation matrix

21 December 2026 on 146675c with direct drafts.
[Checkpoint](pointwise-grid-checkpoint.md), [grid](grid-headers.md),
[Q230](../uniform-headers.md). Same B contract and joint fair
input as that note. **Unconditional transport; exact agreement
for one given direction, not a simultaneous issuer.**

At each addressed position let P be the T by T matrix of adjusted
products in use, h its header array, and Y=P+E h the common
answers (E h means evaluation with this address row). Use column
vectors X=P 1, Z=P^tr 1 and bit S=1^tr P 1. In the proof only,
the changed data have

    P'=P+w v r^tr,             h'=h+u v r^tr,       w=E u,      (P1)

where v,r are the two unit vectors of the changed row. The same
formulas work for any odd-weight binary v,r. No algorithm is
given w or u. In characteristic two the elementary residual
P+X Z^tr changes by w(v Z^tr+X r^tr), since w^2=w.

## 1. One product rather than two

Use the four-element field with a^2=a+1. Let t=a+S, so
t^(-1)=a^2+S, with no exception. Form the grid

    C=P+t^(-1) X Z^tr.

For (P1) define D=X+t v, F=Z+t r. Then exactly

    D'=D,      F'=F,       C'+C=w D F^tr.                     (P2)

Indeed X'=X+w v, Z'=Z+w r, S'=S+w. Substituting
X=D+t v and Z=F+t r gives

    P=C+t^(-1) D F^tr+v F^tr+D r^tr+t v r^tr.

Taking differences proves (P2). In particular even the factors
on the right are fixed across this change, and their coordinate
sums are both a. This statement concerns the grid at a fixed
address, not rank one across a W by W address tile.

For a fixed specified v,r take the common records

    N=C+S D F^tr,   D, F,    g=h+(sum of all headers) v r^tr.

The read is

    N+a^2 D F^tr+v F^tr+D r^tr+a v r^tr+E g.

Everything is obtainable from the supplied data by forward
operations. These fields coincide without assumptions on ranks.
The computation is over pairs of bits and returns the original
binary value. On each address tile all original adjusted products
and their sums have rank at most 2d by concatenation. Each of
N,D,F is an entrywise polynomial of degree at most three in
such sums. An entrywise product of rank-R and rank-L matrices
has rank <=RL by multiplying each pair of outer products.
Thus O((2d+1)^3) slots per tile and scalar record suffice.
Issue canonical ordered column and coordinate factors of these
new invariant records with zero padding. Even copying the grid
costs poly(n) l (2d+1)^3 M/W plus poly(n) l q and the original
restorations; d<=T^3, W>=T^1024. The number of product layers
is fixed. The F4 labels involve no additional arbitrary gates.

## 2. Scope for the common envelope

For each fixed pair of directions the carrier in (P2) is
invariant. More explicitly

    C=N+S D F^tr

and S changes by just w. For all possible directions at once
the public expression for a column of D is an affine combination
of one single-axis answer, the total answer, the constant a
and columns of E. The same holds for F. Consequently every
change in (P2) belongs to the common span of products of at
most three such columns, with one of them from E. This statement
does not identify a missing header. The span can be read with
poly(n) T group occurrences: take monomials in the single-axis
answer controls first as formal types, and group the long E
parities before multiplying. For a **fixed output position**
only its two axis answers and the total are needed in (P2);
the two direction entries are constants, not a choice among
all the other marginal pairs. The fixed position can be
selected with row actions from the two T-entry banks. The
global cost uses O(q^3) coefficient positions and the Q230
basis change applied to those coefficients privately.

The low rank of C is before taking any section modulo this
span. A section gives a common table, but can introduce dense
E products. Conversely the actual short read in Section 1
requires knowing which v,r to use **also in Real**. That is
not allowed for the joint change of an unknown designation.
In fact its output calculation effectively stores P+S v r^tr
and absorbs the same translation into the header at that
position. It would be unjustified to sample a different
direction and assume equality for the requested one. The
still missing step is one common format with simultaneous
agreement and small residuals. No full Q230 or B claim.
