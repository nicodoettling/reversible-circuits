# Q81 checkpoint: polarization

20 December 2026. Target [Q81 Section 2](../single-squares.md),
whole handoff to [Q80](../quadratic-blocks.md) and
[Q75](../open-cycle.md). Only positive constructions and
comparison proofs.

For private L,R use two independent noisy linear encodings
C=L+A x+e and D=R+B y+f. On one square let X=C+A x and
Z=D+B y. Replace L R by L Z + X R + X Z. This leaves error
exactly e f; it has the desired marked-side sign gain. With
mask widths much smaller than the square side, the expansion
is short and linear in lifted coefficients. Given identical
public tags and identical residual product, the entire program
law can be coupled by the homogeneous kernel of that expansion.

The public tags alone can use ordinary independent comparisons.
The residual *jointly* with those tags is not covered by that
argument. In progress: separating and conditioning the two
changes without requiring any new comparison premise.
