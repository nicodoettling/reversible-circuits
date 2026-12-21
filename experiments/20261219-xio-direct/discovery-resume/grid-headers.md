# A quadratic grid for the entire uniform-header group

21 December 2026 on 146675c with direct drafts.
[Checkpoint](grid-headers-checkpoint.md), [Q230](../uniform-headers.md),
[group pivots](group-pivots.md). **Unconditional forward construction
in the fair case; one comparison left.** This is a joint alternative
at the Q228 group, not permission for its individual encoders to see
the other messages. No missing packet is needed by either algorithm.

Use the [contract](../plan.md): positive NOT/CNOT/Toffoli with
distinct wires, rightmost gate first, N=2^n, every fixed polynomial
source bound, bounded poly(N) generation, exact same permutation on
every tape on n wires, length Theta(N^(1-eps)) at constant eps>0.
Compare all gates given both equivalent spellings including unequal
lengths at nonuniform poly(N) size and poly(N) fresh calls with gap
negligible in N. The constant budgets here refer to the intermediate
step only. Use binary arithmetic.

## 1. What a joint issuer can use

Use the fair Q230 experiment with q=K+1, B=m' W^2 addresses on R,
l=T^2 actual rows in a T by T grid. Here n/4<=h<=n-3,
b=ceil(h/2), K=2^(1+2 floor(b/8)), W=2^floor(b/64),
T=2^floor(b/65536), M=2^(b+o(n)), d=l(R2+2n^2)<=T^3
eventually. The test retains **all** the data of (230.1).
Take T>=2. Call the actual packet products P_j, j=(a,b') a
grid position. In formulas below b' is written b as a grid index.
Let D0 be the product sum of the first l-1 extras, and P_* that
of all l extras. The aggregate product of all packets is

    W0=P_*+sum_j P_j = E u,             u=h_0+h_1.             (G1)

Do not pass u,W0 to either issuer. Real has the l first lists,
with their l headers and no designation. Omit at i has the
second list there and the same l-1 companions with their headers.
Thus each has D0 (there is a companion), and Omit has P_*.
Real need not have the last extra. Neither uses the unavailable
header or packet. Write Y_j for the desired **adjusted** table,
the selected y_j of Q230 plus D0. For the input in use write

    Y_j=E h_j+Z_j.

Here h_j denotes the active header at position j. In Real Z_j=P_j.
In Omit the same holds except

    Z_i=P_*+sum_(j!=i) P_j.

This is computed by adding D0 to the available list product.
The Y's are jointly identical in the comparison. The proof-only
form of the change is h_i -> h_i+u, Z_i -> Z_i+W0.

For the joint application, draw and restore the reserve as in
Q230. After giving the procedure the l **active** messages, issue
the whole group once. In Omit the active list at i and the other
l-1 lists are still available without the designated packet, even
with an arbitrary supplied answer in making U. The proof of
(230.7) and the reserve completion use the one whole-group output,
not any separation of its coins. All other groups can still be
generated on the completed dictionary. Restore D0 (its ordinary
factor scan is common), the reserve correction, then the original
Q228 extra-pool adjustment. Charge the comparison on the **whole
joint procedure**, including any visible branches, corrections
and outside context. This argument would not justify substituting
correlated outputs in a bound proved only for independent calls.

## 2. Two header changes and three products

Write X_a=sum_b Z_ab, Yb_b=sum_a Z_ab for the product sums.
The corresponding sums of the Y_j are common. Their thin strips
and the 2T aggregate headers therefore suffice to evaluate thin
strips of X_a,Yb_b. At a switch of (a0,b0) only the row header
a0 and column header b0 change, both by u. Their total row sum
equals their total column sum, so one is redundant. Under the
iid version before the frame check the remaining 2T-1 sums are
iid fair: the only relation on row and column indicators on a
full grid is that their two totals agree. The construction does
not require resampling them given E.

On each tile take the active lanes of each supplied packet
P_t=A_t B_t; the star is a single concatenated packet. Write
r_at,c_bt for the permanent row and column labels of t
(one-hot for an actual packet, all zero for the star).
On the masked input interface just drop each lane with a
zero supplied left column, irrespective of how it arose.
This keeps the product on every tape. The proof rank event
below is for all switch-active lanes *before* this deletion:
on that event no such lane has a zero left column. Thus no
switch bits or disabled factors need be passed to the issuer.
Use thin indices I,J of length p=2d+4n^2, the first p positions
on each axis; put V_t=B_t[:,J], U_t=A_t[I,:]. With V stacked
and U concatenated over the supplied packets, take tables

    V G U=Id,       V_t R_b=c_bt B_t,      L_a U_t=r_at A_t.   (G2)

G is p by p, R_b is p by W, L_a is W by p. For the ordinary
legal trials use all actual packets in Real, all except i plus
the star in Omit. Independently sample each table uniformly
subject to its displayed equations by linear elimination.
Full row and column rank of the supplied stacks suffice.
Widths zero impose no equation.

Simultaneously for **all** grid positions compute

    Zhat_ab = X_a[:,J] G Yb_b[I,:]
            + X_a[:,J] R_b + L_a Yb_b[I,:].                  (G3)

To prove the formula, let x_a,y_b be the incidence coefficients
of a particular packet t in the row and column sums. The first
product contributes x_a y_b P_t with no mixed terms by (G2).
The other two contribute c_bt x_a P_t and r_at y_b P_t.
In Real (x,y)=(r,c). In Omit, for every retained packet,
(x,y)=(r+e_a0,c+e_b0). Exactly

    (r_a+v_a)(c_b+w_b)+c_b(r_a+v_a)+r_a(c_b+w_b)
        = r_a c_b+v_a w_b.                                   (G4)

Hence (G3) produces all P_j before the switch and adds each
retained packet precisely at (a0,b0) after it. In the description
with all packets available the omitted packet has zero incidence
everywhere after the switch; the star has zero incidence before.
This proves (G3) on each side including the exceptional row.
The permanent labels on the two linear maps are important:
a row-sum times column-sum alone would retain two mixed terms.

## 3. One simultaneous middle, also off the grid

For the proof only include **all** actual packets and the star
in (G2). Conditional on the switches the retained left and right
arrays are fair independent. The chance of a deficient stack
anywhere is at most 2m' 2^(2d-p), by summing over nonzero
combinations of at most 2d lanes on each side. On success
complete V,U to invertible matrices V+,U+ by any fixed rule.
In coordinates V+ G U+, V+ R_b, L_a U+, each equation fixes a
rectangle; all other entries are independent fair. Denote the
joint all-packet draw by Zeta. The two endpoint laws follow
by refreshing just the entries of the imposed rectangles
which cease to be required on deleting the star or i. This
gives the correct conditional marginals even given both tapes:
each endpoint is uniform on the original solution spaces.
G refreshes may involve a block row **and** a block column
because (G2) uses the cross zeros. Each G change has rank
at most twice the deleted width, and each R_b or L_a change
at most that width. The proof does not give the completion
or the opposite constraints to an actual call.

At Zeta, replace the aggregate row headers by arbitrary shifts
v_a u and the column headers by w_b u, with v,w arbitrary
binary T-vectors. The common aggregate strips are kept fixed.
By (G1) every packet coefficient changes by v_a or w_b.
Consequently (G4) gives the **whole table identity**

    Zhat_ab(v,w) = P_ab + v_a w_b W0.                         (G5)

This calculation works even without agreement of the two totals:
one need not realize the new headers by any physical assignment.
After quotienting by im E it is constant on this entire box.
In particular one may shift either bank alone there at zero
cost to the unnormalized product, and both banks together
produce just the outer product of flags times one table.

## 4. A single projected publication

Let P_E be the fixed binary projection killing im E by pivot
interpolation, J_E the corresponding section as in Q159. Let
z hold 1, all aggregate header entries and all products between
a row entry and a column entry. For fixed local tables Q=(G,R,L)
expand (G3) linearly in z, using the common Y strips as constants
multiplied by the 1 coordinate as needed. Call the map F_Q;
its output covers **all** l rows. There are (1+Tq)^2 coordinates,
and no degree four. At fixed z it is linear in Q. Set

    A_Q=P_E F_Q,         z'=pi_(A_Q) z,                        (G6)

applying P_E to each row separately. Here pi is elimination of
kernel dependencies on the supplied record, onto first independent
columns. At fixed z' project Q in turn by the same rule for
Q -> P_E F_Q(z'), obtaining Q'. Issue the resulting arrays
and the individual coefficients

    b_j=J_E(Y_j+F_(Q')(z')_j).

Both projections preserve the normalized reading. Hence the
argument of J_E is in im E, and the final F_(Q')(z')_j+E b_j
is exactly Y_j. Neither original individual headers nor the
aggregate headers before projection are printed. On the common
Zeta draw (G5) makes **all** the first projections identical,
even for the formal shifts. The other fields are then literally
identical. On either fixed set of aggregate records, starting
instead with the local projection would pay the corresponding
end edit exactly. These two orders are not known to commute.

The remaining comparison for the displayed order can be stated
just on the first projected records at each end. In the coupling,
if z' is unchanged when refreshing the deleted blocks, the second
projections agree by equality of the normalized readings, and
the restorations agree too. Thus disagreement <=1/(2048 C) on
each end, C=2^100, would more than suffice for Q230 eventually.
This is only a sufficient bound, not an assertion of agreement.
The rank failure can be charged once on the joint law. Use the
clear active packet branches on a supplied rank failure and
the usual outer dummy at an unavailable designation. Correctness
in Real is exact on all tapes. No utility for an arbitrary
omitted call on failure is needed.

## 5. Physical price

Treat Q',z' as dense, not as interpolators or rank-one tensors.
For each fixed pair of strip indices, expand the product term
as in Q224 Section 4 with the appropriate block of q^2 coefficients
of z'. The two addressed E rows are taken at strip positions.
By (230.3) their D terms are global controls at fixed positions;
use the common group matrix J there privately to change the
coefficient block to D,U coordinates before issuance. Terms
with one U strip or one common answer strip take a selected
bit times one header parity; terms with two take the product
of two scans. Multiply by the selected G bit after summation.
The R,L terms cost one such linear expansion per index. Thin
U and answer strips cost M/W per index in global choices.
The restoration E b_j uses just one full group U up to fixed
program factors; no separate Y_j table is a control.

Even allowing a factor l for copies of the entire grid's
coefficients, a bound on global alternatives is

    poly(n) [l p^2 (M/W+q^2) + K + M/T] <= poly(n) M/T.

Indeed p<=T^4 eventually, l=T^2, W>=T^1024 and
q^2<=2^(b/2+O(1)). The array of lifted coordinates and
the local tables themselves also fit this bound. Parities
and a fixed number of binary product layers use the original
Q228 literal implementation. The group bill is poly(n) even
without using all T available controls. The reserve, clear
and correction prices remain those of Q230. Dense generation
and kernel projections use bounded poly(N) binary work, not
extra printed operators. Scalar length stays within
2^(h-floor(b/65536)+o(n)) at the stated conditional interface.

**First gap.** The construction reduces the header part to
two banks of T sums, a single projected quadratic record and
one simultaneous comparison, with only two aggregate changes
for any one row. The end refreshes can still alter the kernel
in (G6). I have not bounded their effect on the publication.
[The marginal version](marginal-grid.md) removes both one-sided
filters by charging common answer sums to the group instead.
