# Shared rounding and a short issuer up to the joint carry

20 December 2026. **Keep, partial.** [Audit checkpoint](window-checkpoint.md).
[December B](../plan.md), [Q57](../window-bit.md) to
[Q56](../counter-bit.md). No new assumption. These are positive
proofs about issuing known linear readings, with the supplied
comparison data used only in the proof.

* **Proved reduction.** The window length can be log2 r+O(1)
  instead of (log2 L+log2 r)/2+O(1). The comparison law changes:
  the L offsets come from **one vector of r bounded integers**.
  At each address take a single floor of a real dot product.
* **Proved issuance.** With 2 log2 r+O(1) windows I get both
  bounds for dense tables with **separate** floors instead, and
  for the single floor on supports of size <=2. The issuer prints
  a linear sketch of the entire perturbed response and uses common
  public row controls. No per-address private table is printed.
* **Unresolved.** I cannot absorb the carry from separate floors
  to the single floor for the full list. Neither the original
  Q57 issuer nor its replacement below is proved in general.

## 1. Smaller windows by moving the dither before the floor

Use the Q57 notation N=2^n, L, p, q=2^p, D_d, r=p D_d,
beta=1/(16 C1), tau=1/16. In particular r<=L^(1/512+o(1)).
Let F be the least power of two >=128 sqrt(r)/beta. Use a power
of two m>=1024 F sqrt(r), polynomial in r with k=log2 m<p.
The least such m is O_beta(r); taking m larger also works.
For each Q56 entry A define the B windows (57.2) with this m.
Retain the public matrix U of fractional remainders:

    B_lj + U_lj = m (2^j A mod q)/q,      0<=U_lj<1.

Here j restarts within each block. In products concatenate all
blocks. The entries of U are dyadic with denominator q/m, and
are fixed functions of B since all leading bits are available.
Write T_F for the symmetric law proportional to (F-|i|)_+^2 on
integers. Use the Q57 utility experiment unchanged, and the
following **replacement** comparison at this m:

    x,x' independent fair r-bit vectors, s iid T_F of length r,
    all independent of B;    Y = B(x-x') + floor(U s) mod m.       (W1)

Give B,Y,x,x',s to the comparison. The call itself gets only
B,Y, its own binary key and mode. Require the Q57 full publication
gap <=beta/2 at the same nonuniform sizes. As in Q57 I allow
the public-row schedule of the Q55 audit. In particular there
is no access to the actual rounding tape of the parent.

**Public generation for Q56.** Once per public instance draw a
fresh vector t iid T_F, and set

    Y = floor(m y/q + U t) mod m.                                 (W2)

Only B,Y and their public preprocessing are needed by the reader.
This operation is shared over the private uses. Conditional on
B,t, a uniform y yields independent uniform Y: translate each
y entry by q/m to cycle through all m cells. With x the binary
digits of u, the error in turns against the Q56 phase at l is
at most

    (r+1+|(U t)_l|)/m.

Its expectation is <=(r+1+F sqrt(r))/m by centering and
independence of t. Thus 2 pi times the expected error is
<1/16 eventually. No simultaneous bound on all coordinates of
U t is needed. A Q57 utility of 1/8 gives (56.1).

**Entire comparison.** Let delta=x-x' for the supplied bit
expansions of u and u-theta. The public field (W2) now equals

    B delta + floor(U (t+delta) + m e/q) mod m                    (W3)

exactly, including negative differences and modular wrap. Pass
from t+delta to s iid T_F while setting t=s-delta. By the
square-root translation estimate of Q57 the whole change costs
<=sqrt(3r)/F<beta/64 on each side, since ||delta||^2<=r.
There is **no factor L** in this translation. If t is retained
in the proof context use a signed field allowing [-F-1,F+1].

It remains to drop m e/q *inside* the floor; using arbitrary
coordinate rounding without a tie estimate here would not suffice.
With probability >=1-(3/4)^D_d some s entry at position zero
in its block is odd: the difference of the two parity masses
of T_F is at most the variation under one shift, <=sqrt(3)/F.
Fix such s. In the corresponding block, sum_j 2^j s_j is odd.
Modulo one the contribution to (U s)_l is this odd multiplier
times A/(q/m). Thus the fractional part is uniform on the
q/m-point grid, even given all the other blocks. This is an
average over the actual public A, not a conditional claim at
a chosen B. A union bound for any change of floor costs at most

    (3/4)^D_d + L (m H_d/q + 2 m/q) = negl(N).

Indeed H_d/q<=2^(-n^2/2), and m,L<=2^O(n). This includes an
exact integer followed by a negative perturbation.

Given a (W1) comparison record, use the leading bits of B for
A, assemble u,u' and theta=u-u' modulo q, sample e independently,
and set y=A theta+e and t=s-delta. Use the supplied B,Y for
all other private calls and their banks. These are exactly the
replaced records. The two sides of the comparison have identical
context procedures without the issuance sign. The total price in
gap is at most beta/2+2 sqrt(3r)/F+negl(N)<beta. The ideal
coefficient draw can be approximated with n^2 bits per coordinate
as in Q57, at cost <=2r F 2^(-n^2) in total. Keep the integer
fields, not the sampling tape. Precomputing U and the sums is
bounded poly(N), including the dyadic precision and every tape.
The rest of the Q56 handoff is unchanged.

## 2. Short release for a representable perturbation

Use Z/m and the Q57 **ordinary** law for x,a,B,Y. For the
comparison suppose Y=B delta+z and there is a public L by d0
matrix P of signed integers, computable from B and fixed
parameters only, such that in the proof there is an integer
vector h with

    z=P h mod m,         ||h||_2<=R,       max_l ||P_l||_2<=J.     (W4)

Only use this for explicitly given identities on the supplied
offsets, not an algorithm for finding h. Choose the least power
of two G>=128 max(1,R)/beta and m>=1024 G max(1,J). Require
R,J<=poly(r), bounded poly(N) preprocessing and
r+1+d0<=L^(3/512+o(1)). The window parameters and matrix may
be chosen together subject to these inequalities.

**Issuance.** Draw fresh independent T_G coefficients v per
call. Form the actual table

    T=B x+aY+P v mod m.

Issue only a public linear sketch of T as described next.
Read its high bit. With error in turns at most |P_l v|/m
the absolute change of sine is at most 2 pi |P_l v|/m. The
mean is <=2 pi G J/m by the same variance bound as before.
Using the sign of the sine of T therefore gives correlation
at least the mean absolute sine of the original phase minus
4 pi G J/m, since |sin| is also Lipschitz. This is >1/8 by
the checkpoint estimate. In particular no accuracy assumption
on the distribution of a threshold crossing is necessary.

In the comparison couple the second mask to v-h. This keeps
the **entire** T fixed, not just its rounded bit. The discrepancy
is at most sqrt(3) R/G<beta/2 even conditional on all supplied
operands, by the product square-root bound. Dyadic generation
costs an additional negligible term on either side. The
construction needs neither h nor the opposite key. Its only
private output data are functions of T.

**Printing.** Put d1=r+1+d0. Precompute public row operations
on [B | Y | P] reducing all rows after the first d1 to zero.
One explicit procedure over this ring is to move an entry of
smallest 2-adic valuation to the corner by row and column swaps,
scale its odd part out by a unit and add multiples of its row
to clear its column below. This works since it divides every
entry of the remaining submatrix. Continue on the trailing
rectangle, stopping on zero. Keep the row operator U0, with
public fixed ties. Column permutations do not affect zero rows.
For any T above, U0 T thus vanishes past d1. Print its first
d1 entries as the private constants. Use the first d1 columns
of U0^(-1) as public controls at the addressed row, and take
the high bit of the resulting dot product modulo m. These
are row operations for evaluating a supplied table; no private
coefficient decomposition or comparison offset is computed.

This is one fixed schedule of whole-product instructions, using
the [Q10 Section 6](../point-slot.md) carry-save bound. Its
price including copies is poly(n) (d1+2)^128 <=L^(3/4+o(1)).
The public controls at each instruction are fixed by their
position and shared once for all private uses as in the
[Q55 audit](counters.md). The precomputed tables, including the
operator if retained, are deterministic functions of the public
data, and the issuer's coins and operating intermediates are
not printed. Both A5 choices at every position are therefore
included in the comparison. Pad uniformly; finite small cases
use the previous finite convention.

## 3. Actual programs and the remaining carry

The following applications specify P and the numerical caps
without access to private comparison data. All m choices are
powers of two and eventually below q, so changing k simply
changes the public window rule.

**Dense, one floor per group.** Partition the r positions
publicly into groups A of size at most four. Retain the exact
window table and ordinary law. Use the comparison offset

    z_l = sum_A floor(sum_(j in A) U_lj s_j).                     (W5)

For each group and each tuple b in (-F,F)^A of integers, take
one public column of P with entries floor(sum_(j in A) U_lj b_j).
Thus d0<=r(2F)^4=O_beta(r^3). For (W4) put one unit at the
given tuple s|A per group. Use R=ceil(sqrt(r)) and
J=ceil(4F sqrt(d0)). Then G=O_beta(sqrt(r)), J=O_beta(r^2);
the least m meeting both sections' inequalities is
O_beta(r^(5/2)). Section 2 gives the full program with both
bounds at this comparison. With singletons alone d0=O_beta(r^(3/2))
and m=O_beta(r^(7/4)) suffice.

**One floor, sparse fractional support.** On an address with
at most two nonzero U entries use the support A at that
address. Allocate one block of columns as above for each
possible nonempty support of size at most two, multiplying by
its public support indicator. Set all these entries to zero
on denser addresses. Now d0<= (r+r^2)(2F)^2=O_beta(r^3),
R=r+1, J=4 F^2 suffice, since just one block is active in a row.
The offset identity is exact on all these sparse addresses,
including on an empty support. If every row has this form the
same argument gives (W1) at m=O_beta(r^2), subject to the
ordinary mean absolute sine used in Section 2. That utility
calculation only needs the fair mode and uniform ordinary Y:
the a=1 half alone gives mean absolute sine >=1/4, enough
with the stated slack. This sparse case is a separate restricted
family, **not** an estimate of sparsity for the Q56 lifts.

**Dense, no floor.** For another check use the finer grid
(m/q) Z modulo m, and let Y=B delta+U s on this grid rather
than (W1). Use U itself as P, R=ceil(F sqrt(r)), J=ceil(sqrt(r)).
Multiply all public entries and the response by q/m for the
row operations and the reader, performing them modulo q. The
same masks and proof give m=O_beta(r^(3/2)), using uniform
ordinary Y on the finer grid. This version does not absorb
Q56's independent e. It isolates the role of the single floor
in the sufficient reduction.

**Gap.** For (W1) rather than (W5) the extra integer vector
needed at the same m is

    C_l = floor(sum_A frac(sum_(j in A) U_lj s_j)).

It lies between 0 and the number of groups minus one. Its
magnitude alone does not give the coupling in Section 2. For
example two group contributions 3/4 each give C_l=1 even
when both separate floors vanish. A one-unit discrepancy
cannot be discarded in a proof comparing the complete lists
of constants and labels. A public small-column representation
of C with the size and norm budgets of (W4) could be appended
to the four-position construction. I do not have such a
representation, or another full proof for (W1). The direct
issuers above do not establish the needed Q57 or Q56 result.
