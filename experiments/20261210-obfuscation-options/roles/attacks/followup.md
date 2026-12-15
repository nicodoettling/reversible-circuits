# Follow-up audit of the proposed alternatives

The worker independently confirmed the common-root and hybrid implications
after receiving the coordinator's precise proposals. No tools were available.
No separate halfway message arrived; this is its final follow-up summary.

The common-root route needs reversible rewrite edges and the same literal root,
not merely two equivalent roots. For the hybrid route, the same full path may
be auxiliary information in both worlds; a path starting at the actually
selected source instead leaks that choice. Bound every intermediate description
and require a uniform advantage bound over every edge, not an average edge.

## Quantitative support obstruction for the pair-table kernel

Choose distinct k-wire sets A,B with union size k+1 and full-support permutations
g_A,h_B. The identity words

    (g_A,g_A^-1,h_B,h_B^-1)
    (h_B,h_B^-1,g_A,g_A^-1)

are equally long. In a kernel refreshing adjacent pairs only when their actual
support union has size at most k, the middle pair cannot update. Each permitted
pair refresh is (P,P^-1) on A or B. Until a sampled factor loses support, the
first factor's support distinguishes the two sources.

For Q=2^k, a uniform permutation omits a specified wire with probability
(Q/2)!/Q!: it must apply the same arbitrary permutation to the other wires
for both values of that untouched wire. Thus any omitted wire has probability
at most k(Q/2)!/Q!. Across T pair refreshes a union bound is

    delta <= 2 T k (Q/2)! / Q!.

The support classifier errs with probability at most delta in each world, so
its acceptance-probability advantage is at least 1-2 delta. For
k=ceil(c log2(lambda)), c>0 fixed, and polynomial T, delta is negligible.
For fixed k this conclusion does not follow. If declared wire sets never
shrink, the obstruction is permanent. With actual supports the finite chain
can escape, so this is a finite-time bound rather than disconnection.

This attacks only the specified adjacent pair-table kernel. Split/expansion,
wire-changing, or other certified moves require a new analysis. Arbitrary
table permutations may violate the parity of ancilla-free NCT; lowering them
and preserving a common all-state ancilla convention are separate obligations.
