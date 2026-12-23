# Weak one-wayness and the hidden bit

**Verdict — keep as a reduction for review.** [Theorem 1](proof.pdf#page=1) shows that weak one-wayness of any one member of a particular family suffices for the hidden-bit bound. It accepts any valid preimage on a uniform input. Both keys are the only randomness. All outputs are endpoint pairs. The inputs have stretched-exponential length in the physical width and the output length can be m^(1+o(1)) in the input length m.

A deterministic rule expands the core of one key. Affine offsets made from its other bits ensure pairwise independence within each group. They are fresh across groups for a fixed row. The [forward argument](proof.pdf#page=5) recovers each bit of the opposite key from a weak predictor, using a midpoint threshold for unequal conditional rates and a majority over groups. The two sides need no independence from one another. The deterministic core maps are existential in the premise. No assumption concerning their individual pseudorandomness is used.

A [separate converse](proof.pdf#page=8) in a fresh random function model bounds the probability of naming either core or finding another preimage. This assumes a stronger native size bound. The proof does not transfer a random function to a public polynomial-time implementation. It does not derive this particular one-wayness assumption from the existence of arbitrary one-way functions.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Deterministic group independence | Proved | Uniform keys and independent affine groups | Lemma 2 | All offsets on four positions | Keep |
| Weak one-wayness suffices | Proved implication | A member of the specified family is weakly one-way | Theorem 3 and page 6 | Conditional means, midpoint rule and length ratios | Keep |
| Converse in the ideal model | Conditional | Larger native size, fresh oracle independent of advice | Theorem 4 | Tiny first-query and collision table | Keep scoped |
| Standard-model one-wayness | Unresolved | Specified deterministic encoding | Page 11 | No oracle instantiation theorem | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Conditional affine arrays | Pairwise uniform within a group | Inapplicable | Inapplicable | 256 offsets and 12 grouped moment laws | Keep |
| Two-sided toy, fresh tables and lengths | Correct indexing and probabilities | Inapplicable | Inapplicable | 64 inputs, 1,024 tables and keys, 4,988 width transitions | Keep |

[Plan and exact commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, TeX Live 2025, no seeds. Sixteen records. The checks concern the reduction and its auxiliary probability identities only.
