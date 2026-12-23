# An average-case SAT formulation of B

**Verdict — promote for mathematical review.** [Theorem 1](proof.pdf#page=1) gives a sufficient assumption on a uniformly generated, nearly balanced distribution over ordinary 3-CNF, at polynomial circuit size in the physical width and the original horizon T=M³. Every draw is scored by its actual SAT answer. There is no promise test, isolation event or cutoff advice.

The public inputs are two full endpoint words y, a random binary Toeplitz matrix H and one vector C=HU+G(S) binding the trajectory tape U. The [formula](proof.pdf#page=3) asks whether any tape and seed can produce those public inputs with positive [alternating sign](../20261221-190306-unmarked-bit/proof.pdf#page=2). The vector construction adapts the method of [Naor, Section 3 and Theorem 3.1](https://www.wisdom.weizmann.ac.il/~naor/PAPERS/bit.pdf#page=5). Binding of the tape value has an elementary proof for every expansion G. Multiple seed openings are permitted.

The [forward comparison](proof.pdf#page=5) uses only binding and the finite tape error. Conversely the additional public vector can be simulated for predicting the planted label with one generator error term. This reverse implication uses the existence of a polynomial-time doubling generator with stretched-exponentially small advantage at polynomial size. The [fixed expansion on page 6](proof.pdf#page=6) combines an enumeration of time-bounded programs, so the public formula generator does not need to know which secure program exists. The simulated instance need not itself have the planted SAT answer. The hybrid always scores the planted bit after the one binding comparison.

**Open.** Hardness on this particular distribution does not follow from ordinary worst-case NP-completeness or from secure expansion alone. It suffices for B, with an additional compiler dependency for iO.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Binding and nearly balanced actual SAT | Proved | Independent random diagonals | Lemma 2 | All small Toeplitz maps and both types of expansion | Keep |
| Formula decision bound suffices | Proved implication | Full endpoint bit equivalence | Equation (3) | Unique gate extensions and finite labels | Keep |
| Reverse transfer | Conditional | Stretched-exponential doubling generator bound | Equation (4) and Lemma 3 | Uniform masking, hybrid stages and rescaled runtimes | Keep scoped |
| Hardness of generated formulas | Unresolved | Distribution in equation (1) | Page 8 | No ordinary worst-case transfer | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Tape binding and clauses | Actual SAT label | Inapplicable | Inapplicable | 832 binary Toeplitz maps, six label laws, all two-input gate functions | Keep |
| Expansion and trajectory | Stream hybrids and legal tape labels | Products preserved | Inapplicable | Four stream lengths, 8,000 rescalings, 9,720 three-wire cases including 720 self-redraws | Keep |

[Plan and exact commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, TeX Live 2025, no seeds. Nineteen records check the algebra and functional correctness. No production sampler was changed and no empirical hardness conclusion is drawn.
