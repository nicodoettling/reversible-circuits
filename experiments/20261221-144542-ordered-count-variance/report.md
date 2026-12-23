# Two-block variance with most ordered letters and all counts

**Verdict — keep as a proof for review.** [Theorem 1](proof.pdf#page=3) proves the relative margin in [equation (1)](../20261220-194943-relative-variance/proof.pdf#page=2) up to stretched-exponential additive error for a new class of arbitrary bounded scores.

- Any fixed function of all exact terminal counts has all-root inequality A ≤ (1−c n^(−5/2))B without additive error. Counts may be specified separately on intervals of length at least 4d. No variance cutoff is needed.
- Omit the first slot of each fixed cluster of approximately r=n^δ letters from the ordered observation, keeping its count. The other slots can all be read in order. At δ=1/14 the proved margin is c n^(−83/28), above n⁻³ eventually. The error is exp(−Ω(r log n)) before restriction to the good roots. The corresponding last-window coefficient also clears n⁻⁶.
- [Proposition 7 and Lemma 8](proof.pdf#page=13) allow the score to depend on a prescribed Θ(M)-bit observation of the original word. The proof uses two conditionally independent paths from that word to handle the squared mean. Exposing just one midpoint does not justify this replacement.

The spectral identity B−A = ‖(I−K^(2b))f‖² converts the fixed-layer estimate for counts to a stronger two-block margin. In the ordering comparison auxiliary permutations of hidden positions preserve the score. Only actual disjoint-wire swaps are charged to the physical redraws. A proof for arbitrary use of both ordered words and for all continuation scores is still missing.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Spectral transfer | Proved | Score fixed independently of root | Lemma 2 and Proposition 3 | Direct conditional variances and 192 comparisons | Keep |
| Count margin | Proved | Fixed-layer estimate of Lemma 6 in the exact count note | Pages 4–5 | Exponent and stationary norm identities | Keep |
| Ordered disclosure | Proved | One hidden location per prescribed cluster, bounded score | Lemmas 4–6 | 3,836 helper paths, 40,320 permutations | Keep |
| Root observation | Proved | Common first centers and distance of the prescribed binary columns | Proposition 7 and Lemma 8 | Two-midpoint expansion | Keep scoped |
| Full equation (1) | Unresolved | Would require arbitrary dependence on the two words | Page 16 | Continuations outside the class | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Fixed disjoint layers | Stationary squared norm inequalities | Native three-wire products preserved | Inapplicable | Lengths 4, 5, 6, 8 and times 1–3 | Keep |
| Auxiliary routing | Position comparisons only | Physical swaps involve disjoint wires, hidden permutations only preserve the score | Inapplicable | 194,224 elementary operations and all permutations of eight slots | Keep |

[Plan and reproduction commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, pdfTeX from TeX Live 2025. All inputs fixed or exhaustive, no seeds. The checker uses the adjacent unmarked-clock kernel class. The 14 records are independent finite controls. No production sampler was changed.
