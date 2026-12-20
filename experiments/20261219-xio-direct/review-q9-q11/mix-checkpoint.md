# Mixing partial paths: checkpoint

20 December 2026. **Provisional, constructive.** [December
B](../plan.md), arbitrary supplied positive n-wire NOT/CNOT/Toffoli
words, N=2^n, rightmost acts first. No additional wires or external
premises. Goal: combine full paths agreeing with the desired P
only on parts, without asking for common intermediate charts.

Partition the n-bit space into a constant number of big lanes.
Represent each bit of the lane-to-lane incidence of a permutation
by parallel triples: (input in copy A, its image in copy B, input
in copy C). A partial matching suffices. Distinct copies are
ordinary disjoint lanes. These triples also permit multiplying
partial matchings with only a constant number of copies of their
words, by commutation at a common middle lane.

For any given pair of big lanes reserve one much smaller subcube
H in another lane, kept fixed by modifying every candidate gate
to omit its swaps touching H. If the total candidate length is M,
at most 2 M |H| input trajectories change. Pay for those records
once by a short explicit correction, not at every occurrence of
a candidate in the construction. Use H for several equal small
ports. Swapping the current batch with one port and conjugating
by a modified candidate links that port to every actual image.
Test bits on these images and synthesize the correct triples by
conjugation. Only the initial conversion pays N/|H| batches.

Next: prove exact predicate extraction inside the port, the
constant-overhead matching algebra and the final reduction of
unfilled cycles by random two-color cuts. The hope is a literal
compiler for mixtures with public choices, including winner
rules that are not prescribed in advance. This alone does not
give a source-independent distribution of candidate paths.
