# After the batch calculation: replace tests by slot restrictions

21 December 2026 on 146675c with direct drafts.
[Q207](../batch-lift.md), [trace search](trace-reset.md).
**New route; synchronization bound proved, discovery open.**

The [overflow refit](overflow-refit.md) uses the same general
direction as the independent [two-copy](../constructive-resume/corrected-lift.md)
and [cut](../constructive-resume/corrected-cuts.md) calculations.
I do not count overlap of those methods as an unrestricted
result. Nor did I get a uniform bound on (207.7): a small
number of simultaneously transported endpoint addresses
does not bound the number of possible complete trajectories.

The new approach uses the full table and takes a whole
trajectory seriously as a **Cartesian product** of allowed
letters. No conditioning cost in future state width is
necessary once such a trajectory has been selected. On any
fixed genuine path, logarithmically many randomly chosen
addresses suffice to separate all the letters. The statement
does not require that the compiler be given the trajectory.
The search makes positive proposals of its own. The first
gap is assigning adequate joint mass to *extendible*
trajectories, not how many tracks suffice for separation
or how to combine restrictions from different times.
