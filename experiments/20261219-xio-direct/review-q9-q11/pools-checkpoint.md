# Pools from simultaneous bank partitions: checkpoint

20 December 2026. **Partial, provisional.** [December B](../plan.md),
positive n-wire NOT/CNOT/Toffoli, rightmost first. Source bound
s(n) polynomial, N=2^n, endpoints known by full tables. No
assumption or primitive. Follow-up to [menu-directions](menu-directions.md).

Take separate partitions of input and output wires into banks.
For each output bank j, replacing one input bank i by another
value gives a partial permutation of j values in the following
case: arbitrary independent bank relabelings, an arbitrary
invertible affine layer, then arbitrary independent relabelings
in the output banks. No bound on how many bits cross the split.
The partial domain is a coset of the sum of the contributions
from the other inputs, in unknown coordinates. Its actual set
is obtained by scanning the endpoint. Equal domains identify
the quotient label of i visible from j alone.

Restrict all remaining domains to a reference choice of these
quotients. Within-quotient replacements of i generate translations
on each residual output fiber; collect their full tables there.
Their sum over i acts regularly, even if a single i gives only
a proper subgroup. Transport that numbering to every other
fiber by the actual partial replacements. This is a local pool
with known domain, not a guess of an entire global intermediate
coordinate system. For each fixed input quotient the remaining
contribution of each bank is then affine on a flat after a
local permutation. The sum of the flat directions is direct by
bijectivity.

Next: verify all domains and ties, actual reindexing at a
sequence of cuts, and the bounded gate cost even if the flat
directions vary with the local quotient. The intended length is
the sum of the bank table sizes up to a subexponential factor.
The universal existence of these partitions is **unresolved**.
