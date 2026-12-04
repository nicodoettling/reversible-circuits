# History-inversion audit checkpoint

Status: independent analytical audit in progress; no computational experiment.

Target: invert the public map from a seed NCT circuit and a bounded local-rewrite history to the final complete identity-circuit description. A valid inverse may be any seed and any valid history producing that exact description. It need not recover the sampled history.

Initial conclusions:

- The Zhandry paper *Distinguishing Split Random Reversible Circuits* (local primary-source text `/tmp/zhandry-2026-3120.txt`, Sections 1 and 4) distinguishes ideal split-conditional descriptions from global conditional descriptions. It does not give a procedure finding a generating history for the proposed finite-step generator. Its explicit caveat also says the attack is not directly an attack on the actual local-mixing construction.
- Public reversibility of each local update does not itself invert the generator: a predecessor must eventually lead to the special seed set of palindromic words, within the prescribed number of steps. A reverse random walk has no established polynomial hitting bound for this set.
- The proposed one-wayness claim must exclude trivial parameter choices. If the total number of updates is bounded by an absolute constant, predecessor enumeration is polynomial. The same holds for bounded word length, by enumerating the entire state space.
- Any efficient algorithm returning a legal path of length at most T from the published word to any seed word breaks the assumption. Laziness pads the history to exactly T. This is stronger than needing recovery of the original random tape.

Still checking: exact seed-density identity, whether a forward mixing bound supplies any useful inversion guarantee, and the strongest justified verdict absent a concrete recovery algorithm.
