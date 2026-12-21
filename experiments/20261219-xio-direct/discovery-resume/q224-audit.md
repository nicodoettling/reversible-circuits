# Thin-strip interpolation: forward review

21 December 2026 on 146675c with direct drafts.
[Q224](../strip-interpolation.md), [Q159](../balanced-quotient.md),
[Q160](../fair-tiles.md), [prices](../constructive-resume/bilinear-bottom.md).
**No blocking error found in the supplied-factor identities,
the fair rank event, or the option count.** This reviews
the algebra and literal prices only, not any premise. No
computation of unprovided trial witnesses is needed.

Let c be the indicated supplied pivot coefficient vector.
On the strips the two factors L,R specialize to A B[:,J]
and A[I,:] B. Equation (224.3) therefore suffices by
associativity, including the empty-rank convention. For
the simultaneous equation take a right inverse of the
stacked B[:,J] and multiply by a left inverse of the
concatenated A[I,:]. The result has shape q by q and
the two off-diagonal blocks of (224.4) are zero. Conditional
on the switches only the active lanes are retained; all
their factor entries across the two lists are independent
fair bits. A fixed nonzero combination vanishes at q
independent positions with probability 2^(-q). Taking
both ranks, all combinations and all m tiles gives
<=2m 2^(2d-q). No conditioning on Y or on the visible
strips is required. This is a joint proof event only.

For literal linearity in u use u_00 for the constant
coordinate (also in the P G Q term), u_0j in the direct
H c term and for linear cross terms, and u_ij or u_ji
in the bilinear expansion as ordered. Either identify
u_jj with u_0j in the formal definition, or keep those
positions separate throughout and instantiate both
consistently at supplied lifts. Holding u_00=1 makes the
read affine rather than homogeneous on the remaining
coordinates. The actual three edits give precisely Y,
and the end kernel description is correct by projecting
from im R to the quotient by ker L.

The option estimate uses that D is global. At fixed j,i,
a term with two D entries costs O(K^2) controls at the
selected strip addresses, with one supplied row coefficient
per product. With one of P,Q or a strip of U, first take
the parity over the D columns and multiply by the selected
strip bit. With two such strips take their product directly.
There are constantly many such groups because U contributes
only one column of H. The outer G entry costs m alternatives
once per j,i, not per D product. The direct full-address
U column is used once apart from constant program copies.
The fixed-depth A5 scans in the cited price model therefore
give poly(n) q^2 (M/W+K^2) global and poly(n) g subbank
alternatives. In particular q<=T^2, W>=T^1024 and
K^2<=2^(b/3+O(1)) leave slack in M/T uniformly over h.
Here the D controls are restricted to the common physical
address representatives, not new private dense controls.

The constant-gap telescope pays at most 3/(512 C) plus
the exceptional rank probability in the full joint law.
The separate honest correction and dummy accounting is
necessary. This step does not supply the missing issuer.
