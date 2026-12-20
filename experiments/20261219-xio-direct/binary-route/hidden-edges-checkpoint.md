# Hidden edges: midpoint

20 December 2026. Direct Boolean parts of [Q95](../row-certificates.md)
Sections 1-2 and [Q96](../hidden-edges.md) Sections 1-3 only.

The selection bound and the lookup, recursion and girth estimates
check. Q95's sentence about extra certificates is too strong if
read as monotonicity of the greedy set: on (1,2,3) take edges
12,13, then add singleton 1. The greedy set changes from {1}
to {2,3}. The original edge-free bound still applies.

There is a direct improvement removing (96.2) for binary outputs.
An unaligned cycle with shift z gives a short certificate for
the difference in direction z, since that difference annihilates
the two unmatched translates at the starting vertex. Use a row
when there is an aligned certificate or w independent difference
certificates, where w=floor(gamma log2(I)/48). For each surviving
reference the span of all short-cycle shifts completed at its
insertion has dimension <w, with no cycle of shift zero.
A single random w-bit linear projection preserves a constant
fraction of these spans injectively. Color these edges by projected
relative shift; every monochromatic short cycle would be aligned
at its last insertion. The girth bound applies again. Checking
the physical cost of the w-dimensional integration in the final
note.
