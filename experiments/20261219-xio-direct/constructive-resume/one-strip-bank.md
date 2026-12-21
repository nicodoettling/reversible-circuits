# A shared extension bank with a random rank increment

Role 2 on 146675c with direct drafts.
[Checkpoint](one-strip-bank-checkpoint.md),
[one strip](../discovery-resume/one-strip.md),
[previous binary field](strip-bank.md),
[Q165](../one-relation.md), [plan](../plan.md).

**Constructive partial result.** The binary remainder can be traded
for one random matrix of controlled rank per tile **shared by the
whole group**. There is a simultaneous comparison of all local
moves even with additional cross-products of this matrix in the
literal output. It does not expose a planted extension or require
a comparison of the two rank factorizations. A single global
change of one requesting row is left. I give an actual joint
printer and the exact binary translation left by its coupling.
I do not have a bound on that last change.

The target is B on positive n-wire NOT/CNOT/Toffoli words (distinct
wires per gate, unordered controls, rightmost acts first), N=2^n,
every fixed polynomial source bound, bounded poly(N) generation,
exact on every tape on the original wires and common length
Theta(N^(1-eps)), constant eps>0. Compare all public data and
the entire words given both equivalent spellings including unequal
lengths under nonuniform poly(N) tests and poly(N) fresh calls
with negligible-in-N gap. The following is for the spelling-based
packet interface, not reconstruction from an arbitrary table.
All new calculations are unconditional and over F2. They use
supplied factors and freshly sampled tapes only.

## 1. One shared extension, including the omitted row

Keep the original [Q164](../rank-shift.md) dimensions, not the
retuning in strip-bank Section 6:

    n/4 <= h <= n-3, b=ceil(h/2), M=2^(b+o(n)),
    T=2^floor(b/65536), W=2^floor(b/64), m=M/W^2,
    k=2^(2 floor(b/25)), k_b=2^(2 floor(b/12)), K=2 k_b+1,
    d1=R2+2n^2, d=(T+1)d1, a=d+n^2,
    r=16a, w=W-r, p=5a.

Here R2=poly(n) is as in Q164. Eventually r<W and
p+d<w. Use J for the first r columns of each W by W tile
and O for the rest. The strip is wider by only a constant
factor asymptotically. I use r instead of q and B instead
of Z for the right off-strip factor of one-strip, to keep
Z available for the binary bank of strip-bank.

Use T actual packets and packet 0 of Q165 with the same D.
For each packet j the genuine supplied factors on a tile give

    Y_j = A_j [V_j | B_j] + D z_j,      H=[D | U],
    U = sum_(j=0)^T Y_j.

Here a matrix such as D acts on all M addresses; restrict the
result to the indicated tile. Discard inactive lanes using the
switches on the given tape. Denote the remaining lane count
on this tile by d_j<=d1. Across the T+1 packets of the genuine
group these right factors are fair and independent conditional
on the switches on the Q160 law. All formulas include both ports.

The actual public strip for row j>0 is P_j=Y_j[:,J].
Real uses the set A of packets 1,...,T. Sim at i uses the
set A' containing all except i, including 0. In both make U
as above using the supplied answer at a missing i. Use the
following global column c_j and list expression, global
coefficients constant across tiles:

* For each available requesting row use c_j=(z_j;0) and
  its own list.
* For missing i use c_i'=(sum_(j in A') z_j;1) and the
  sum of all the lists in A'.

Thus in either case

    L_j = P_j+(H c_j)[:,J] = sum_(l in list j) A_l V_l,
    Y_j[:,O]+(H c_j)[:,O] = sum_(l in list j) A_l B_l.       (1)

These identities even hold at an arbitrary supplied Y_i by
the definition of U. In particular P_i is obtained from the
supplied answer, not by using its factors. In the comparison
on the genuine tapes, the only c change is c_i -> c_i+b*
where

    b*=(sum_(l=0)^T z_l;1),   H b*=sum_(l=0)^T A_l[V_l | B_l].

The latter equality is a binary **forward** identity, not a way
to find the coefficient from a table. The other c columns are
unchanged.

Stack the available V_l,B_l as V_A,B_A; write d_A for the
row count. Sample S_A uniformly subject to V_A S_A=B_A by
the right-inverse procedure of one-strip Section 1 on those
factors. For a matrix Q of shape r by w per tile put

    H_Q c = (H c)[:,O]+(H c)[:,J] Q.

For every row we have Y_j[:,O]=P_j S_A+H_(S_A) c_j.
The common extension S* is sampled in the proof only by imposing
all T+1 systems. The stacked V_all fails full row rank somewhere
with probability at most

    m 2^(d-r).                                                (2)

Indeed condition on switches and union bound over nonzero row
combinations on each tile. This also covers both endpoint ranks.
There is no hypothesis on the A_l or on rank of H. At a failed
available rank enable a clear one-packet scan per real row in
that group, with a fixed dummy at the missing row in simulation.
This costs no direct row table even on failure. Use fixed
fillers elsewhere. The estimate (2) is on the original group
law. No additional event for a different group is needed.

## 2. Trading the top bit for a private product

Draw per tile

    E_A = X_A R_A,       X_A : r by (p+d_A),
                         R_A : (p+d_A) by w,                 (3)

with all entries independent fair bits. No conditioning on rank
or sampling until success is required. Issue

    Q=S_A+E_A.

For clarity this Q is an extension field, not a modulus.
On O, the new read is exactly

    Y_j[:,O] = P_j Q + H_Q c_j + L_j E_A.                     (4)

Thus a private product remains. Neither factor is obtained
from the public field.

Here is the connection to the moving y of strip-bank, rather
than an independent approximation to that change. Specialize
its local message to S_A and use global record (1,c_j).
The binary auxiliary needed after doubling the small lifts
there is L_j Z for the common top bit Z of that note. Supply
instead Z+E_A and use

    L_j Z = L_j (Z+E_A) + L_j E_A.                            (5)

The first summand has the usual public linear plates in (1,c_j).
In a change S_A -> S* both Z and E_A translate by the same
Dg=S_A+S*, so this entire extra array stays put. The sign of
the original low key change is as in strip-bank (13); its
top-bit change is binary. The same panel can be shared by all
rows because S_A is common. On a c change the top bit and E
can be held fixed. This is a way of paying for the unprojected
part of Z without asking whether V_1 annihilates another
side's kernel. For the actual printer below it is simpler to
drop the entire rounded bank, including its response and keys,
and use (4) directly. No security property of a panel is needed.

## 3. Simultaneous rank update with protected cross-products

Here is the useful extra freedom. Allow a list F of at most
a additional binary rows of length r per tile, chosen before
S_A,E_A from available data and independent auxiliary coins.
It is enough that V_missing be independent modulo the rows
of V_A,F. There can be dependencies inside F. The following
is a comparison at a fixed available set A; the list need not
be published. Its protection includes **any** joint use of

    Q,   V_A E_A,   F E_A,   F S_A,                            (6)

and the available packet data and list coins. In particular
one can use arbitrary left combinations, conditional choices
and normalization from those products. The coins of (3) and S_A
are not individually included. If F is iid fair, independent
of both lists, failure of full row rank of [V_all;F] anywhere
costs at most m 2^(d+a-r). This is sufficient, not necessary.

Write l for the missing packet and t=d_l on a tile. Take a
row basis of [V_A;F], then append V_l to form the full-row-rank
matrix B of row count b0<=d+a. On the complete comparison tape
sample C uniformly from

    V_A C=0,    F C=0,    V_l C=I_t,

using a right inverse and fresh kernel coins. Independently
sample S* as in Section 1, W0 uniform t by w and X_A,R_A
as in (3). Use

    S_A=S*+C W0,             E*=E_A+C W0.                     (7)

This uses a **random** simultaneous inverse for the missing
block. For each fixed C the first equation gives the right
uniform endpoint law by the direct sum of ker V_all and
im C in ker V_A. In particular S_A is independent of the
list coins and E_A conditional on the supplied data. Every
entry of (6) is unchanged when (S_A,E_A) is replaced by
(S*,E*): the two increments cancel in Q and the other
products kill C. No product of a *new* opposite list with E
is asserted to agree.

**Law at the other end.** Conditional on both inputs and
the list coins, the joint law of S*,E* is within

    2^(b0-(p+d_A)) + 2^(b0-(p+d_A+t)) <= 2^(1-3a)            (8)

in TV of independent S* and X*R* with fresh fair factors
of inner size p+d_A+t. This bound includes the possibility
that either random product has less than nominal rank.

Indeed E*=[X_A | C][R_A; W0]. The second factor is iid
independent of the first factor and S*. Insert an independent
uniform invertible change on the inner dimension k0=p+d_A+t,
multiplying the first factor on the right and the second on
the left by its inverse. This is an identity of distributions
for the product; a uniform group element is used for analysis
only. Apply a fixed invertible row-coordinate change with
first b0 rows B. The first b0 rows of the transformed first
factor before inner mixing are [B X_A | B C], with B C
fixed. They have full row rank except with probability
<=2^(b0-(p+d_A)), already from B X_A. All remaining rows
are independent fair rows, independent of this block since C
was uniform on its entire solution set. After inner mixing,
the first rows conditional on full rank are uniform among
full-row-rank matrices by transitivity; the remaining rows
are still iid and independent. Compare to a completely fair
first factor, whose analogous failure probability is at most
2^(b0-k0). This gives (8) by a coupling and postprocessing.
It would not suffice to add a fixed matrix to an arbitrary
random matrix of small rank. The independent random right
factor W0 and the unobserved random extension C are essential
in this proof. In particular one must **not** condition W0 on
the resulting S_A when invoking (8).

The same proof for A' arrives at exactly the same nominal
inner size p+sum_l d_l, even when the two omitted counts
differ. The hatted laws at this common size can use identical
coins in the global comparison. If t=0 no update is needed.
All bounds are summed over the m tiles, not multiplied by a
number of products in (6). The reason to retain low rank
rather than a fresh uniform matrix in (3) is that the full
perturbation, when used in generation, has a single short
factorization even after handling all the extra probes. It
does not license printing the two factors during (7).

## 4. An actual cross-term printer

The following full output illustrates where the local agreement
ends. Independently on every tile choose public J0 of size W by a
and private F of size a by r, both fair. They may be shared by
all T requesting rows. In addition to Q and the common data issue
one binary matrix per row in the form

    X_j = (L_j+J0 F) E_A.                                    (9)

This is one low-rank product, **not** the three factors. Use
deterministic rank coding of the product made by the issuer on
its own tape: the first independent columns in order and the
coordinate matrix on them, padded to width r, with a fixed
zero convention. Equivalently select the first independent
right combinations modulo the kernel of the actual left factor,
using only the local generation factors, and apply the left
factor to the selected columns. Both give the same deterministic
coding of X_j, without factoring any supplied response.

On O form a binary reading matrix with the following columns:

* the K columns of H_Q;
* the left J0 columns with arbitrary opposite coefficients
  on each tile;
* the T single matrices X_j, each viewed on all O addresses.

For row j the known coefficient on these blocks is respectively
c_j, F E_A, unit_j. The total is Y_j[:,O]+P_j Q by (4).
Apply a fixed **linear** projection of these supplied coefficient
vectors along the kernel of the binary matrix, using ordinary
elimination with fixed coordinate ties. Thus equal images give
identical coefficients. This is over F2, not the least-residue
section over a ring. Read this linear combination plus P_j Q;
read P_j directly on J. This is correct for every tape including
zero products, no left rank assumption and an arbitrary missing
answer subject to the stated rank convention. There is no
private input to the reader.

On each of the two local changes the actual X_j, all public
data and every normalized coefficient are preserved under (7).
Indeed L_j is the appropriate combination of the available
factors in (1), and F E_A itself is preserved. The unused
packet's auxiliary factors do not enter any actual law.
No other group, public matrix or port alias is changed. The
full Boolean cost for the two local moves and exceptional
rank events is at most

    2 m 2^(1-3a) + 2 m 2^(d+a-r).                             (10)

The second term allows separate independent F draws in the
two proof changes. The proof holds given the full original
comparison data, including both lists; it is not a comparison
after forgetting a peer's spelling.

### The remaining global law

At S*,E* the change of (9) is just

    X_i -> X_i + (H b*)[:,J] E*                              (11)

with the other X's fixed. Again this difference is
independent of the designation. The rank-bounded local movements
of S and E have already been paid; the product in (11)
is on *one shared random tape*. It is not a new input.
All the readings remain exactly the desired ones because
H_Q b*=(H b*)[:,J] E* there.

For this printer it is possible to integrate the middle
coins even more explicitly. Conditional on the packet data
and F, the map [V_all;F] X* is full-row-rank except for
probability <=2^(d+a-p) per tile. The resulting product
[V_all;F] E* is then a uniform matrix of that many rows
since R* is fair. Given E*, Q=S*+E* is uniform in the
fiber V_all Q=B_all+V_all E*. Thus, up to that failure
cost and the earlier rank losses, one can instead take

    Q uniform,      M0 independent fair a by w,
    W_l=B_l+V_l Q,       M0=F E* in law,
    X_j = sum_(l in list j) A_l W_l + J0 M0.                  (12)

Use the same Q,M0 on both sides. This is a forward law
calculation: no value is derived about a missing packet
from an answer. One way to realize the normalized
coefficients in (12) is to use the available c and M0 as
in (9). The list for i changes from i alone to all others.
There is one random shared mask J0 M0 and a common extension,
not a new independent X_j for each address.

**Important limit.** In (12) the same mask on all rows
does not give a translation for a single row. Even for a
separate M0 per row a shift of that coefficient block would
only directly pay changes in the left J0 span. In particular
sharing the random low-rank error does not by itself absorb
(11). Conditional on both packet lists and Q the factors
W_l in (12) are fixed; the independence before Q is retained
does not allow resampling their products in the global step.
The earlier O3 coupling alone gives no replacement here.

## 5. Price and first gap

For the T-row version use I=2^floor(h/2), Jsize=2^b.
All row coefficients including the extension plates H_Q
are global K-vectors or m a w opposite scalars on J0 or T
bits on the X columns. Store P on its strip, Q and J0 at the
corresponding single-axis indices, and X by the actual
rank codes. In the H_Q term evaluate the D parity on the
strip **before** multiplying by Q. The direct full U bit
is a separate common control; its strip values are just
short arrays. For each of r strip positions one scan by
(tile,x), one by (tile,y) and one K-term parity suffice up
to constant factors. A branch on strip membership uses the
same options. All products, corrections and clears are a
fixed number of AND layers over parity and equality scans
as in bilinear-bottom Section 7. A bound for global options is

    poly(n) [(T r+a+r) M/W + K(r+1)+T+M/T]
         <= poly(n) M/T

by W>=T^1024, r=T poly(n) and K<=2^(b/6+O(1)).
This includes all T product columns, not just the requesting
one. The other fields are within poly(n) T^2 subbank options
for T^2 groups, rbank=T^3. The literal scalar price remains

    2^o(n) [(I+Jsize) M/T + (I/rbank)(rbank+Jsize) T^2]
        <= 2^(h-floor(b/65536)+o(n)).

The private work, including all eliminations on the forward
objects, is bounded poly(N) on every tape. The actual issuer
uses just powers of two and fair factors; no uniform random
invertible is required by it. The comparison does not expose
trial coins of unexposed target ports in a completed cycle.
The upward dependencies, conditional slack xi=1/(4*65536)
and eps=xi/[144(8+xi)], common padding and finite conventions
of Q164 are unchanged, not independently certified here.

**First open operation:** find a compact joint encoding
of the cross terms in (4) whose whole output still compares
under the global edit. The local rule (6)-(8) allows the
rank increment even with extra probes. The printer (9) pays
those local changes but (11) remains, equivalently (12) with
its full context up to the stated errors. I have not bounded
this last cost by 1/(512*2^100) or closed the unrestricted
publication. A conditional group estimate would not yet be a
whole-word bound without the signed and higher transfers.
