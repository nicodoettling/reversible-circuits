# One fair bit at exactly the marked horizon

**Verdict — promote for mathematical review.** [Theorem 1](proof.pdf#page=1) gives a two-way polynomial-loss comparison with Assumption B at precisely T=M³. No horizon change or four-way output is needed. This concerns a new sign. The [older eight-periodic color](../20261221-145212-hidden-attempt/proof.pdf#page=21) retains its longer-horizon guarantee.

At a uniform private zero-based time take the product of the lazy sign, the alternating sign of the time and a Walsh character of the window start. The character is chosen by ranking the first five distinct targets in the initial word. The only observations are the two full endpoint words. Redrawing the same four letters still counts as a redraw.

Random wire relabeling and orthogonality separate all marked starts [on page 5](proof.pdf#page=5). For a fixed mark the odd horizon gives an anticommutator with no interior terms. Idempotence of the redraw projection recovers the first update [on page 6](proof.pdf#page=6). The reverse comparison uses a finite expansion with signed simulation cost one and an exponentially small remainder [on pages 7–8](proof.pdf#page=7). No global mixing estimate or independence of the selector and the final word is used.

The [inversion consequence](proof.pdf#page=9) replaces the observation channel in the [one-wayness note](../20261221-185727-one-way-leakage/proof.pdf). One specified weak one-wayness assumption suffices for the exact manuscript B. Its standard-model converse has a stronger circuit-size requirement in n. Ordinary existence of one-way functions alone does not establish this assumption. The Boolean compiler of [Section 53](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex) remains separate.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Per-mark recovery by relabeling | Proved | Uniform word and permutation symmetry | Lemma 2 | Three exact permutation orbits and all Walsh products | Keep |
| Alternating identity at T | Proved | Odd horizon, projection redraws | Lemma 3 | Noncommuting projections and even boundary | Keep |
| Reverse comparison | Proved | Lazy kernel, same horizon | Equations (8)–(11) | 216 series identities and 56 smoothing cases | Keep |
| Preimage hardness implies manuscript B | Conditional | The specific hypothesis on page 9 | Quantitative bound there | Conditional sampling and budget accounting | Keep scoped |
| Independent lower bound | Unresolved | Full endpoints | Page 12 | No implication from mere existence of one-way functions | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Alternating operator | Two boundary terms | Inapplicable | Inapplicable | Nine times, two noncommuting projections, even-time control | Keep |
| Three-wire toy conditional sampler | Correct public pair at prescribed sign | Every window product preserved | Inapplicable | All 243 words for a fixed test, times 1,2,3,5, both sign rows | Keep |
| Wire relabeling | Orthogonality after rank cutoff | Relabeling conjugates products | Inapplicable | Five, six and seven names | Keep |

[Plan and exact commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, TeX Live 2025, no seeds. The checker uses the adjacent unmarked-clock kernel class. Twenty-four records verify algebra and model conventions. No asymptotic hardness inference is made from the checks.
