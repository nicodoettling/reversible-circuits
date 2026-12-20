# Reindexing trajectories: checkpoint

20 December 2026. **Partial, provisional.** [December B](../plan.md),
not sampling a uniform word, positive n-wire NOT/CNOT/Toffoli,
rightmost first, N=2^n, any fixed polynomial length bound s(n).
No assumptions. Read Q39-Q40 and the prior meeting, frontiers,
relays, crossing and margin notes. I am separating the table
operations on *cuts* from the cost of emitting the normalized
*transitions*. A cut F sends the input record x to its state F(x).
The table F can be arbitrarily expensive to print.

If F and G have the same pulled-back translations on k named
directions, G F^(-1) commutes with them. On each row of 2^k
locations it has just an outer-row destination and a translation.
The row reordering and all offsets cost poly(n) N/2^k by the
borrowed-wire rule in Q24 Section 1. This is also the right
price to normalize a partial matching of such rows by completing
it in a fixed order. With unstructured individual point holes,
charge the points instead; merely having a succinct description
for one extension does not make the canonical extension cheap.
An odd partial transition cannot in general be emitted literally;
its defects must be carried into one final even correction.

Direction: rebase a cut by the **action** of a bank of translations
on the original records, then recover the intervening transitions
by their own tables. A fresh random sample of anchors for each
row costs little if the bank is large. Sampling alone gives only
an inverse-power discrepancy against sparse changes, insufficient
in B. I am checking when the normalization instead identifies
the whole path deterministically or with a negligible tail.

**Open.** A common choice for arbitrary paths is not implied by
bounded single-gate changes. Q39's pairwise menu property on
the given words alone does not justify iterating it on normalized
output. Any result below that drops closure must account for the
intermediate data still needed after the first command.
