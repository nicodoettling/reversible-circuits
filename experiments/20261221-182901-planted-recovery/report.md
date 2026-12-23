# Planted recovery from whole circuits

**Verdict — keep as a reduction for review.** [Theorem 2](proof.pdf#page=7) replaces a small prediction advantage by a constant-success exact recovery question. [Theorem 5](proof.pdf#page=12) separates computational recovery from information availability under a stated worst-case assumption.

Draw L=2^floor(n^δ) independent binary vertex labels. The observation on each pair of vertices is a fresh ordinary Toffoli walk with both full endpoint words visible, conditioned on the hidden color of a uniform attempt equaling the product of those labels. The public edge law is sampled exactly by choosing a uniform time and using a uniform start of the prescribed color there, even on holds. Every forest has the independent null law. The block model is related to [Jog and Loh](https://arxiv.org/abs/1509.06418), with a growing alphabet of succinctly generated edge observations. The analysis is self-contained and does not assume a generic hardness conjecture about weighted graphs.

If either exact recovery with probability 2/3 or planted detection with gap 1/3 requires superpolynomial size in L eventually, the single-edge prediction excess at polynomial width size is stretched-exponentially small. The [binary reduction](../20261221-145212-hidden-attempt/proof.pdf#page=21) gives the marked bound for a longer polynomial walk, and the [separate compilation theorem](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex) would give iO. This sufficient assumption is stronger in circuit budget than the original.

Given the compilation theorem, NP ≠ coNP makes the graph recoverable with unlimited computation at infinitely many widths. A stronger almost-everywhere separation gives all sufficiently large widths. These conditional results do not prove the computational cost of recovery. The gap between single-edge and many-edge hardness, including the loss in size, is explicit in Theorem 3 and Theorem 4.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Forest independence and exact sampler | Proved | iid signs and ordinary walk | Pages 2–3 | Three-wire conditional channel and finite forest laws | Keep |
| Weak one-edge prediction implies exact recovery | Proved | L times squared advantage at least C log L | Theorem 1 | Conditional centered moments and spectral bounds | Keep |
| Constant-success hardness implies marked security | Conditional | Named graph premise, earlier temporal reduction | Theorem 2 | Exponent comparison | Keep scoped |
| One-edge feature from recovery | Proved | Nonuniform circuits, larger size | Theorem 4 | Derivative and projection identities | Keep |
| Information at infinitely many widths | Conditional | NP ≠ coNP, Boolean compiler and temporal reduction | Theorem 5 | Padding exponents and soundness quantifiers | Keep scoped |
| Computational recovery hardness | Unresolved | Distribution depends on native walk | Page 14 | No standard independent lower bound used | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Two-color finite analog | Conditional endpoint law | Native product preserved | Inapplicable | All 243 words on three wires and five slots, four times | Keep |
| Graph channel | Conditional sign products | Auxiliary signs only | Inapplicable | Twelve graph laws, 24 path moments and 90 derivative cases | Keep |

[Plan and exact commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, TeX Live 2025, no seeds. The checker uses the adjacent unmarked-clock kernel class. The 21 records are algebraic checks, without inference of asymptotic hardness.
