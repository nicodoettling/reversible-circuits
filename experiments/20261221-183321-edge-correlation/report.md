# Computational thresholds for edge observations

**Verdict — keep as a proof for review.** [Theorem 1](proof.pdf#page=2) gives matching orders, up to absolute constants and polynomial size changes, for the squared correlation of a one-edge circuit feature with the planted sign.

| Task | Required and sufficient scale |
|---|---|
| Detection with gap 1/3 | 1/L |
| Exact recovery with probability 2/3 | log(L)/L |

The necessity direction requires bounded posterior with a small exceptional probability, verified on [page 11](proof.pdf#page=11) for the actual stationary Toffoli walk. The graph uses the channels in [the planted recovery note](../20261221-182901-planted-recovery/proof.pdf). Width and graph size differ exponentially. A polynomial-size graph procedure induces a feature polynomial in graph size.

The key proof constructs a bounded comparison law that simultaneously matches every small one-edge test. Controlling its own correlation is essential. Graph detection uses a second moment, and exact recovery uses entropy of the index of a single flipped vertex. For sufficiency, clipping a scalar feature gives bounded second moments and enough mean separation for triangles or a matrix estimate.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Comparison law | Proved | Tail bound (1) | Lemma 2 | Four finite clipped iterations | Keep |
| Necessary scales | Proved | Same and polynomial size change | Pages 4–6 | Null second moments and single-flip laws | Keep |
| Sufficient scales | Proved | Independent edges given signs | Pages 7–10 | Triangle variances and even walk overcounts | Keep |
| Toffoli application | Proved | Uniform hidden time, full stationary endpoints | Page 11 | Conditional exponential moment | Keep |
| Computational upper bound on one-edge correlation | Unresolved | Would require a genuinely new bound | Page 12 | Statistical concentration alone is too weak | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Auxiliary finite channels | Moment and approximation identities | No gate rewrite involved | Inapplicable | 4 feature examples, 5 graph sizes, 4 closed walk counts | Keep |

[Plan and exact commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, TeX Live 2025, no seeds. The 13 records check finite identities, without empirical conclusions about computational cost.
