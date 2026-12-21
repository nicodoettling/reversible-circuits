# Group pivot checkpoint

21 December 2026 on 146675c with direct drafts.
[Q227](../strip-pivots.md), [paired quotient](paired-strips.md),
[Q159](../balanced-quotient.md). New attempt at the joint publisher.

Work at the underlying 2T packets rather than the two aggregate
lists. Normalize each supplied contribution with the common H,
and keep common normalized strips of every packet. Their normalized
answers sum to zero. A missing designated packet therefore has
an available record: add all the other records. One shared G
per tile need only satisfy the individual packet diagonal blocks,
not any conditions on the cross blocks. Use all supplied packets
in the real call and all but the designated one in the other.

At fixed G sum the K-by-K coefficient moments once in a **common**
block, keeping only linear terms and a scalar per packet separately.
Project the supplied row records modulo the kernel of this linear
read. At fixed projected records the simultaneous read on the
entire group is affine in G, so project the supplied G in turn.
Both steps fit, with all direct full U terms collected before
physical evaluation. The entire middle comparison is exact.

The issue is the change of the first projection under an edit to
one packet block of G. The second projection removes all direct
G changes when the first projected records agree. I do not have a
general estimate on those records. The group is issued at once,
not by replacing independent individual issuances by a shared draw
in a proof that requires their independence.
