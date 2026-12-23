# Information on long intervals of widths

**Verdict — promote for mathematical review.** [Theorem 1](proof.pdf#page=1) establishes a statistical lower bound throughout arbitrarily large polynomial intervals of widths. The hypothesis is NP ≠ coNP together with [Proposition 7 of the earlier direct 3-CNF construction](../20261220-172938-additive-transport-bounds/proof.pdf#page=10). This argument does not invoke the general Boolean path compiler.

For any fixed 0<ξ<1 and A>1 there are arbitrarily large N such that for every even n in [N,N^A] both the marked gap and the [alternating bit](../20261221-190306-unmarked-bit/proof.pdf) have excess above 2^(-n^ξ) in the existential test class. A test accepts if a polynomial-size certificate exists and may have polynomial advice. A padded reachability predicate exhibits the gap. Passing through the signed identities uses two positive predicates and an averaging argument. No closure of NP under complement is assumed.

[Page 7](proof.pdf#page=7) applies the information condition to the [native base function](../20261221-185727-one-way-leakage/proof.pdf#page=10) using the new alternating channel. The computational assumption at a larger budget is still required. The worst-case input supplies statistical information and does not prove a computational lower bound. Infinitely many intervals need not cover every large width.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Intervals with no short path | Conditional | Earlier 3-CNF Proposition 7 and NP ≠ coNP | Page 3 | Parameter and verifier checks | Keep scoped |
| Fixed-prefix reachability gap | Proved implication | Long connected path but no short padded path | Equation (2) | Three exact native kernels and path telescopes | Keep |
| Existential test transfer | Proved | Signed insertion and wire symmetry | Pages 5–6 | Two positive filter calculation | Keep |
| Native function one-wayness on intervals | Conditional | Additional computational upper bound at larger size | Page 7 | Information exponent accounting | Keep scoped |
| Lower bound for ordinary predictors | Unresolved | No independent reduction yet | Page 8 | Certificate existence alone cannot supply it | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Suffix and redraw comparison | Fixed prefix at common product | All full products preserved | Inapplicable | 675 ordered pairs at each of three times, 243 three-wire words | Keep |
| Auxiliary path and sign formulas | Telescope and positive test extraction | Inapplicable | Inapplicable | Seven paths, four Walsh dimensions and nine interval choices | Keep |

[Plan and exact commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, TeX Live 2025, no seeds. Twenty-three records. The checker uses the adjacent unmarked-clock kernel class. No production sampler was changed and no empirical hardness conclusion is drawn.
