# A hidden phase in the ordinary walk

**Verdict — keep as a reduction for review.** Start with [the binary version on page 21](proof.pdf#page=21) if the goal is a conditional route to iO. For the original release time use [Theorem 5 on page 8](proof.pdf#page=8).

Run the ordinary stationary positive-Toffoli walk, with no change of rates or choice of public window. Give the observer the complete original and terminal words. At every attempt draw a location even on a hold.

1. For the binary question, color starts whose residues modulo eight are 2, 3, 4, 5 positive and all others negative. Predict the color at a secret uniform attempt. This is a fair bit. A stretched-exponential bound on the excess over chance for polynomial-size circuits implies the marked comparison at a longer polynomial horizon, by Theorem 10. Only a single correlation with the signed fraction of attempted locations is needed. The horizon bound has a large degree from a conservative seven-slot component estimate.
2. For the prescribed horizon T=M³, pick two different secret times and ask for the start modulo four at the earlier time. Page 3 gives the small balancing adjustment for equal class probabilities. Theorem 5 bounds the marked gap at T by a polynomial times the excess over 1/4 plus exp(−Ω(n)). The proof uses time reversal, phase commutation, binomial smoothing and interpolation in the exponent. The circuit overhead remains polynomial.
3. [Theorem 9](proof.pdf#page=17) shows the converse for adaptive queries to genuine schedule locations and hold bits with a longer horizon. It does not expose ranks.

**Unresolved.** These are average-case prediction reductions. They give no independent proof of the required prediction bound for full endpoints. The separate Boolean compiler and path theorem in [Section 53](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex) remain dependencies of the iO conclusion. Page 19 gives restricted observation cases. No implication from worst-case coNP hardness alone is claimed.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Triangular time isolates an initial phase change | Proved | Stationary symmetric updates | Lemma 2 | Native matrix differences with nonzero commutators | Keep |
| Same-time four-way reduction | Proved | Earlier of two indices, fixed T | Theorem 5 | Taylor, Lagrange and finite operator identities | Keep |
| Uniform-time reduction and adaptive converse | Proved | Longer polynomial horizon | Theorems 7 and 9 | Commutator and 2,496 query partitions | Keep |
| One fair bit suffices | Proved reduction | Polynomial horizon allowance | Theorem 10 | Color runs, components and conditional counts | Keep |
| General prediction bound | Unresolved | Would require a bound on equation (11) for all efficient tests | Page 25 | Restricted observation results only | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Triangular and uniform schedule averages | Signed operator identities | Fixed-product redraws | Inapplicable | Four native cells of sizes 3, 15, 45, 483 | Keep |
| Color restriction | Uniform within each local component | Three-wire products verified | Inapplicable | All local words of lengths 4–7, five color horizons including width 26 | Keep |
| Temporal interpolation | Coefficient bounds | Algebra only | Inapplicable | 1,708 Lagrange moment checks, 1,200 Taylor identities, six binomial horizons | Keep |

[Plan and exact commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, pdfTeX from TeX Live 2025, no seeds. The checker uses the adjacent unmarked-clock kernel class. The 29 records check identities, without estimating prediction hardness.
