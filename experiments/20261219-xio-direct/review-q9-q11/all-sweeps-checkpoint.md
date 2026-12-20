# One cut, not a trajectory

20 December 2026. Independent checkpoint, [December B](../plan.md).
Only known graph rows, exact same-wire positive synthesis. No experiments.

For an affine-hidden single quadratic sweep let U and V be the
true spans of the updated output prefix and the unupdated input
suffix at one cut. The mixed labels (U,V) are a bijection. It is
enough to bracket U and V in two computable **different** spaces:
one retaining all x, the other all y. No adjacent sequence of
approximately correct frames is necessary. A triangular membership
test can be obtained by limiting the allowable output masks in
[Q123](../omit-coordinates.md) to a cap and iterating to stability.
Full caps strictly below n by a linear margin are affordable by
[the row construction](../binary-route/row-route.md).

The next step is to permit misses as well as surplus. If the
intersection of a cap with the true prefix misses g dimensions,
put a basis of that intersection in last-pivot order in true
coordinates. Only g nonpivot signals have to be eliminated. This
suggests using degree g+2 in the restricted closure and g+1 at
the single interface. I will check both the degree and the fiber
count, and give concrete ways of proposing caps. The independent
cut argument does not yet supply appropriate caps universally.
