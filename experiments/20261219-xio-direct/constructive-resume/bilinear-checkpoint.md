# Checkpoint: two address scales, one bilinear map

Role 2, 21 December 2026 on 146675c with shared drafts.
[Plan](../plan.md), [enlarged Q157 calculation](enlarged-replay.md),
[proof note](bilinear-bottom.md). Partial, not a B comparison.

Put columns of an ordinary binary stream on the long S axis
of an S by L/S array, using one common public matrix, independent
tapes across columns. A dense product has a public dictionary of
at most k^2 columns on S, so its entire contribution can be
entered as private affine coefficients. Alternatively make even
the dictionary side a private factor for purposes of polynomial
sharing. Sparse differences from the dense product are computed
only at generation with the actual tapes, in fixed W by W tiles
on the other axis. Each live point costs a single outer product
within that tile. After sharing the resulting matrices are dense,
but rank bounds still hold. There is no need to identify any
edge data from a table.

Sum the seven records **before sharing**. Also concatenate
the factors for every new edge before the next descent. One
linear sharing on a 3-cube per step suffices for the whole sum.
Consequently the homogeneous version has a fixed seven-vertex
cycle with additive rank increments, independent uniform factor
bits at the leaf, and two fresh ordinary bottom pads. No inherited
matrix need be part of the leaf problem. The top accumulator
uses a new independent ordinary draw, not a claim that the
bilinear map on random factors has any comparison property.
Still needed: a sufficiently stable short joint issuer, e.g.
one meeting the quantitative replay criterion.
