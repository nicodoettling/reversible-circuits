# Forward table: midpoint

20 December 2026. [Q101](../direct-small.md), [Q99](../slot-batching.md).

Use only the ordinary left response pair of Q101, not its joint
column field. For the proof map write A for the m-1 bit rows,
R for the constrained expansion, Z'=R A and A u=M w-noise.
Fresh uniform k-columns x_j can be used to mask P Araw_j.
The intermediate table Y_j=A x_j+E_j with independent
p^(7/2)-boxes has two useful properties:

1. Reindexing x_j by u times the raw error plus p times the
   raw carry can be absorbed in Y by fresh E, including on the
   distinguished rows (M p=Q). This does not require the left
   comparison to supply u.
2. R Y_j reads the desired correction, up to R E_j, at every
   address on every tape. The Y table itself is short.

The two properties refer to different parts of the construction.
Releasing R as well would change the unmarked comparison of the
two expansion maps. I am checking what can be done at that boundary
using only forward arithmetic and one ordinary comparison.
