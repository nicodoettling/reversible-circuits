# Half-word collision reduction, checkpoint 001

Started 2026-11-29 13:40:30 UTC in the assigned default-tier worker. The target is the ordered counting-uniform length-36s literal K144-M1 identity bridge, all integers s >= 15, lambda=18s. Every real call uses independent private randomness under these fixed public parameters. With rightmost-first composition, split the word into x rev(y), where x,y are length 18s. This is a bijection onto the ordered equal-endpoint pairs of half words. The endpoint classes have squared multiplicity, including their diagonal pairs.

## Route A

Use the standard pseudorandom-permutation experiment with a hidden uniform key versus a uniformly random permutation on ambient ranks. The compiler iterates the permutation starting at an explicit doubled identity, and returns the first certified equal-endpoint pair or a doubled fallback. Blank ranks reject. The ideal permutation restricted by first return to the exact equal-endpoint set is a uniformly random permutation on that set. The cap, membership implementation and literal ranking all require separate analysis. This operation has a domain-changing security argument, unlike pseudorandomizing the seed of an arbitrary relator grammar. Black and Rogaway, Ciphers with Arbitrary Finite Domains, Method 2 and Theorem 1, furnish the ideal restriction result for a subset of an arbitrary finite permutation domain. https://www.cs.ucdavis.edu/~rogaway/papers/subset.pdf

An elementary heat-kernel comparison is in progress for the specific missing density. Statement submitted for review: the ambient hit density is at most C exp(-c s^(1/6)). This would rule out every polynomial cap for the ambient ranking, even with complete membership. A dense navigable envelope would also support ordinary bounded sampling without a PRP.

## Replacement under development

Use a chosen-plaintext secure encryption of a whole identity word, followed by a public transducer. Its kernel on literal inputs would have to preserve the uniform bridge, and it must generate identities pointwise when fed encryptions of a fixed bridge. Nonuniform IND-CPA can compare to an externally fixed challenge word without a PPT ideal sampler. A coordinatewise decoder with independently randomized ciphertexts appears rigid; synchronized, context-sensitive alternatives need testing. No transducer with all required properties has been found.

This checkpoint contains proposals only. No mathematical command or experiment ran. The negative controls, prior repeated-sample cautions and CP-1 remain live regressions.
