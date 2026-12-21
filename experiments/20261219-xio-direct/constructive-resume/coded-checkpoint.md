# Checkpoint: correlated evaluations inside the bottom call

Role 2, 21 December 2026 on 146675c with shared drafts.
[Contract](../plan.md), [four streams](four-stream.md),
[upward proof](report.md). Partial, not a result on unrestricted B.

Use an extra binary slot index z. At a bottom vertex replace
a product pair by a family of affine offsets of that pair
indexed by z, with the offset vectors *common across logical
rows*. The offset vectors themselves are evaluations of
independent polynomials in the interpolation-point index with
zero constant. Thus the product as a function of z has
coefficient tables. The XOR across a whole interval has the
desired constant table and zero for every positive-degree
coefficient. The largest degree in z is public given the
offsets alone. For the other coefficients attach separate
tree-edge pads. At the two holes shift the constant coordinate
only. In the proof fix the nuisance polynomials at completed
terms; input interpolation for the stopped terms is on
independent latent variables including the nuisance vectors,
not on all their evaluations.

This gives a concrete legal use of correlated input slots.
What it does *not* say: exposing all unpadded derivatives is
safe, conditioning a target key on its correlated copies gives
the required simulation, or having many algebraic identities
automatically reduces the last fit's price. Need to check the
exact bottom interface, treatment of edge aliases, extra
summands, and how much of the product must still be hidden.
