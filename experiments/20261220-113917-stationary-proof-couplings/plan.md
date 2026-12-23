# Stationary hiding and couplings

Started 2026-12-20 at 11:39 UTC on revision 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target and scope

The primary theoretical objects are Section 53's stationary experiment B and the two-candidate eight-letter identity comparison, with the published location and all exterior gates. Positive Toffolis, rightmost gate first, no noise. Hold with probability one half. Otherwise choose a uniform nonwrapping window of four and redraw uniformly at its old product including self. Use even n at least 26, M = 2 n^4 + 5, T = M^3. The desired bound for nonuniform classical polynomial-size tests is 2^(-n^gamma), gamma in (0,1).

The separate finite control has the same block rule on an alphabet that is an entire coset. Prove a sufficient contraction criterion and verify its counting and coupling identities. This is a security-proof and correctness study. No search for distinguishers or cryptanalysis. No claim that the control establishes B for individual Toffolis.

## Exact checks

Use S2 and S3 with the full transposition alphabet. For S3 that alphabet is the odd coset. Also use all simultaneous flips of two target wires controlled by the same two positive controls. Every two-bit mask including zero is one symbol. All choices act as permutations on physical states. Verify the small group's law using literal permutations, including inactive selectors. Use lengths 4, 5 and 6 for S3, lengths 4, 5 for controlled layers and lengths 4, 5 for S2. Verify the scope of the coset hypothesis and basic identity counts at S4 lengths 4 and 6. The test only checks whether a layer and prefix identity applies to the specified alphabet.

1. Enumerate each feasible four-letter fiber and compare its full list to independent prefix replacements. Check restoration of the endpoint and the cardinality formula.
2. Enumerate the initial routing on prefix coordinates for the public single redraw and the oriented flow for one coupled update. Check that the loads and per-coordinate contraction factor agree exactly, including boundary windows and the lazy coin.
3. Check all variables for each finite list, no sampling or seed. Include the empty word, two-letter and odd-length identity counts for transpositions. The main risks are confusing conditional and unconditional laws, discarding ordered multiplicity, mixing left and right composition, omitting holds and using the whole-coset statement outside its domain.

Run `python3 -B check.py > results.jsonl` in this directory with the standard library only. Include Python version in output. The theorem is proved separately. The finite checks can expose an implementation error but cannot establish a cryptographic assumption.

## Additional proof control before running the extended checker

Use the same finite-time kernel on just two noncommuting positive Toffolis on three active wires, with idle wires allowed. The aim is to prove contraction without prefix independence. Identify the alternating prefix classes with colors of a proper three-color path. Check the identification on literal permutations of all eight physical inputs. Enumerate the fibers for each of the nine boundary pairs. Verify an explicit coupling for a one-boundary change and its reversals and relabelings. For a two-boundary change use the intermediate boundary pair and glue the distributions. Check the exact weighted contraction inequalities for every coordinate at M from 4 through 12, including both ends and overlapping windows. Use weights 2 on the two outermost interior coordinates and 1 elsewhere. The proof must cover arbitrary M separately. No randomness, no additional dependencies. This is a separate fixed alphabet, with no transfer claim for the full Toffoli set.

For the algebraic part, check the eight-gate buffer and the eleven-edit path to a fixed identity on every eight-letter identity in the two-gate and three-transposition examples. Check products on all physical states at every substitution, including both ends of a word.
