# Q224. Two thin strips and a shared local witness

21 December, direct drafts on 146675c. [Contract](plan.md),
[Q159 Sections 2-3](balanced-quotient.md), [Q160 Sections 3-4](
fair-tiles.md), [Q164 Sections 1 and 5](rank-shift.md).
**Author construction and transfer.** This uses the actual supplied
packet. The compact forward representation and its two-move structure
are unconditional. The missing step is a joint publication, not
another rank or pricing estimate. No new assumption is made.

We use binary arithmetic throughout. Positive NOT/CNOT/Toffoli on n
wires, distinct wires per gate, rightmost acts first; N=2^n, any fixed
polynomial input bound, bounded poly(N) generation, exact on every
tape, common length Theta(N^(1-eps)), and negligible comparison for
the whole word given both inputs including unequal lengths, nonuniform
poly(N) tests and poly(N) fresh calls. This note addresses the
intermediate issuer, not the entire upward proof.

## 1. Target and common visible fields

Use the fair Q160 version of the two-list interface at the Q164
dimensions. For n/4<=h<=n-3 set b=ceil(h/2), M=2^(b+o(n)),
W=2^floor(b/64), m=M/W^2, T=2^floor(b/65536),
k_b=2^(2 floor(b/12)), K=2 k_b+1. A list has at most
d=T(R2+2n^2) lanes per tile as in Q160; R2=poly(n). Take

    q=2d+4n^2,     I=J=the first q indices in a tile.

Here I,J are local index lists, not the outer price variables.
Eventually q<=T^2<W. Empty active lanes cause no problem.

On one input the issuer has the M by K binary matrix H=[D | U]
and the factors of F on all tiles. In the proof the two inputs
are the Q160 independent fair lists giving F_0,F_1 with
U=F_0+F_1+D z. Define c_s=c_H(F_s) by the fixed linear section
of Q159, and Y=F_s+H c_s. This table is the same for s=0,1
by the section identity. No conditioning on the rank of H is
made. The only extra fields we need make visible are

    P_t = Y_t[:,J],      Q_t = Y_t[I,:]                          (224.1)

on each tile t. These fields are jointly identical even when
both inputs and all the external context are given to the test.
They exclude the full Y. Their combined size is <=2q M/W bits.

## 2. A short representation with two kinds of variables

Write H_t c for the restriction of H c to tile t. Define

    L_t(c)=P_t+(H_t c)[:,J],     R_t(c)=Q_t+(H_t c)[I,:].

Take one q by q binary matrix G_t per tile. The read at (t,x,y) is

    (H_t c)[x,y] + (L_t(c) G_t R_t(c))[x,y].                  (224.2)

The issuer on input s has c_s. At c_s the two strips in this
formula are precisely the strips of its own F_s. It can select
G_t by ordinary elimination on its supplied factors as follows.
Discard inactive lanes on the supplied tape, and write F_s=A_s B_s
on this tile, with active inner size d_s. It suffices to have

    B_s[:,J] G_t A_s[I,:] = Id_(d_s).                         (224.3)

When the two thin factors have full row and column ranks,
respectively, take a right inverse and a left inverse and multiply.
Then (224.2) is Y. For d_s=0 use zero. Use fixed pivot ties.
If a required rank fails, take the flagged clear fallback in
Section 5; do not assume rank success on every tape.

There is a useful exact linearization. Put a=(1,c) and use as
one **global** record u the coordinates a_i a_j for 0<=i<=j<=K.
The constant, c_i and diagonal repeats may be identified. Expand
only in this record; leave the G_t intact. Denote the resulting
read by R(u,G) using the common H,P,Q. With G fixed the read
is linear in u; with u fixed it is affine in the full list G.
The table is specialized at a **supplied** u on actual calls.
One does not need to issue the expanded coefficient table.

## 3. A bridge in witness space

On a comparison tape form A=[A_0 | A_1] and B=[B_0; B_1]
at each tile. One common G_t^* can satisfy

    B[:,J] G_t^* A[I,:] = Id_(d_0+d_1).                      (224.4)

This gives (224.3) at both inputs and also the two cross products
B_s[:,J] G_t^* A_(1-s)[I,:]=0. Conditional on the switches of
Q160, retained factors in both lists are independent fair arrays.
For a nonzero combination of d_0+d_1 columns of A[I,:] the
chance of zero is 2^(-q), and similarly for B[:,J]. A union
bound over nonzero combinations and tiles gives failure at most

    2 m 2^(2d-q) <= 2 m 2^(-4n^2).                           (224.5)

This also covers the individual ranks; it does not require the
postprocessed Boolean test to be independent of those ranks.

Consequently there is a path with just three edits, all giving
the exact same Y:

    (u_0,G_0) -> (u_0,G^*) -> (u_1,G^*) -> (u_1,G_1).          (224.6)

The middle edit is linear in one shared record of size O(K^2),
not m such records. Only the proof ever forms G^*. In particular
this argument would **not** justify giving G^* to either issuer.

At fixed c, an end edit is even a sum of rank-one changes with a
zero on one side. For one tile let L=L_t(c), R=R_t(c). The
kernel of X -> L X R is the sum of matrices with columns in
ker L and matrices with rows annihilating R. In bases adapted
to ker L and im R the map tests the submatrix from im R to a
complement of ker L, so exactly the other matrix units are
free. Undoing the bases gives the rank-one changes. This proves
connectivity, not a constant total comparison cost for charging
all such steps separately.

## 4. Price of the unprotected read

Use [bilinear bottom Section 7](constructive-resume/bilinear-bottom.md)
with Q164's changed dimensions. A long parity uses concatenation of
conditional order-two instructions and a fixed product test. A fixed
number of levels of AND, NOT and parity costs a constant multiplicative
number of copies in addition to the stated scans. Distinguish public
controls common to all groups from group-specific columns.

* Scan P[:,j] at (t,x) or Q[i,:] at (t,y) in m W alternatives
  per index. G_t[j,i] uses m alternatives. The local U strip
  terms can likewise be stored in m W alternatives with chosen
  row constants: these use just the thin strips, not the whole U
  per reading row. The D columns at each fixed addressed strip
  position are global controls, as at the original address.
* For the actual rank-one u, (224.2) costs at most
  poly(n) q^2 (M/W + K) global alternatives plus one use of
  the whole U in the direct H_t c term. The G entries and the
  row-specific P,Q,U strips can be given their entire list
  with that budget. Evaluate each L,R before multiplying.
* Even for the expanded u one can avoid multiplying K^2 by
  M/W. The quadratic term contains products of two D controls
  with a row coefficient: O(K^2) per i,j. With one P,Q or U
  strip group it as that selected bit times **one parity**
  of at most K global terms. With two such strips use just
  their product. Multiply by G_t[j,i] after taking the sum.
  Thus poly(n) q^2 (M/W + K^2) global alternatives suffice.
  The H_t c term again uses the whole U only once per row.
  All addressed global D bits can be obtained by restricting
  public control tables to the same name representatives as
  in that section; a different fixed i or j costs a copy.

This is <=poly(n) M/T since W>=T^1024 and K^2<=2^(b/3+O(1)).
The one whole U use per group costs poly(n) g subbank alternatives,
g=T^2. The bounds are on literal scans and all stored row data,
not just the private witness lengths. They allow neither an
M-entry extra control per row nor an m K^2 term in the read.

## 5. First unpaid step, stated for actual inputs

Produce a bounded issuer for (224.2) given its common fields and
one (u,G), at the Q159 option prices **including** its masks and
copies. It suffices to compare the full literal distributions
on the three pairs in (224.6) at absolute Boolean cost <=1/(512 C)
per pair with C=2^100, given both original lists, the common
fields, z and the rest of the comparison tape. It is enough
to read Y with <=M/T errors except with probability <=1/(512 C)
at honest endpoints. This is a task, not a new assumption.
In a reduction form the path entirely on already sampled list
tapes. On rank failure the proof can pay (224.5) on the original
law, with no ordinary challenge selected on a good event.
The issuer can take the ordinary Q159 checked clear fallback
on individual rank failure or utility overflow and the simulator
the indicated fixed dummy response for the designated row.
This conditional result uses Q159's separate verification,
full-context and price transfers and Q160's list and last-edge
laws. The telescope costs 3/(512 C)+o(1)<1/(128 C); the
utility and last-cycle transfers are separate from that sum.
Only the final negligible gap, after the signed amplification
and outer transfers in those notes, would handle the fresh calls.

One can always make either individual edit type identical by
retaining the *other* variable and using a fixed linear section
of the read in the edited variable on the supplied witness. This
is a statement of the difficulty: those are **different**
issuers and neither proves both types. The unprotected price
calculation is not a security proof. No procedure here infers
a missing factor or hidden assignment from public data.

## 6. Reproduction

On 146675c plus drafts, Python 3.14.4, no dependencies or seeds:

    python3 -B experiments/20261219-xio-direct/check_strip_interpolation.py

[Results](strip-interpolation-results.json). Enumerated pairs of
one-lane left and right strips with q=2,3 and a fixed additional
row and column. The check uses the forward equation with
H=F_0+F_1, c_0=0, c_1=1, Y=F_0; no pivot section is needed
for this identity. The 36 and 1764 full-rank cases give the
same result at all four vertices of (224.6), including 32 and
1568 cases with different endpoint middle matrices. These are
algebra checks, not a check of the conditional publication.
