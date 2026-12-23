# Hidden pairs at the diffusive scale

**Verdict — keep as a proof for review.** [Theorem 1](proof.pdf#page=2) gives order n² separated equal pairs with conditionally independent common names. The data retain the entire iid root and schedule. Simultaneous coverage for all alphabet pairs fails with probability at most exp(−Ω(n²)). This improves the order n^(5/4) bound in the [earlier hidden-pair note](../20261221-134450-hidden-pairs/proof.pdf).

The proof follows two empty positions until their first common window. The occupied background can interact. A smooth count of one wire, controlled by a stationary reversible maximal inequality, bounds the probability of any visit to the band. The actual trajectory always uses the prescribed redraw even on failed selections. See [pages 7–12](proof.pdf#page=7) for the conditioning and the return to the exact law.

- [Theorem 5](proof.pdf#page=13) improves the erasure exponent for every bounded quadratic of all counts, with coefficients chosen by the entire root, from 31/4 to 7.
- [Theorem 6](proof.pdf#page=15) protects order n² dense modular symbols at a fixed odd prime or a balanced sum modulo an odd number up to n^(1−η). At fixed prime and sufficiently few symbols the exponential error permits an arbitrary prescribed original segment of length c n²/log n, random remaining gates and even a prescribed mark.
- Full security would still require the efficient continuation scores in [Proposition 4 of the earlier note](../20261221-134450-hidden-pairs/proof.pdf#page=12) or another argument. An order-two character is outside the modular proof.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| One repeated wire permits exact isolated insertion | Proved | At most four positive Toffolis | Lemma 2 | 1,509 ordering cases and 160 insertion fibers | Keep |
| Order n² hidden names | Proved | Stationary root and sw to T, s=floor(αn²), α small | Theorem 1 | Finite reference transitions and exit order | Keep |
| Quadratic inequality | Proved | Bounded quadratic, entire root | Theorem 5 | Recomputed variance exponents with covariance n⁻¹ | Keep |
| Dense odd sums | Proved | Column separation and preceding data as specified | Theorem 6 | Character and conditioning bounds | Keep scoped |
| Arbitrary ordered terminal observations | Unresolved | Would require a new comparison | Pages 14–16 | Continuations are not closed | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Local insertion | Fixed-product redraw | Exact Boolean polynomial products | Inapplicable | q from 1 to 4, every collision pattern through one repeated incidence | Keep |
| Reference chain | Uniform holes and iid occupied letters | Occupied products preserved by each redraw | Inapplicable | 3,726 states across four chains, 61,614 positive entries, detailed balance and maximal moments | Keep |
| First meeting | Nonadjacent start, hit before exit | Position process only | Inapplicable | Three exact horizon recursions, displacement variance 20/(B−3) | Keep |

[Plan and reproduction commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, pdfTeX from TeX Live 2025, no seed. The checker uses the three-wire signature from the neighboring unmarked-clock directory. The 12 exact records verify controls, with no asymptotic inference from the finite results.
