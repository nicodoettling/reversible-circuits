# Checkpoint: issuing one-sided proofs of bits

Role 2, 21 December 2026 on 146675c. Scope [plan](../plan.md).
The separate [Q144 audit](local-winners-audit.md) is complete.
No unrestricted conclusion. Analytic work only.

Take the first share (2)-(4) of [shares](../binary-route/shares.md)
with the four-stream tuple substituted. Instead of protecting or
publishing the private coefficients, work directly with the
public *lookup* dictionary of a single row. It includes the
constant one, the provisional answer and all functions needed
to evaluate the approximate answer with arbitrary private
monomial coefficients. Enlarge it by products with cheap public
locator functions.

For each bit separately impose zero on all addresses of the
**opposite** true bit. Use a few independent uniform elements of
that nullspace. A nonzero anywhere is a sound certificate of
the indicated bit. These choices, even adaptive enlargements,
can be made entirely from the already compared first public data
and the actual answer tables (available also to Sim). A canonical
list of uncovered entries may be repaired. The comparison never
requires a secret input to go with an ordinary challenge.

The utility issue is containment of **wrong addresses only**
in zero sets of the locator space. One should bound the extra
good addresses forced into those zero sets, not the degree of a
formula for the hidden decryption bit. A row-specific erasure
polynomial on bad cells is one existence proof; do not print it.
It gives an oversized bound using just the expected count of
bad cells. I will price the actual lookup expansion and a version
that groups by the number of bad input positions, not their union.
No claim that either bound suffices yet.
