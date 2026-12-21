# Pointwise grid checkpoint

21 December 2026 on 146675c with direct drafts.
[Grid](grid-headers.md), [marginal version](marginal-grid.md).
New attempt with **no** local interpolation matrix.

On the T by T grid let X_a,Y_b denote the supplied adjusted
product sums (not the whole answer sums). For an adjusted
product entry P_ab put C_ab=P_ab+X_a Y_b with **entrywise**
multiplication. Under the change at (i,j), let v=e_i,w=e_j
and U0=E u be the shared product translation of (G1), not
the Q228 extras control. Then

    C'_ab + C_ab = U0 (v_a Y_b + w_b X_a).

The diagonal terms cancel by U0^2=U0. Thus the entire change
is a row plus a column of products with a single multiplier,
including on the overlap. C has short ordinary rank on every
tile, and the right side is in the span of E times the common
single-axis controls and the degree-two E products. Moreover
the changes in the quadratic header forms generating this
span are synchronized over the grid. A fixed linear projection
can pay them exactly. Its *value* need not retain the short
rank of C. The next question is how to fit that value or
preserve more of the supplied coordinates in the transport.
