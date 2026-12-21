# One-parity renewal checkpoint

21 December 2026 on 146675c with direct drafts.
[Q198](../whole-history.md), [Q199](../selector-chains.md),
[previous renewal](renew-projections.md).
Comparison B construction only. No unconditional learner claim.

Run independent boosting accounts for every nonzero parity
of a short source. Each call may choose any account in
which to make progress. In poly(N) calls one account has
a correct majority bit on every input. An arbitrary linear
postcomposition alone could keep returning the same form.

Instead of protecting several known seed bits as in previous
renewal, hide the seed among a partition into **nonparallel
affine flats**. A block of three bits has a partition into
four pairs whose four directions span the whole block.
An arbitrary parity sees a free variable in at least half
the product cells. Randomly reorder cells, then randomize
their free coordinates independently by invertible affine
maps. This is a genuine polynomial-length change on the
same wires when there are O(log n) seed bits.

After O(n) such changes, even one adaptively chosen nonzero
parity per change gives a linear decoder at almost every
seed. To rule out ambiguous **other** seeds too, take many
claimed collisions, choose representatives with distinct
first seeds, and separate all their different-seed partners
to the other side of a cut. Expose that side first. Then
many fresh parity checks remain. Use disjoint seed groups
to reduce the final fraction of undecodable outputs by a
fixed power of N. The decoder only enumerates polynomially
many seed settings and uses fixed linear solves.

The [proof](one-parity.md) distinguishes an unrestricted
choice of parity from an unrestricted choice of its
distribution. The latter is not free: the compiler offers
a different current weight vector per parity. Obtaining
progress in just one account remains the discovery gap.

The [common game](common-parity-game.md) gives a joint
price test, variation bound and smaller-vote variant.
