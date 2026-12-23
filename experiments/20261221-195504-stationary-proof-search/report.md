# Two unmarked words and ordinary walk inversion

**Verdict — promote for mathematical review.** [Theorems 1–2](proof.pdf) use a single ordinary stationary pair as the positive source at exactly the original horizon.

* [Pages 4–6](proof.pdf#page=4) prove equivalence of B with a two-word experiment. Use the first two bits of the image of the all-ones input to choose one of four disjoint families of windows. Redraw every window of that family before the ordinary walk. There is no public mark. The resulting source is constant under any one selected redraw. This also applies after any further transformation of that source.
* [Pages 7–9](proof.pdf#page=7) show how to free space in a typical uniform word by moving equal adjacent pairs. A record of their locations and values lets each path step be compared at the correct probability, even when the selection depends on the other letters. The logarithm of the cost is O(l log n) for l prefix letters.
* [Pages 10–11](proof.pdf#page=10) give a uniform distribution for actual bounded rewrite distance. The sufficient implication toward B needs no external proof lower bound. The converse uses the [direct construction](../20261220-172938-additive-transport-bounds/proof.pdf#page=10) and the explicit Extended Frege conjecture on random formulas. See also [the refutation proof](../20261221-194801-statistical-difference/proof.pdf#page=14).
* [Pages 12–13](proof.pdf#page=12) give the worst-case consequence. Under B, the direct construction and an almost-everywhere nondeterministic worst-case hypothesis, efficient search for a certificate in **any fixed sound polynomial-time verifier of equal products** succeeds only with stretched-exponentially small probability on an ordinary stationary pair. For plain NP ≠ coNP the conclusion holds on arbitrarily large polynomial intervals. The ordinary walk-tape map is one-way under the eventual hypotheses.
* [Pages 14–15](proof.pdf#page=14) show how assisted search hardness would suffice for B. Additional independently shuffled triples encode bits of the original walk tape. The instance is stretched-exponential in the width.

The first two implications are direct probability and symmetry calculations. Proof search hardness without the supplementary observations has not been shown sufficient for B. No unconditional computational lower bound is claimed.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Product-based alignment transfer | Proved | iid root and symmetry | Equations (2)–(3) | All small Toffoli weight moves and signed orbit averages | Keep |
| Equal-pair extraction | Proved | Connected prefix for the hybrid | Lemma 5 | 31239 local moves, metadata and cancellation controls | Keep |
| Two-word decision comparison | Proved implications | Geometric errors for reverse only | Equations (7)–(8) | Path thresholds checked | Keep |
| Ordinary search and inversion | Conditional | B, direct construction and scoped worst-case assumption | Proposition 6 | Soundness via common suffix, no prover in the verifier | Keep scoped |
| Assisted path search implies B | Proved implication | Earlier middle-position statement | Theorem 7 | Budget and copy encoding | Review |
| Unassisted inversion implies B | Unresolved | No such implication | Page 16 | Observation loss | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Alignment and relabeling | Uniform stationary Toffoli words | All full products preserved | Inapplicable | All input weights on 3–9 wires, length 4–6 on three wires, six signed comparisons | Keep |
| Extraction | Ordered remainder | Products checked | Inapplicable | All three-wire words of lengths 5–9, 162 weighted cancellation cases | Keep |
| Parameters | Distance and exponent accounting | Inapplicable | Inapplicable | Three scales and three threshold boundaries | Keep |

[Plan and exact commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, TeX Live 2025, no seeds. 38 records. The checker uses the earlier unmarked-clock kernel class. The finite controls check the proof identities only.
