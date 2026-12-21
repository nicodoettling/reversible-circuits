# Q159 audit: a balanced comparison given both full inputs

Role 2, 21 December 2026 on 146675c with shared drafts.
[Q159](../balanced-quotient.md) Sections 1-4,
[absorbed bottom](absorbed-bottom.md), [bilinear transfer](
bilinear-bottom.md), [plan](../plan.md). **Keep as a conditional
reduction. No blocking transfer error found.** This is an author
check on the absorption and a peer check on Q159. The issuer
bound itself is open. No construction here uses a private quantity
inferred from a response. See also the independent [uniform pulse
version](uniform-pulses.md) and [Q160 transfer](rank-transfer.md).

## The experiment that is actually needed

For the absorbed case put k_b=2^(2 floor(b/8)), delta=k_b^(-1/2),
T=2^floor(b/65536), W=2^floor(b/64), M=EL=2^(b+o(n)),
I=2^floor(h/2) at n/4<=h<=n-3, r=T^3, g=T^2, C=2^100,
R=(14+K-1+2(m0-1))n with the K,m0 of bilinear bottom.
Each aggregated X contains independent binary tile factors of
width T R and a length-M error tape of independent rate
q=(1-(1-2 delta)^(2T))/2. Its table F(X) is the tile product
plus that tape. The uncapped comparison has two independent
X's, an independent uniform M by 2k_b matrix D and independent
uniform 2k_b-bit z. Set U=F(X0)+F(X1)+Dz, H=[D|U]. The
literal laws to compare are

    (D,U,z,X0,X1, Kpub(D,U,X0)),
    (D,U,z,X0,X1, Kpub(D,U,X1)).

Kpub is the same positive bounded procedure with fresh coins.
It sees no z, no side bit, no second private input. It must
read the fixed P_H(F(X)) from Q159, with the stated approximation
allowance. This is a task, not a black-box premise. In particular
one cannot discard the first five fields using exchangeability.
For the first version of Q159 retain the extra large-grid factors
of width T R1 and use k instead of k_b. All list arguments below
apply to both versions.

## Audit

1. **Marginals and lists.** Fix the designated physical row i.
   Each vertex has the requisite iid packets conditional on its
   own two matrices. In (D2) the translated outgoing column is
   uniform even conditional on both translation shares, thanks
   to its independent sampled column. The incoming column is on
   a different edge. In two nonadjacent batches the four columns
   are again on different edges. The matrix completion for A
   and B leaves at least one free edge in each color. Thus the
   Q159 use of one iid D (two independent halves) averages over
   the right law. Matrices on the whole cycle are not jointly
   iid. The proof does not need a comparison conditional on them.
2. **Balanced partition.** In one group both lists have T packets
   on that common D. For fixed i their union comprises each of
   the T actual and T extra packets once. V(A_i)+V(B_i)=U and
   V(A_i)=V_i+U0 exactly. For j different from i the real program
   at j uses A_j, which omits i. Shared controls and restoration
   involving i can all be made using its supplied V_i. Reusing the
   extras in A_j is allowed; Kpub coins must be independent across
   calls in this reduction. Sim never needs i's private packet.
3. **Restoration.** The linear section in Q159 has H c_H(w)=w
   on im H: interpolation on independent rows is unique in that
   column span. Thus P_H(v)=v+H c_H(v) kills im H, with no
   full-rank event. Both clean normalized readings are exactly
   P_H(V_i+U0). The additional term is H c_H(V_i+U0)+U0,
   the same public linear operation on the same supplied table on
   both sides. No conversion bit chosen according to the supplied
   list is needed. This is just the identity for the public linear
   map; it gives no private tape to the issuer. A read error stays
   at the same address. This is important: applying a dense
   projection *after* an approximate read would not in general
   preserve that error budget.
4. **Full input completion.** Concatenation of factors can be
   undone by the fixed list order. All but one of the 2T private
   vector pairs are independent uniform given their supplied total
   z; complete the last by XOR. At each address in either list,
   conditional on the explicit aggregate error bit, Q159's two
   weights for the first of l remaining independent Bernoulli
   coins are (1-delta) p_(l-1)(b') and delta p_(l-1)(b'+1).
   Their sum is p_l(b') by total probability. This completion
   uses explicit private coin data in the proof and no information
   extracted from any response. With per-draw variation <=2^(-n^2)
   the stated 4TM 2^(-n^2) TV allowance suffices for the error
   bits. If retaining original uniform integers too, use an extra
   ceil(log2(1/delta)) bits of precision when sampling uniformly
   on the nontrivial interval by rounded scaling, and allow an
   additional 4TM 2^(-n^2), or just use the Bernoulli bits as the
   input tapes. Either is negligible. No sampled packet in the
   indicated group needs to be held fixed outside this completion.
   Other groups and subbanks are generated on D inside the test.
5. **Error accounting.** Uncap the 4T original error strings of
   the two lists together on each branch. The chance a cap matters
   is at most ccap=4T (M/W^2)(3 W^2 delta/(n+1))^(n+1) per
   branch, negligible even including the other programs using
   their data. Compare on the uncapped law, changing just the
   designated clear-on-overflow to dummy-on-overflow for the
   comparison. Pay its Real overflow once. One valid Boolean bound
   is 1/(128 C)+1/(512 C)+2 ccap+O(TM 2^(-n^2)) <1/(16 C)
   eventually. All checks, repair entries and disabled slots are
   common postprocessing given both inputs and the completed data.
   Real is exact with its actual fallback, so p=0 afterwards.
   The comparison is for each fixed i. There is no T, g or I/r
   multiplier on the Kpub gap. Inconsistent target values only
   require bounded parsing and a total Sim.
6. **Stopped and completed uses.** The previous completion at
   the balanced interface regenerates an entire designated batch,
   including the private port tapes given to the test. At a
   nonneighbor stop the two batches in (D1)-(D3) are independent
   challenges; the remaining cycle is completed from their actual
   input data. Conversely at a completed term only one internal
   edge of an exposed adjacent pair can show both ends. Its one
   color translation share is uniform independently of the parent.
   Unexposed target ports reach the algorithms only in their
   *values*, even in forming U, computing companions, verifying
   and repairing. Thus the ordinary switches are still legitimate.
   It would not be enough to prove a comparison with private
   inputs withheld from the test, nor an approximation assertion
   just for a random address of an issued program.

## Prices and caveats

For the absorbed case Q=2R M/W. T R=o(W), W^2 delta=o(1)
exponentially, 2k_b=o(M/T), and the clear cap bill is
poly(n) n M/W^2. The matrices are global across I in this
invocation; the two M-bit controls U0,U cost two per group.
A group price means **common** controls, not poly(n) freshly
drawn M-bit tables for each i. With the prescribed issuer menus
the total scalar cost remains

    2^o(n)[(I+J) M/T+(I/r)(r+J)g] <= 2^(h-floor(b/65536)+o(n)).

At most M/T interval vectors of the form U restricted to
disjoint binary intervals also fit: combine their membership
flags weighted by the row bits before a single AND with U.
Zero intervals, dependent columns, U=0 and empty T-1 dummy
lists cause no linear-section failure. An arbitrary private
control at every interval would not be covered. Keep the
external section as in item 3 even with an enlarged quotient.

No change to the whole-word dependencies, public label accounting,
verification, finite conventions, or conditional xi=1/(4*65536),
eps=xi/[144(8+xi)] of bilinear bottom Section 7. These transfers
do not establish the literal comparison. **First gap:** an
actual Kpub satisfying both bounds on the displayed joint law,
or on a proved sufficient replacement. Neither equality of
cosets nor the symmetry of the two iid inputs gives that claim.
