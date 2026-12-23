# Layer security reductions

Created on 20 December 2026 at 18:41 UTC. Base commit 2fd03c2d382715024983f6dbe1bc3a86f889259d. Four untracked earlier project notes are inputs. This is a standalone positive security proof project.

## Target and conventions

Section 53, Assumption B. The alphabet consists of all ordinary positive Toffolis on n distinct physical wires, with the two controls unordered and the target distinct. Products act rightmost first. For even n at least 26 use M=2n^4+5, w=M−3, T=M^3. Start with an iid uniform word, expose the whole word, a uniform mark and the whole final word. Hold with probability half, otherwise select a uniform length-four nonwrapping window and redraw uniformly among equal-product quadruples including itself. The extra initial update at the mark is compulsory in the second law. No noise. Study implications for indistinguishability by polynomial-size nonuniform classical circuits with a stretched-exponential precision requirement.

## Objectives

1. Compare B to a single update at a hidden location in a disjoint layer, a simultaneous layer refresh, and hiding a single conditional rank bit. Track finite constants and the public variables, including endpoints of short words.
2. Prove a smooth conditional min-entropy bound for the old ranks given the release and the product data. Check deferred decisions at the last touches, including clipping at the two boundaries. Prove a representation by mixtures of permutations of a short-support distribution. Keep the permutation existence statement separate from polynomial evaluation.
3. Prove security under a precise additional representation hypothesis using a pseudorandom generator. Examine both an independent worst-case source and the implications of using a generator with efficient evaluation. Give a positive control on a whole native Toffoli layer with a different schedule. Track the difference between security for one phase and all four.
4. Work on the loss from a worst-case chosen word to average-case B by changing the compiler's preprocessing, including paths that cross block boundaries.

## Checks

Run python3 -B check.py > results.jsonl in this directory. Use exact arithmetic, finite exhaustive inputs, no seeds. Check the operator identities on small Cartesian fibers, rank packing and reversibility on small physical Toffoli layers, the last-touch formulas including holds, and the counting statements for mixtures and worst-case insertions. Record exact diagnostics, assumptions and unresolved dependencies. No changes to the project sampler, no security attacks or searches for distinguishers.
