# From the source: checkpoint

20 December 2026. December B, positive same-wire NCT, rightmost first.
I have not found a way to make every polynomial-length trajectory
semantic. A useful exact reconstruction does follow from two flags of
endpoint functions. For a sweep of distinct target updates, the actual
state has earlier outputs and later inputs. If a filtration in forward
degree singles out the earlier outputs modulo common coordinates, and
reverse degree singles out the later inputs, the mixed frame is
available on the endpoint table itself. Arbitrary affine changes of
its basis then preserve quadratic update prices.

Concrete source class: keep the first and last wires unchanged and
for i=2,...,n-1 use the product of the preceding updated wire and
the next fresh wire, plus an arbitrary quadratic on all the remaining
nontarget wires. In the forward expansion the top degree i term is
propagated along the chain; terms avoiding the preceding wire have
degree <=i-1 after the second step. In reverse there is the symmetric
argument. The first step needs its own noncancellation check. This
should give actual polynomial cost before padding, without imposing
bounded quadratic rank. I am checking the simultaneous mixed frames,
larger blocks and non-quadratic updates. This is a gate-structure
condition only, not a result for all short sources.
