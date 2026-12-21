# Checkpoint: propose one step on unrelated pairs, transport ties

21 December 2026 on 146675c with direct drafts.
[Q210](../relative-traces.md), [audit](q210-audit.md),
[two fronts](gauge-rows.md). Positive synthesis only.

On the current interval let the required table be T. Try a
first block A and last block B (rightmost acts first).
The middle needs R=B^{-1} T A^{-1}. Compute the simultaneous
two-point reachability matrix of the middle, **without** any
unknown chosen word. For every unrelated pair x,y require

    (A x,A y)  ->  (B^{-1} T x, B^{-1} T y).

This tests concrete changes at the two ends before naming
any part of the middle trajectory. Different rival choices
can be rejected on entirely different pairs. Use (G6)-(G7)
on the residual as well for simultaneous linear consequences.

Positive use of ambiguity: for alternative blocks A',B',
the two middle tables are related by

    R' = (B'^{-1} B) R (A' A^{-1})^{-1}.

Try to transport the left relabeling to the right one through
the whole middle by changing its letters. A public backward
game on a polynomial list of permutations can certify that
**every** word for R can be changed to one for R'. Then keep
only the second choice. No branch merely presumed equivalent
because its pair tests pass is dropped.

Next: give the actual proposal and merging algorithm, including
how to absorb arbitrary products of certified relabelings,
check the two directions of the endpoint identity, and locate
where an unrestricted run may still branch too much.
