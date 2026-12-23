# Distance between equivalent circuits

**Verdict — promote for mathematical review.** [Theorem 1](proof.pdf) gives a sufficient average-case NP problem at the original polynomial budget and horizon. The input is two length-2M words. Decide whether their true four-slot rewrite distance is at most 2T. The verifier may edit across the join. The [distribution](proof.pdf#page=3) deliberately correlates a choice of short prefix in the first half with a forced redraw in the second. The reduction depends on this distribution.

* [Page 4](proof.pdf#page=4) gives β ≤ 4e + 2w/dⁿ for the actual decision, with an additional negligible finite-tape cost. No assumption on the prefix pair is necessary. A constant YES predictor accounts for any unintended overlap.
* [Pages 8–11](proof.pdf#page=8) give a uniform source of short connected prefixes at stretched-exponential distance even with an arbitrary common suffix. The two inputs are Rudich's demi-bit conjecture and [Proposition 7 in the earlier 3-CNF construction](../20261220-172938-additive-transport-bounds/proof.pdf#page=10). The sampler does not know a hard circuit. It uses a sparse NP set covering the images of every sufficiently short circuit on many independent seeds. The conjecture excludes short certificates on typical strings. The source has a stretched-exponentially small exceptional set. Fixing good pairs nonuniformly removes the exception.
* [Page 7](proof.pdf#page=7) then gives the converse at the original size, with a decrease of the exponent. The demi-bit premise proves separation of distances. Ordinary computational prediction remains open.
* [Pages 13–16](proof.pdf#page=13) give an all-width existential signal, a concrete one-way function implied by B and those two inputs, and a sufficient inversion assumption when the function reveals extra ordinary walks. This last equivalence needs B at larger circuit size.

The external premise and the specialization of the existential prefix argument are from [Tzameret and Zhang, Definitions 3.11–3.12 and Theorem 4.2](https://arxiv.org/pdf/2304.14700#page=17). The proof includes the quantitative version with free tail and a check of the circuit budget. The project-specific numerical regime is [Section 53](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex). Any implication to iO still uses its separate Boolean path argument.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Hard true decision implies B | Proved implication | Distribution on page 3 | Proposition 2 | 480 comparisons including unintended overlap | Keep |
| Reverse bound | Proved implication | Probability of bad prefixes | Propositions 4–5 | Fixed-edge projection and full graph check | Keep |
| Uniform far prefixes | Conditional | Demi-bit conjecture and earlier direct construction | Proposition 7 | Product range and exponent checks | Review dependency |
| Signal at all large widths | Conditional | Same two inputs | Equation (7) | Edge cancellation verified separately | Keep scoped |
| One-way function from first half | Conditional | B and same two inputs | Proposition 8 | Wrong-bit preimages excluded by distance | Keep scoped |
| Converse via larger function | Conditional | Larger size for reverse, clock comparison | Proposition 9 | Quantifier and exponent audit | Keep scoped |
| Ordinary prediction hardness from demi-bits alone | Unresolved | No such implication proved | Last page | One-sided premise only | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Concatenation | Full Toffoli rewrite graph | All products preserved | Inapplicable | 273375 ordered edits with self and 455625 joined two-step paths. 100602 cross-cut edits change the first product. | Keep |
| Prefix reduction | Conditional redraw | Preserved | Inapplicable | 2025 edges at each of three times | Keep |
| One-sided transfer | Product images and universal union | Inapplicable | Inapplicable | 16452 acceptance sets, six image unions and twelve exponent choices | Keep |

[Plan and exact commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, TeX Live 2025, no seeds. 32 records. The checker uses the earlier unmarked-clock kernel class. No production sampler was changed. The finite controls check identities and give no asymptotic hardness inference.
