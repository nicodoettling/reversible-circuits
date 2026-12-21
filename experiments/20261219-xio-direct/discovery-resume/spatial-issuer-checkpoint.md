# Checkpoint: spatial coupling on the original wires

21 December 2026 on 146675c with direct drafts.
[Contract](../plan.md), [line issuer](line-issuer.md),
[Q24](../orbit-copies.md), [lifted path](../review-q9-q11/local-path.md).

Use the Q24 target C_i=P^(-1) T_i P. Keep the actual prefix
spelling, but give ourselves a polynomial-in-N alphabet of
cheap exact letters. Split T_i down to the last two free
wires, leaving a double swap. The double swap passes through
every gate of the supplied spelling by ordinary conjugation;
its final sparse value is identical under the other spelling.
Depth-first traversal needs only O(n(s+1)) live slots,
including the idle sibling words, and only poly(N,s)
neighboring two-slot rewrites. No auxiliary register, first
return, or identification of an unknown second spelling at
generation. The second spelling is used in the proof only.

The proposed update erases a rewrite when refreshing its two
slots. An update strictly outside the rewrite can be identical.
Only two neighboring updates can spread it, in either case on
three slots. I am deriving the quantitative error propagation
using actual local reconfiguration costs. A connected path and
a one-hit probability do not suffice on their own.
