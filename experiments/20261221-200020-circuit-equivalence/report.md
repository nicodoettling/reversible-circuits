# From local rewrites to ordinary circuit equivalence

**Verdict — promote for mathematical review.** Start with [the 13-page proof](proof.pdf) or go directly to the [sampler](proof.pdf#page=3). The [file inventory and reading guide](files.md) covers the related investigations. These are author arguments, pending independent proof review.

## The assumption I would prioritize

Given both complete length-M gate lists drawn as on pages 3–5, decide whether they agree on every physical input. The two labels are exactly balanced. Require success at most 1/2 + 2^(-n^γ) for some fixed positive γ and all polynomial-size nonuniform classical circuits eventually at the even widths. The time is the original T=M³.

* **Equal.** Draw a uniform X and run the ordinary walk for T attempts to obtain Y.
* **Unequal.** Use the product of X to choose one of four disjoint families of windows and redraw it. Free space by collecting adjacent equal pairs. Insert a short nonidentity word for a satisfiable statement about a smaller ordinary walk, then run T attempts. The fallback changes one gate before the walk, so the two products always differ. No flags or marks are public.

The critical observation is that replacing one selected window before a full redraw has no effect on the unequal branch. Wire renaming lets a test see any window with positive constant probability. This converts the new premise to the original B, with **β ≤ 512e + exp(−Ω(n))** in [Proposition 2](proof.pdf#page=6), where e is excess over 1/2. No assumption on the difficulty of the smaller statement is used for this implication.

## Which implication is still missing?

The [reverse direction](proof.pdf#page=9) uses B twice, at a smaller width and at the actual width. It also uses [the direct 3-CNF construction](../20261220-172938-additive-transport-bounds/proof.pdf#page=10) and the assumption that no nondeterministic polynomial-time algorithm decides 3-CNF unsatisfiability correctly at every input on infinitely many lengths. Under ordinary NP ≠ coNP only intervals of widths are obtained by this proof.

A [second version](proof.pdf#page=11) replaces the smaller walk with membership in the range of a quantitative pseudorandom generator. That generator justifies changing planted targets to uniform ones. Comparing the resulting compiled identity to equal pairs still uses B. **Neither the generator nor a worst-case lower bound by itself has been shown to imply full-exposure security.** The later route to iO uses the separate chosen-edge and general Boolean path results in [Section 53](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex).

The [oracle theorem](proof.pdf#page=12) gives unconditional evidence with restricted access. Even with X fully visible, q adaptive forward or inverse queries to Y have gap at most q 2^(-t) + exp(−n/4), where t is the inner width. It does not apply when the second gate list is exposed.

## Other results worth reading

1. [Hidden middle snapshot](../20261221-194133-middle-snapshot/proof.pdf) gives the simplest exact reformulation without extra premises. Shuffle the observations at 0,T,2T. The optimal excess e over 1/3 satisfies β² ≤ 96e and e ≤ 2Tβ/3 with polynomial overhead.
2. [Proof search on ordinary trajectories](../20261221-195504-stationary-proof-search/proof.pdf#page=12) gives a worst-case consequence of B. Under the stated additional inputs the tape-to-endpoints map is one-way. The converse needs extra observations, and uses a larger input scale.
3. [Statistical Difference](../20261221-194801-statistical-difference/proof.pdf) gives a distribution of sampler descriptions with the true close-versus-far promise of [Sahai and Vadhan, Section 3.1 and Theorem 3.1](https://web.cs.ucla.edu/~sahai/work/web/2003%20Publications/J.ACM2003.pdf#page=13). [The distance note](../20261221-192529-paired-reachability/proof.pdf#page=8) derives long paths under the [demi-bit conjecture](https://arxiv.org/pdf/2304.14700#page=17). The geometric and computational claims are distinct.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Balanced exact labels | Proved | Elementary gate semantics | Pages 3–5 | Actual word computations with arbitrary dirty registers | Keep |
| Equivalence hardness implies B | Proved implication | Specified distribution and quantitative premise | Proposition 2 | Alignment and phase cancellation in the proof-search note | Keep |
| Reverse for smaller walk | Conditional | B, direct construction and almost-everywhere hypothesis | Pages 7–10 | Two distinct uses of B and nested sizes | Review |
| Reverse via range membership | Conditional | B, direct construction and quantitative generator | Proposition 5 | Image counting including collisions | Keep scoped |
| Oracle-only evidence | Proved | Syntax of Y withheld | Proposition 6 | Adaptive forward and inverse cases | Keep scoped |
| Derive B from independent assumptions | Unresolved | No such reduction established | Page 13 | Remaining identity comparison identified | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Product word | Exact SAT-controlled action | Checked on all register settings via linear action | Inapplicable | 1184 base assignments and all signed two-variable clauses | Keep |
| Fallback and oracle | True gap with restricted observations | Unequal by design | Inapplicable | 3240 fallback words and 960 adaptive query settings | Keep |
| Branch and width accounting | Nested reduction | Inapplicable | Inapplicable | 2197 hybrid calculations, six scale choices | Keep |

[Plan and exact commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, TeX Live 2025, no seeds. 29 records. The checks exercise identities and parameter accounting. They do not measure asymptotic computational hardness.
