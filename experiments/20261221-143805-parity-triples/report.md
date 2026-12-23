# Parity of all gate counts

**Verdict — keep as a proof for review.** [Theorem 1](proof.pdf#page=2) gives the full public starting word and schedule to an arbitrary observer, and protects order n/log n suitably separated binary sums of the complete terminal histogram. A fixed balanced subset gives error exp(−Ω(n/log n)). The choice may depend on the public data within a predetermined family subject to the size bound in equation (2).

The switch ABA ↔ A′C A′ changes a binary sum when B and C have different binary weights. Its two positions on either side cannot simply pass the middle gate. [Lemma 2](proof.pdf#page=4) proves their order is forced until all three meet. The two gaps give a logarithmic return bound by an elementary grid flow. Conditional on the entire position trajectory, a maximal inequality for a deterministic sequence of projections controls the occupied letters. The hidden choices then give exact conditional uniformity when their binary changes span the observation space.

- [Pages 15–16](proof.pdf#page=15) give the marked comparison and the two-block relative variance bound for arbitrary postprocessing, including arbitrarily small variances.
- [Theorem 6](proof.pdf#page=16) combines this result with the [independent equal pairs](../20261221-143057-diffusive-hidden-pairs/proof.pdf). For powers of two up to √n the same order n/log n symbols is allowed. The binary reductions need the family restriction. Higher digits of the columns may depend on the entire root.
- A bound for fixed parities, including a bounded family selected by the root, leaves open unrestricted adaptive masks, single rare gates and the entire terminal word.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Order of two interacting marks is forced | Proved | Disjoint auxiliary gates as specified | Lemma 2 | Target-order search on 10 wires | Keep |
| Meeting with controlled two-mark visits | Proved | Uniform band start and interval list counts | Lemmas 3–4 | Grid flow, return and reversal recursions | Keep |
| Conditional energy estimate | Proved | Fixed sequence of product projections | Lemma 5 and page 11 | 30,375 pairs | Keep |
| Binary observation security | Proved | Fixed family and separation | Theorem 1 | Pattern enumeration and bit cancellation | Keep scoped |
| Even moduli | Proved | Both separation conditions, diffusive pair theorem | Theorem 6 | Character reduction by division on even residues | Keep scoped |
| Full observation | Unresolved | Would require a different estimate | Page 17 | Limited number of exposed choices | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Three-letter switches | Same product | All 8,016 patterns in dimensions 4, 5, 7 and 9 | Inapplicable | Involution, neighbor weights, binary cancellation | Keep |
| Two interacting marks | Uniform insertion | Exactly 12 representatives per order | Inapplicable | 5,616 control checks, two products on 10 wires | Keep |
| Marked positions | Stopped grid calculation | Auxiliary position process | Inapplicable | 1,417 transitions, 31 flow levels, 3 graded prefix recursions | Keep |

[Plan and reproduction commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, pdfTeX from TeX Live 2025. All data fixed or exhaustive. The checker uses the adjacent unmarked-clock kernel class. During development the target-order enumeration listed the earliest applied gate first. Reversing the recovered list before comparing with the rightmost-first word convention corrected this test. All 11 records pass. The asymptotic statements rest on the proof.
