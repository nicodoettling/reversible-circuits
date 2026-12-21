# One-block checkpoint: retain every mask

21 December 2026 on 146675c with direct drafts.
[Q237](../one-block-law.md), [C5](collision-space.md).
Forward calculation only. **Exact offset coupling, not yet
agreement of the final distributions.**

At an output j affected in direction a, the C5 middle switches
off all masks except a. Instead keep the center and the mask
at a as in that proof, but evaluate the other masks on votes
with the a-th input shifted by a common auxiliary vote F_i for
the requested answer Z_i. Make F_i from a disjoint set of
slopes through i; none of those votes uses the i-th record.
This is not a request for a replacement coefficient. No
private quantity of the missing label is fitted.

After translating the a-th coin as in C4 the uncoupled part
at every j has the **same scalar multiplier**, J c_i + F_i,
times the second ballot differences on directions excluding
a. Only these differences use the other independent mask coins.
For three outer and three inner votes the lift is cubic.
For 127 outer votes it is degree at most 65, not 127 plus
an inner degree: use the binary majority at the power-of-two
threshold 64. For fixed j all candidate i together number
O(T); use a fixed list of monomials for their inner fans.
Checking the whole schedule and possible further absorption
in [the note](collision-rotation.md).
