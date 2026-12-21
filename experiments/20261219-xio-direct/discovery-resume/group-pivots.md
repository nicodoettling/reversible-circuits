# One joint group, two orders of projection

21 December 2026 on 146675c with direct drafts.
[Checkpoint](group-pivots-checkpoint.md), [one strip](one-strip.md),
[Q227](../strip-pivots.md), [paired quotient](paired-strips.md),
[Q164 Section 1](../rank-shift.md), [Q159](../balanced-quotient.md).
**Unconditional forward construction and reduction.** Exact honest
utility and the prices below; comparison reduced to a change of
order at one state, not proved. This is a new group routine, not
an independence claim for correlated calls to a single-list routine.
No inference of absent packet data, no additional premise.

Use the [contract](../plan.md) for positive n-wire NOT/CNOT/Toffoli
(distinct wires, rightmost acts first), N=2^n, any fixed polynomial
source bound. The goal is bounded poly(N) generation, exact on all
tapes, same wires and common length Theta(N^(1-eps)), constant eps>0,
negligible in N comparison of complete words for all equivalent inputs
including unequal lengths, given both, nonuniform poly(N) tests and
poly(N) fresh calls. This note handles only a forward intermediate
step using the supplied trials of the spelling-dependent construction.

## 1. Start before the two lists are aggregated

All arrays below are binary. Use the Q164 and [Q224](../strip-interpolation.md)
dimensions for n/4<=h<=n-3:

    b=ceil(h/2), M=2^(b+o(n)), W=2^floor(b/64), m=M/W^2,
    v=floor(b/65536), T=2^v, g=T^2, r=T^3, l=2T,
    K=2 k_b+1, k_b=2^(2 floor(b/12)),
    d0=R2+2n^2, d=T d0, q=2d+4n^2.

Here R2 is the polynomial tile parameter of Q159. Eventually
q<=T^2, W>=T^1024. Take the first q local indices I,J for rows,
columns respectively. Use exactly the T actual packets followed by
the T extras of (159.1) with [Q160](../fair-tiles.md) Section 4.
For one group let v_j be the supplied raw answers (not the exponent
v). A packet supplies

    v_j=D p_j + F_j,       F_j[t]=A_j B_j

where t runs over tiles, subscripts t suppressed on factors. Keep
the active lanes in (160.5), with inner widths d_j<=d0. Put

    U=sum_j v_j,   H=[D | U],    Y_j=P_H(v_j),   P_j=Y_j[:,J].

Here P_H(y)=y+H c_H(y) uses the linear pivot section (159.4),
including when H has dependent columns. In particular

    sum_j Y_j=0,      Y_j=F_j+H c_j,     c_j=c_H(F_j)             (G1)

where the second identity uses a supplied packet. All have access
to the raw answers; **only** their thin normalized strips, external
coefficients c_H(v_j) for actual j and the usual shared U are
needed at the read, in addition to the global D and the new records.
For the second version also use Q_j=Y_j[I,:]. There is no full Y_j
control. To restore row j add H c_H(v_j) to Y_j. This uses individual
normalization, not normalization of the list A_j of Q159. No U0
addition is needed. The external data are computed from the answers
on both sides, not from the record chosen to represent them.

Real receives all packets and does not have a designation. The
other algorithm (Omit) knows all packets except one actual i, and
uses the prescribed answer v_i, even if arbitrary. It computes
U,H,Y_j as above. The first identity of (G1) holds even then, so
adding all *other* normalized readings gives exactly Y_i. Neither
the factors nor the vector of the absent packet are needed. This is
the joint group interface of Q164, not the smaller task in Q159
Section 2 where an issuer receives only one aggregate list.

## 2. One-strip issuer with a single coefficient change

Let E be the other W-q columns. For every supplied packet write
B_j=[V_j | Z_j]. On each tile draw one q by (W-q) table S uniformly
subject to

    V_j S=Z_j                for every supplied j.               (G2)

Use row rank of the supplied stack V. A fixed right inverse C of
the stack and independent fair R give S=R+C(Z+V R), a uniform
draw since this fixes every solution and is affine onto them.
For an actual row j and a length-K record x_j use the read

    J: P_j,
    E: P_j S + L_S(x_j),     L_S(x)=(H x)[:,E]+(H x)[:,J] S.   (G3)

Here L_S maps to all complementary strips at once. In Real take
x_j=c_j. Indeed P_j+(H c_j)[:,J]=A_j V_j and (G2) applies.
In Omit take the same records for j!=i and

    x'_i=sum_(j!=i) c_j                                         (G4)

over all other packets including extras. By (G1) the sum of the
other P_j is P_i, and the sum of the other (G3) values on E is
the correct missing complementary strip. This proves utility even
at an arbitrary supplied answer on rank success.

For comparison only use genuine trials with the full stack of
rows independent. Write X for the array of actual records, X'
for the one with (G4). At the all-packet draw S the difference
at i is the single vector b0=sum_j c_j. It satisfies

    L_S(b0)=0                                                  (G5)

by summing the genuine reads including the extras. Equivalently
H b0=sum_j F_j, whose columns on J extend by S. Let C_i be the
block of columns of a right inverse of the *full* stack indexed
by packet i. With fresh independent fair d_i by (W-q) arrays R_i
on each tile, couple

    S'=S+C_i R_i.                                              (G6)

This has exactly the Omit law conditional on the complete trials:
the kernel of the rows other than i is the direct sum of ker V
and im C_i, as follows by subtracting C_i V_i x. The change has
rank <=d_i<=d0 on each tile. Thus the exact two-edge path is

    (X,S)  ->  (X',S)  ->  (X',S').                            (G7)

The price paid for the extra common constraints is not a T-fold
replication of S. Moreover all row maps have the *same* linear
part L_S, not just the same global dictionary.

## 3. Two strips: a shared quadratic block

There is a second realization using only q by q local tables. At
each tile set V_j=B_j[:,J], W_j=A_j[I,:]. Require full row rank
of the supplied stacked V_j and full column rank of the concatenated
W_j. Draw G uniformly subject only to

    V_j G W_j=Id_(d_j)             for every supplied j.        (G8)

Use independent fair bits on the free entries in the completed
coordinates of Q227, with the supplied packets as blocks. No mixed
blocks are fixed. In the proof complete using all packets and
couple G' by refreshing just the i-th diagonal block with fair
bits. The law is exactly Omit by bijectivity. The change Delta
has rank <=d_i and satisfies both V_j Delta=0 and Delta W_j=0
for every j!=i. This is one packet block, not a T-packet list.

Let L(a)=(H a)[:,J], R(a)=(H a)[I,:], L_k=L(e_k), R_k=R(e_k)
on the tile. Use a linear record

    x=(alpha_1,...,alpha_l, a_1,...,a_l, Z),

with scalar alpha_j, length-K vectors a_j and **one** symmetric
K by K matrix Z per reading row, shared over all the packet terms.
Use both ordered entries in the following sum, with one stored
coordinate for each unordered pair. The map Phi_G from a record to
all M addresses is linear, given on each tile by

    H (sum_j a_j)
    + sum_j [alpha_j P_j G Q_j + L(a_j) G Q_j + P_j G R(a_j)]
    + sum_(k,l') Z_(k,l') L_k G R_(l').                         (G9)

In the first term restrict to this tile. The elementary record x_j
has alpha=e_j, only a_j=c_j nonzero among the vector slots, and
Z=c_j c_j^tr. Its read is Y_j since the product terms combine to

    (P_j+L(c_j)) G (Q_j+R(c_j))=A_j V_j G W_j B_j=F_j.

In Real use the actual elementary records. Omit replaces record
i by sum_(j!=i) x_j including extras. As before this gives Y_i
even at an arbitrary supplied answer. At the all-packet G,
sum_j x_j lies in ker Phi_G by (G1). Hence (G7) holds with
G,G' in place of S,S'. In particular no block of products between
different packets is required. The dimension is l(1+K)+K(K+1)/2,
not l times the whole quadratic lift. Both versions use the actual
supplied witnesses in the initial records.

## 4. A directed publication and its exact comparison point

Use B for the local table array (S or G) here, not a right factor.
Let pi_A be binary linear projection along ker A onto the coordinate
space of the first independent columns of A. Implement on a supplied
vector by subtracting kernel vectors with pivots on the nonbasis
positions. Thus A pi_A=A, and pi_A x=pi_A y exactly when Ax=Ay.
All pivot choices and orders are fixed. All elimination here is on
the explicit maps of a supplied representation.

Define two moves on pairs, preserving the entire reading:

* Global move a: keeping B, project every supplied actual record
  by pi_(L_S) in (G3), or pi_(Phi_G) in (G9). In (G3) the
  constant P_j S is not part of this projection.
* Local move b: keeping X, take the **linear part** of the
  simultaneous reading on a tile as a function of its local table.
  Call it A_(X,t); its output includes all T actual rows. Replace
  the supplied table by pi_(A_(X,t)) of itself. Do this on every
  tile. The constant parts, in particular the direct H terms, are
  untouched.

The moves are defined on the whole ambient arrays, not just on
rank-one records or solutions of (G2) or (G8). This matters after
the first move. Neither kernel basis is issued. Print only the
resulting records, resulting local tables and common fields in
fixed positions, via the reads above. Use no move label.

Write R=(X,B), D0=(X',B), O=(X',B') for the three states in
(G7). Then a(R)=a(D0) and b(O)=b(D0) literally: the first follows
from (G5) or the kernel sum in Section 3, the second from equal
readings with X' fixed. Consequently the following **different
internal schedules** have a comparison on just one input D0:

    Real: a then b,    Omit: b then a;
    b(a(R))=b(a(D0)),   a(b(O))=a(b(D0)).                     (G10)

Any common bounded continuation on pairs, including further sweeps,
can be applied to both right sides. This is allowed in the joint
group change: Real is independent of the designation and Omit has
the designated index. It is not a change to the quantifiers for a
single-list publisher. The state D0 belongs only to the proof.
No rare event has to be sampled. What needs comparison now is the
order of two explicit projections on this state. Idempotence of
each alone does not prove that the two orders give the same result.

There is also a precise test in the proof if both schedules are
a then b. Put A=L_S or Phi_G, A'=L_(S') or Phi_(G'), and let
I0,I1 be their respective retained column sets. Define

    J0={z: supp z subset I0 intersect I1,  (A+A')z=0}.

The two final pairs agree iff for each record x in X'

    A x belongs to A J0                                       (G11)

**in the two-strip version**. In the one-strip version replace
J0 in this display for row j by the affine set

    {z: supp z subset I0 intersect I1,
        (A+A')z=P_j(S+S') on all complementary strips}.

Indeed the common projected vector must belong to both coordinate
spaces and have images A x and A' x. Their difference is zero
in (G9), but is P_j(S+S') in (G3) by equality of the *full*
readings. Conversely such a representative is the unique projected
vector in each space by independence of the retained columns. If
the projected arrays agree, the local projections agree by equal
readings at this fixed array. If they differ, the last local move
does not edit them. This proof includes a drop or increase in rank,
empty bases and changing pivot sets. It requires common combinations,
not term-by-term agreement of basis columns. No step uses (G11)
to construct an absent packet.

## 5. Price, failures and comparison scope

In both cases a union bound conditional on the supplied switches
over nonzero lane combinations on all tiles gives probability at most

    2 m 2^(2d-q) <= 2 m 2^(-4n^2)

of failure of a full simultaneous rank in genuine trials (one m
suffices for Section 2). The active lanes are fair independent arrays
conditional on these switches. This covers all required sublists.
Zero widths give empty constraints and no exceptional inversions.
An endpoint checks only supplied ranks. On failure Real uses the
fixed enabled clear packet branches for the group, Omit can do so
for available actual rows and use the fixed dummy for the missing
one. All unused fields are canonically disabled. No exact missing
read is claimed in this fallback. The genuine comparison can charge
the full bad event once, without conditioning any outside input on
rank success. Real is exact also there. Use the ordinary small-size
convention before the stated asymptotic inequalities hold.

In (G3), after projection each row still uses only K coefficients,
one selected P_j strip and the single extension array m q (W-q).
The global alternative cost is at most

    poly(n) [q (M/W+K)+K].

In (G9) allow dense projected records, at total global cost at most

    poly(n) [q^2 (l M/W + l K + K^2)+K].

For each fixed pair of strip indices, the selected G bit costs m,
the P_j,Q_j and restricted U scans cost O(l m W), and the linear
parities cost O(l K). Products of two addressed D controls with
coefficients cost O(K^2). Collect the terms involving one restricted
U as that bit times a parity, and the one with two as a product.
Evaluate the sum before multiplying by the selected G bit. There
is no m K^2 term. Sum the direct coefficient vectors privately,
including the external restoration, before reading the whole H.
In (G3) the branch on J is handled separately, or combine the
direct coefficients on E and gate by the address. Only a constant
number of full U uses per group is needed in either version.
Thus the subbank cost is poly(n) g. The global bounds are both
<=poly(n) M/T since q<=T^2, W>=T^1024, l=2T and
K^2<=2^(b/3+O(1)). Even replicating the common table as row actions
fits. The Q160 clear read also fits. These are literal costs using
the parity and fixed-depth products of [bilinear bottom Section 7](
../constructive-resume/bilinear-bottom.md), with the Q164 dimensions;
the scalar budget remains 2^(h-v+o(n)). All maps for a fixed number
or poly(N) number of sweeps can be formed privately by bounded
poly(N) binary operations, without printing a dense linear operator.

**First gap.** For example, a disagreement probability <=1/(256 C)
for the final pairs of (G10) in each fixed designation, C=2^100,
would cover the desired 1/(128 C) group comparison eventually with
the rank charge. Alternatively compare the whole issued programs
directly. The comparison includes both genuine trials, D, z, all
the other packet data, common fields and outside context, integrated
on their actual joint law. It concerns a whole changed group, not
an individual marginal or one read. No such bound on the two orders
or on (G11) has been proved. A constant intermediate budget is not
itself the negligible full-word, fresh-call conclusion.
