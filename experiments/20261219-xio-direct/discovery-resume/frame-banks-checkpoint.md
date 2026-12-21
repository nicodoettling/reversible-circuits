# Fourth-frame search checkpoint

21 December 2026 on 146675c with the direct drafts.
[Q191](../word-frame.md), [Q186](../uniform-word.md),
[Q134](../component-probes.md), [color schedule](color-flow.md).
Constructive comparison B only. Not a coverage claim.

Work in both time directions at once. Put a whole bank of
independently switched cells in a frame on the f side, and
another on the parity side. Leave an arbitrary long word
between them. For each parity the final score is bilinear
in the two sign tables. Even the choice of cell encountered
at the second bank can depend on the first. Optimize the
bilinear form by a vector relaxation, with deterministic
rounding by a signed sum penalized by high even moments.
There is no intermediate energy constraint.

Alternatively use an entire linear space of suffix signs,
including multiple parities, and optimize the squared norm
of the projection of the moved f. This only requires one
bank of simultaneous decisions, with a PSD quadratic
objective. A successful projection need not be concentrated
on any one parity. Arbitrarily ill-conditioned rational
coefficients can be used: fold the read modulo eight,
average binary threshold reads, reduce large sums by small
coprime counting moduli, and apply Q134 on O(log n) idle
bits to the input words and their designated outputs.
Price the sum of word lengths, not a product of the
condition number and that sum.

The issue for arbitrary words is discovering a useful
interior frame or a sufficiently cheap suffix space.
The [note](frame-banks.md) gives the finite bounds and
a propagation test using the full short-word promise.
