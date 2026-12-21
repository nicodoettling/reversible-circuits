# Coupled tiles: forward identity checkpoint

21 December 2026 on 146675c with the experiment delta.
[Input model (4a),(5)](../constructive-resume/bilinear-bottom.md).
Only supplied representations are used. No promise of an
algorithm on a bare answer table. All arithmetic here is
binary and all identities are exact.

First construction: let a public morphism from the tile
space contract each tile on two sides and **sum** the
results in a common tensor space. In each component, let
the permitted column spaces increase with the tile index
and the permitted row spaces decrease. Require its kernel
to equal the image of the supplied global dictionary,
without requiring independent shifts of single tiles.

On the contracted tensor of the **supplied residuals**,
peel rank-one terms using last nonzero row and last
nonzero entry therein, in bases adapted to the two flags.
This keeps exact counts of terms in every bottom-right
submatrix. A term with row pivot born at i and column
pivot dying at j can use any tile in [i,j]. Terms forced
into [l,r] are counted by the rank of the corresponding
bottom-right submatrix. Only tiles l through r contribute
to that matrix, giving the capacity bound. Assign terms
to slots, lift through the two morphisms, then move the
resulting **one global** change to the dense coefficients.

The allocation depends on the common tensor, not a fixed
linear projection to individual tiles. See the [proof
and price](tile-morphisms.md), including two-coordinate
changes for the (4a) shapes and a separate counting
condition for the two extra matrices in (5) with
coefficients supplied. [Binary forms](tile-alternating.md)
gives the simultaneous capacity theorem for alternating
sums and the one-extra-pair version for quadratic sums.
Arbitrary inherited dense columns remain open.
