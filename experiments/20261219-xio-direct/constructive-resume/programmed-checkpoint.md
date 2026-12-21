# Two programmed tags: checkpoint

Role 2, 21 December 2026 on 146675c with the direct drafts.
[Q167](../direct-cross.md), [Q166](../cross-masks.md),
[proof note](programmed-cross.md). Partial, not B.

* Replace the scalar map by its bit columns before issuing
  Q166. Lift the coefficients only *after* taking the powers
  of two modulo q. The high carry of a difference is now at
  most the new width plus one. The loss is only poly(n).
* Plant one ordinary response in V at Z, and a second independent
  one in the binary auxiliary rows of R at S=Z/q. The latter
  uses the high part of row 1 as a known translation. This
  produces hidden columns l,t with V l = delta + eta and
  t^tr R = r - q xi, where delta is the wanted shift and
  S t = S unit_1. The input columns and fresh errors are
  needed jointly only in a subsequent direct sampling step.
* Translating the uniform A by their outer product implements
  the two large parts. Only the crossed terms in eta and
  r-q xi remain. Their *read* cancels the eta part exactly.
  The two ordinary tags alone do not provide a comparison of
  these residual fields. A new comparison is not assumed.

**Final update.** Sections 4-5 of the proof note reduce the
two mixed translations to short digit windows. The alternative
(12) eliminates the right program with no price increase.
Only the right product is changed, by two outer products at
modulus 2^(6 n ceil(log2(log2(n+4)))); the same uniform matrix
still occurs in both fields. Section 6 separately handles
the literal original widths via a lower-modulus ordinary
plant. Neither remaining comparison is proved.
