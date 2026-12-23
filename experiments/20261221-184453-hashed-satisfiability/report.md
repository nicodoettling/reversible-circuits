# An average-case satisfiability formulation

**Verdict — keep as a reduction for review.** [Theorem 1](proof.pdf#page=1) gives a sufficient assumption about a specific, efficiently generated distribution on ordinary 3-CNF. [Theorem 3](proof.pdf#page=6) quantifies both directions. The label is actual satisfiability. The uniform generator needs no entropy advice and uses no obfuscation or auxiliary computational assumption.

Each of L independent records given a common orientation contains a fair public sign and a full pair of endpoint words. In one orientation a smoothed sampler uses the public sign, in the other it uses its opposite. The formula asks whether private tapes explain the outputs using the public signs, subject to a random number of independent affine constraints. The entire wiring can be fixed and only signs of unit clauses need vary.

A weak predictor amplified by majority tells a nonuniform heuristic which of two typical log counts to use. It can therefore decide almost all the formulas despite never finding an assignment. The separation of the two expected log counts equals a relative entropy. Conversely an accurate heuristic gives a single-record test if this separation is large enough. A [constant-error variant](proof.pdf#page=10) uses one advised cutoff, which the main generator avoids.

The hypothesis is average-case hardness for these formulas at inverse polynomial error in the formula size. They contain L=2^floor(n^δ) records. This is stronger in circuit budget than the project's original premise. The statistical condition for the converse follows infinitely often under NP ≠ coNP and the separate Boolean compilation theorem by [Theorem 5 of the planted-recovery note](../20261221-182901-planted-recovery/proof.pdf#page=12). Neither that argument nor NP-completeness proves this average-case hypothesis.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Uniform generator, fixed wiring, true NP label | Proved | Finite fixed-tape sampler with explicit approximation | Pages 2–4 | Gate extensions and support checks | Keep |
| Hash transition | Proved | Uniform affine rows independent of records | Lemma 2 | All nonempty subsets for one to three bits | Keep |
| SAT heuristic transfer and converse inequality | Proved | Nonuniform circuits, polynomial overhead in L and size | Theorem 3 | Log-count moments under three finite channels | Keep |
| Equivalence up to exponents | Conditional | Eventual statistical lower bounds and larger size | Page 9 | Width and budget quantifiers | Keep scoped |
| Hardness of generated SAT instances | Unresolved | Distribution in equation (1) | Page 11 | No general NP-hardness transfer | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Gate clauses | Unique extension given input | Inapplicable | Inapplicable | 96 input cases | Keep |
| Affine hashing | Nonempty hashed fiber | Inapplicable | Inapplicable | 273 nonempty subsets, all hashes by row recursion | Keep |
| Smoothed dyadic channels | Ordinary and reversed public sign | Inapplicable | Inapplicable | 18 orientation and length cases with exact probabilities, floating logarithms | Keep |

[Plan and exact commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, TeX Live 2025, no seeds. The 22 records check algebra and finite cases, without extrapolating computational hardness.
