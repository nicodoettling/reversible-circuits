# Combined trajectory search checkpoint

21 December 2026 on 146675c with the direct drafts.
[Q187](../word-filter.md), [Q188](../word-marginals.md),
[color flows](color-flow.md), [joins](color-joins.md).
Constructive comparison B only. No unrestricted success
claim.

Use the full endpoint to constrain simultaneous raw trajectory
marginals as in the color-flow lift. Price an interval by
the conditional entropy of its emitted word fragment and
next mode given the starting mode. The modes and even the
coordinate changes at the two ends of the interval can be
chosen by a shortest path. This optimizes how to code the
*same* unknown trajectory through many different joins.
Different internal coordinates cancel. They need not be
revealed as letters of the emitted word.

A saddle-point fit gives either a simultaneous gain on every
genuine trajectory or one lifted plan on which no admissible
join earns that gain. Use logarithms of generator probabilities
as linear prices on the lift, storing only the separate small
generators. For deterministic memories on the original words
one can update Q188 directly. When different generators move
the witness to different equivalent words, track the largest
component mass instead. This avoids charging a mixture index
at every step, without equating a geometric average to a
normalized path law. A fixed endpoint packet can also use its
whole mass, not just the mass of one internal spelling.

At a stall the entropy difference obtained by adding a single
new trajectory bounds the color variation in the rounding
lemma. Thus there is a separate exit if that difference is
small. The issue is the state budget at the final refinement:
one cannot indefinitely append an extra physical position to
the memory while retaining polynomial width.
