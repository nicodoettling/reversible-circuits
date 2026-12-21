# Checkpoint: common weights and unlabeled pairs

21 December 2026 on 146675c with direct drafts.
[Q204 audit](q204-audit.md), [Q205](../unlabeled-pairs.md),
[two-fiber proof](two-fiber.md).

No blocker found in Q204, including its narrower prefix
invariant at the Q112 halving steps. I first considered
packing its high weights into a denser table. For a uniform
subset S of density p and L independent uniform translations,
the expected mass of hits on rows with two or more hits
is <=L(L-1)p^2, by charging ordered pairs of hits. The
unique-hit positions could carry a translated task, but the
membership and selection function of S was not shown to have
a short implementation. This is not a reduction to a short
source on the denser table.

The Q205 matching interface allows a more direct route.
Sample half of all pairs inside each of the two fibers of
one actual bit. The population centered score is **exactly**
the squared correlation under the class-balanced law. A small
positive empirical gain suffices if the length cap and
sample size are chosen together. Dependent rounding can give
disjoint points even for panels much larger than sqrt(N).
This bypasses Q204's list mechanism, but requires a solver
on these panels, not just on Q205's one-per-bucket law.
