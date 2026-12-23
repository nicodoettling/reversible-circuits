# Checking the transport certificate

Created 2026-12-20 at 14:09 UTC. Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, plus the two earlier 20 December notes already in the working tree. This is a standalone proof check within the one-hour research goal.

## Question and scope

Decide the exact, all-cost inequality (5) in ../20261220-132240-first-contact-couplings/proof.tex. Its validity is a property of a proposed sufficient security proof. No search for distinguishers or cryptanalysis. Work entirely with word rewriting, conditional measures and mathematical verification of the certificate. The fully exposed stationary game B, the identity-conditioned sampler and a walk restricted to a communicating class are distinct.

Use the full positive Toffoli alphabet on n distinct physical wires overall, with two distinct unordered controls and a third target for each gate. Products act rightmost first. M = 2 n^4 + 5 at even n >= 26 in B. The initial word is iid uniform, mark i uniform and independent. Half lazy. Otherwise choose a uniform nonwrapping window of length four and sample uniformly among all ordered quadruples of equal product including self. The extra initial redraw at the mark is compulsory. No noise. Each block has M^2 <= tau <= M^3 steps, including tau = floor(M^3/n). The auxiliary marginal set is the earlier shifted tape menu, with quantitative nonuniform generator guarantee.

## Mathematical plan

1. Combine a periodic chain of rigid controlled additions with three commuting-with-the-chain letters from the two-gate swap relation. Classify every alternative length-four representative including unused wires. Show that the sole ways to change the order of the three letters require joint occupancy of one window.
2. Bound the relaxation gap on the resulting closed component by a variational calculation in its three position coordinates. Test a logarithmic function of the distance between the outside positions. Check the first-contact weights and the exact law of a no-contact update. Do not equate no contact and zero motion on other sites.
3. Prove a necessary spectral condition for the proposed all-cost inequality on polynomial-sized components. Account for all marginal choices, advice, the very small unconditional mass, possible edge symmetries and the distinction between multiplicative slack and additive error.
4. If the certificate fails, prove a corrected sufficient form with an exceptional mass budget. Quantify which components can be set aside for the original iid law while preserving the desired precision.

## Independent finite checks

Use deterministic Python standard library code with no seeds. Check every possible four-slot pattern on eight wires (one selector, five cyclic data wires and two auxiliary wires), using exact all-state permutations. For all alternative quadruples, exhaust by splitting the product at the midpoint. Check additional idle wires if feasible. Check cyclic wrapping, all marker patterns, and the complete marked-edge component and first contact formulas at small M, including 4 and 8. Verify the variational bound by exact integer/rational computation or a separately documented numerical check. No change to sampler code. Use python3 -B check.py > results.jsonl in this directory.

Critical failure modes include a missed alternative factorization, unequal weights on neighbors, a count of blocks instead of marked edges, invalid inference from a finite spectrum, and confusing failure of the sufficient condition with a conclusion about B.

## Extension and proof repair

Check the stronger version with multiple disjoint cyclic sequences sharing the selector. Up to renaming wires, the non-marker part of a local window is a disjoint union of paths, indexed by a partition of the remaining number of slots. At most nine active wires suffice to realize every pattern. Enumerate these on nine and ten wires. Independently check the projected probabilities with two sequences by literal interleaving enumeration. Verify exact rational powers for the three first-contact branches on small components. For the repair, check the probability of too few disjoint squares in the iid word and justify by a uniform analytic bound. No claim is made that the repaired inequality holds.
