# Checkpoint: two live factors in the outer switch

Role 2, 21 December 2026 on 146675c with shared drafts.
[Plan](../plan.md), [tracks Section 5](tracks.md),
[proof note](live-factors.md). Partial, not a comparison for B.

Write the two small additive masks as alpha and beta. Put
L=V A+alpha, R=B Z+beta where V and Z are binary tags on
the row and right-address axes. For an extra uniform matrix
Theta publish the cross field C=V Theta+alpha B+eta.
Use K=P Y^tr-A R+Theta Z+N at the addressed position.
Subtract L R and add C Z after subtracting V K, so only
-alpha beta + eta Z enters beyond the old errors. On writing
Psi=Theta-A B one has exactly C=V Psi+L B+eta and
K=P Y^tr-A beta+Psi Z+N. The product dimensions in those
formulas are addressed by tile and rank; K sums the terms
before publication.

The alternate form permits one ordinary shift with an
aligned beta. It never requires the hidden multiplier
separately in the cross field. The next issue is making
the alignment in a comparison available from a genuinely
inactive sampler. A right shift has a crossed coefficient
involving alpha, and one must count modular carries if the
residual equality is only modulo the inner modulus. Trying
to cover just the actual propagated noise at a selected
address would miss both issues.

**Update.** [The completed live calculation](live-factors.md)
handles the wrap by the two scales alpha0 and S Lambda.
Its exact middle transfer and ordinary inactive change
still differ by (11) there. [The Q166 review and alternative](
cross-forward.md) check the independent two scales on R,
the use of D0, and a forward simulation including both
products. With a wider outer noise this gives a sufficient
one-column problem and a complete joint change at full
price. The compact unrestricted proof remains open.
