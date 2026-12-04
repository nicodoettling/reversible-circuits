# Decision-scope checkpoint

Status: conceptual audit; no security experiment or new literature search.

The natural local-move decision problem compares complete descriptions drawn
from `K^T(C_0)` and `K^T(C_1)`, for equal-length equivalent public seeds. This
directly concerns erasing the seed's description through rewrites; the noisy
public-encoder assumption instead concerns noisy codewords and does not imply
this property.

The quantifiers are decisive. Universal equivalent seeds require reachable
common classes and exclude all efficiently visible preserved invariants. Pure
Hurwitz moves fail immediately because their generated support subgroup is
preserved. Slow mixing alone neither implies nor supports computational hiding.
Uniform fast mixing proves statistical hiding only in the same model and at
the stated running time.

The already-audited SCP attack concerns independently conditioned semantic
halves, not the law of the whole-word rewrite chain. A new decision statement
must not use the refuted split-to-global implication as its justification.

One elementary new boundary check: with updates touching at most `b` gate
positions, seeds `a^m` and `b^m` for distinct involutions and even `m` remain
perfectly distinguishable by gate counts whenever `b T < m/2` (rename the
window bound in the final statement to avoid overloading the gate name).
