# Spare space after a motion

21 December 2026 on 146675c with the direct drafts.
[Q172](../log-projection.md), [Q171](../mixed-tangent.md),
[contract](../plan.md). **Unconditional deletion and budgeting
rules. The unrestricted gain theorem is open.**

Separate a k-dimensional head and an extra block of
dimension <=k. Merge the two using two independent phases,
one on the incoming factor and one on the outgoing factor.
For each fixed word the corner coefficients of the
resulting bidegree-(1,1) polynomial contain the entire
old head (plus any protected offset), and R times the
old tail. Jensen applied in either orientation controls
the larger coefficient. A factor 1+1/R on the whole
answer protects the original clipped log **even if
the offset cancels**. The mixed contributions cost
O(R sqrt(head mass times tail mass)) with balancing.

Unlike a deletion charged on a subspace including some
large head directions, the cost can tend to zero with
the tail even at fixed k, including k=1. Use Q172 first
inside a larger tail when needed. The [note](tail-merge.md)
also accounts for recycling a guaranteed fraction of
all bonds after an improving plan, without assuming
that spare width reappears automatically.
