# Checkpoint: align successes, not indices

Role 2, 21 December 2026 on 146675c with shared drafts.
[Q163](../pool-energy.md), [polarization](polarized-publisher.md).
**New positive partial route; not B.**

Populate a bank of independent masks on the known side, keeping
all public fields in their original order. Fill the other side
with uniform dummies, randomizing the two positions. Make
independent choices from the bank for each tile, each rank term
and each axis. A choice is good when the **sampled** mask error
has no hit on a predetermined short strip. A single success can
be rare. Combine the two chosen masks by polarization, restrict
to the union of the clean strips and normalize the entire
coefficient vector in the public two-bank space. In the proof
populate the other bank using ordinary calls, with no change in
the private choices on the first side.

In the resulting paired experiment each bank makes its own
choices. There is no need to identify a common successful
candidate, or to observe the other track's noise. On simultaneous
success the coefficients coincide literally: both represent
the same restriction of the normalized target, even on disjoint
sets of selected indices. With a fixed blank on failure only a
one-sided exhaustion costs in the middle. This is stronger than
charging every pair of unequal choices. The [note](occasion-bank.md)
gives an actual vote, a complete comparison for it and the
quantitative shortfall in scored mass. No test or private-data
inference is involved.
