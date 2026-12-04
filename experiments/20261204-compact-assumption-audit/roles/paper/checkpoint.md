# Paper audit checkpoint

Status: primary local text read through Theorems 8 and 10; source authenticity and online metadata are coordinator responsibilities. Source: Mark Zhandry, *Distinguishing Split Random Reversible Circuits*, ePrint 2026/3120, local `/tmp/zhandry-2026-3120.txt`.

The paper refutes Split Circuit Pseudorandomness (SCP), the ideal split-to-global sampling assumption in CCMR24, not the actual local-rewrite obfuscator. This limitation appears explicitly in the abstract and introduction.

Theorem 10 applies under five structural properties of the unconditioned circuit family plus a quantitative incompressibility margin. It allows arbitrary polynomial lower bounds on resampled block lengths and arbitrary supported distribution of the intermediate permutation. Its adversary chooses (or nonuniformly fixes) a short local permutation and its inverse as the two semantic halves of an identity circuit. The test only inspects the support of the first gate, compared with the hidden/chosen local wire subset retained by the adversary.

Our exact previously proposed generator resamples windows of the entire literal word `C C^-1` for one specified polynomial budget. It is not the independent semantic resampling of two halves in SCP. No direct reduction from the paper's theorem to a break of that exact generator has been found. The paper does invalidate a proposed justification that independently randomizing planted halves would yield global uniform identity words, even if each half were perfectly sampled subject to its prescribed product.

Further checking: exact quantifiers and baseline event, applicability of Lemma 6 to NCT without an identity generator, and distinction between distinguishing and recovering a generating tape.
