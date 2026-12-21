# One strip and a simultaneous right extension

21 December 2026 on 146675c with direct drafts.
[Checkpoint](one-strip-checkpoint.md), [Q224](../strip-interpolation.md),
[review](q224-audit.md), [Q159](../balanced-quotient.md).
**Unconditional forward identities, simultaneous coupling
and price. No whole-publication agreement yet.** Binary
arithmetic. Use the Q224 dimensions h,b,M,K,W,m,T,d,
q=2d+4n^2 and the same full-context comparison. This
changes the interface of the inner read, not the outer
positive n-wire implementation. No premise or inference
of absent trial data.

## 1. Eliminate the global quadratic record

On each tile split the columns into J of size q and its
complement E, of size w=W-q, in public order. Use only

    P=Y[:,J].

The other visible strip of Q224 is unnecessary. For the
active lanes of a supplied trial write

    F=A [V | Z],      V of size d_s by q, Z of size d_s by w.

These are supplied arrays, not factorizations to be found.
Use the actual c=c_H(F) of length K globally. Choose any
local q by w matrix S satisfying V S=Z. One bounded
issuer draw on full row rank uses a fixed right inverse
C of V, takes an independent uniform q by w matrix R, and
sets S=R+C(Z+V R). This is uniform on the affine solution
set since I+C V maps onto ker V and fixes that kernel.
No constraint is needed for d_s=0. As in Q224 take the
checked fallback on failed rank. At an eligible tile read

    J: P,
    E: (H c)[:,E] + (P+(H c)[:,J]) S.                        (O1)

Indeed the parenthesis is A V, so its contribution is
A Z. This is the correct Y. The construction also works
with a deterministic compatible S when the coupling below
is not required.

At fixed S, (O1) is affine in the **original c**, not a
tensor lift. At fixed c it is affine in all the S's. With
S fixed and a translation b of c the difference on E is

    (H b)[:,E] + (H b)[:,J] S.                               (O2)

This depends on H,S,b only, not the original choice of c
or P. With c fixed the difference for S -> S+R' is
just A V R'. A column of R' in ker V costs zero on every
row of this tile. These are simultaneous linear identities,
not normalized representatives of the two axes separately.

## 2. A joint proof coupling with low-rank end changes

In the proof only, stack V_0,V_1 to get V and likewise
Z_0,Z_1 to get Z. For the rest of this section take full
row rank of the stack. Conditional on the switches it
fails somewhere with probability <=m 2^(2d-q) by the fair
right factors alone. Neither a rank of A nor a rank of H
is needed. No sampling algorithm is conditioned on seeing
the other input.

Draw S* uniformly subject to V S*=Z on each tile. Choose
a right inverse [C_0 | C_1] of the stack; thus V_i C_j
is identity for i=j and zero otherwise. For independent
uniform d_i by w matrices R_i set

    S_0=S*+C_1 R_1,          S_1=S*+C_0 R_0.                  (O3)

Conditionally on **both** inputs, S_s is exactly uniform
subject only to V_s S_s=Z_s. For example ker V_0 is the
direct sum of ker V and im C_1: subtract C_1 V_1 x from x
to get the first summand, and V_1 C_1=I gives uniqueness.
Apply this to each column, also when a summand is empty.
Thus no inverse for the stack is required in a real call.
The comparison path is

    (c_0,S_0) -> (c_0,S*) -> (c_1,S*) -> (c_1,S_1).           (O4)

The first and last steps are each **one simultaneous**
shift of rank <=d per tile, with every column annihilated
by the relevant V_s. At the middle step use (O2) and
H(c_0+c_1)=F_0+F_1: the strips of this difference extend
by the same S*. These identities hold at all addresses,
not only on average. In particular at the middle node the
common read is realized by a single ordinary coefficient
space and one linear extension of the two supplied row
factors. No production table is needed for this path.

There is a useful exact reversal of the **proof law**.
Given the switches and V_i with the stated rank, sample
S* uniform without constraints first, then set Z_i=V_i S*.
Since the stack is surjective, these Z_i have precisely
the independent fair joint distribution, and the posterior
law of S* given them is uniform on the common extension set.
All the remaining originally independent variables, including
inactive lanes, have their original law. Form U,H,c_s,Y,P
after generating these inputs, not before. This reasoning
does not assert a uniform S* conditional on those common
fields. In particular no U or Y is replaced in the comparison.

## 3. Price and first unpaid step

For each fixed strip index j use one (tile,x) scan for P,
one for the restricted U entry, and a (tile,y) scan for
the selected S bit. As in Q224, restricted D columns are
global controls, with at most K coefficient terms. Multiply
the resulting strip bit by the selected S bit and sum over
j. The direct full H c term uses one copy of U up to fixed
program factors, and the branch on J uses the common P
scan. This costs

    poly(n) (q M/W + q K + K) global,
    poly(n) g subbank alternatives,

including the m q w bits of extension data and the strip
fields. Use the fixed-depth parity and product realization
of bilinear bottom Section 7. Both bounds fit Q224, now
without q^2 or K^2. The same calculation even allows
q<=W/T with q>=2d+4n^2: K W=o(M/T). Fixed orders, full
cost for disabled positions, verified correction, small
sizes and honest fallbacks remain as in Q159-Q160.

For any proposed publisher of (O1), only two kinds of
estimates are required in (O4): the change in (O3) at
one fixed endpoint and the common-extension middle change.
The two ends have the same integrated requirement by
exchanging list names, using a permutation-equivariant
choice of inverse (e.g. the inverse on the first independent
columns, zero elsewhere) and allowing arbitrary context
generated from the two lists. The test itself may be
relabelled too. Bounds 1/(512 C) at each use cost at most
3/(512 C)+o(1) including the rank loss. The actual
generation on either side uses its own single-list draw
only. This is not a bound for a test without the lists.

**Remaining gap.** The existence of the shared S* is
not publication of it. Equalizing the read with c fixed
does not justify exposing c on the middle move; using S
as a fixed parameter on the middle move does not justify
exposing S on the end moves. I have not proved the two
comparisons for one publisher of the required price.
