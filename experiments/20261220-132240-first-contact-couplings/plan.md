# First contact, pseudorandomness and wire relabeling

Created 2026-12-20 13:22 UTC. Base 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Scope

Develop positive security reductions for the exposed stationary experiment B. Use ordinary positive Toffolis with unordered controls and distinct wires. Products act rightmost first. Start iid, reveal the original full word X and an independent uniform mark I, and publish the full result of the walk with or without a compulsory initial redraw at I. Each step holds with probability one half or redraws a uniform nonwrapping window of four uniformly at its old product, including self. Use even n at least 26, M = 2 n^4 + 5, T = M^3, no noise and polynomial-size nonuniform classical tests. The desired gap is at most 2^(-n^gamma), gamma in (0,1). A separate example uses three samplers of fully public identity words. It has no native-walk claim.

## Proposed arguments and checks

1. Prove an exact wire-relabeling improvement to Theorem 53.4 for one prescribed padded edit. Verify stabilizer counts and inverse relabeling distributions with repeated and inactive control wires, including identical and disjoint orbits. Enumerate wire permutations and matching word frequencies for n = 3, 4, 5, 6, 12 where feasible, using formulas at 12. Check the resulting signed coefficients by exact counting. No generation of adversaries or inference from observed distinguishing performance.
2. Factor the native walk at first nonlazy contact. Enumerate the probabilities as rational numbers for small M including 4 and 8. Check boundary counts, the no-contact term and slack for all positions. Derive a sufficient criterion using transportation of shifted pseudorandom tape distributions. Check the positive routing calculation on an independent tiny full-coset control in prefix coordinates, including the handling of the last site and the initial index. This is a new proof criterion, with no change to any existing sampler.
3. Give an explicit pair-dependent construction on three samplers using an independently assumed quantitative generator. Check the distributions algebraically and enumerate a small illustrative table, including witness marginals, permutation equivariance, common intersections and identity evaluation. The tiny table serves only to check finite algebra. No pseudorandomness claim is made for it.
4. Distinguish the published worst-case circuit hypothesis for proof randomness from the missing transport estimate. Check exact literature statements. Record the dependencies, directions of reductions and first open step.

Run python3 -B check.py > results.jsonl in this directory. Use exact counts with Python standard library only. There are no seeds. Include the version in the records. The main risks are confusing conditional and unconditional laws, miscounting gate automorphisms, using a randomized choice without preserving the signed gap, and assuming that pseudorandom tapes necessarily have cheap transport.

## Extension to dependent prefixes

Apply the earlier common-schedule coupling for two noncommuting gates on three wires to the new transport condition with longer blocks. Verify the rational sufficient inequality at lengths 16 through 128, including the origin of the exponential bound and the block/remainder identity. Reproduce the earlier boundary calculation from its own checker. The analytic bound for all lengths must be separate.
