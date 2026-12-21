# Prefix routes and split prediction checkpoint

21 December 2026 on 146675c with direct drafts.
[Q194](../prefix-routes.md), [Q195](../split-prediction.md),
[Q110](../sorted-mixture.md), [Q185 check](q185-audit.md).
Comparison B construction only, no claim of unrestricted supply.

The original isolation proof can overcount early equal-label
collisions using the label load alone. In the later forward
half the real scan inverts a permutation on each completed
post-prefix address. Dropping the prefix condition **only in
the analysis** is legitimate before conditioning on the
pair hash. The reduced Q110 parameter k0 still gives enough
independent low translations. No blocking issue found so far.

There is a different organization. Fix a source quotient S
of n-k bits in advance by the table, so the joint fibers of
(S x,L P x) have total squared size O(N). Within a fixed S
fiber write the desired label into the remaining k bits.
Ignore the heavy joint cells of the **prediction** in the
coverage proof by Cauchy with that true second moment.
Rechart only the remaining n-k coordinates after writing
the label. Both scans now have exactly 2^(n-k) records per
label. In particular only S P^(-1), not the full inverse,
is requested from the backward producer.

Do this at both ends using a label from each. The combined
middle label has length a+b, with a forward, b backward.
At equal a,b the expensive residual readers can be above
the square-root scale without asking either cheap label
to pay a linear-in-(a+b) penalty below the square root.
The [audit](q194-q195-audit.md) and [construction](two-fronts.md)
give the separate claims and their limits.

**Follow-up.** [Folded slots](folded-slots.md) removes the
later tasks and separate selector by using two slightly
overlapping projections; the probes use extra coordinates
from the current prefix. [Projection renewal](renew-projections.md)
instead reuses an arbitrary first-projection procedure
on short polynomial transformations, even if its chosen
subspace changes on every call. Neither result obtains
the initial weak predictions unconditionally.
