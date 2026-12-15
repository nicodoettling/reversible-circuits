# Kassabov gate alphabets and local identity-word connectivity

Status: proof-oriented worker task; no numerical experiment.

Target: uniform on literal length-m words in a symmetric generating alphabet
S_N of A_N, with a distinguished identity symbol, conditioned to have product
identity. Products act rightmost first. Edges replace a contiguous k-slot block
by any equal-product k-slot block, for 2 <= k <= b. A half-lazy uniformly chosen
window heat bath is a reversible implementation, but the claims concern the
entire move graph.

Named obligations:

1. Verify the precise primary-source expansion theorem for Kassabov generators.
2. Determine whether bounded alphabet size and constant windows obstruct global
   connectivity through a short-relation lift.
3. Audit the coordinator's stronger cross-group invariant and polynomial-length
   stationary-mass obstruction.

The role owns only this directory. No manuscript or shared project files are
edited. Existing three-wire Spin and rigidity arguments are not dependencies.

Expected failure modes: treating endpoint expansion as bridge connectivity;
conflating degree N with n = log_2 N wires; asserting constant elementary-gate
implementation of a global generator; proving an all-length obstruction while
silently claiming a particular polynomial-length obstruction.

Sources: Martin Kassabov, *Symmetric Groups and Expander Graphs*,
https://arxiv.org/pdf/math/0505624, Theorems 2 and 3.
