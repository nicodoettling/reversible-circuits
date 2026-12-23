# One hard pair and an ordinary one-way function

**Verdict — promote for mathematical review.** [Theorem 1](proof.pdf) uses an explicit deterministic length-preserving function with uniform input and any preimage accepted. It uses no external generator, oracle, hard formula or hash family. The data are triples consisting of two random starts differing in a short prefix and a release from one of them, together with additional independent clock pairs for the input bits. There is a rare second encoding in which any preimage of the first collection suffices to reproduce the additional data.

* [Page 5](proof.pdf#page=5) proves that ordinary weak one-wayness for one choice of δ implies B and its larger-size version. The reduction uses [the clock inequality](../20261221-191546-clock-inversion/proof.pdf#page=4). The inversion instance has length N = n 2^floor(n^δ).
* [Pages 6–8](proof.pdf#page=6) prove a conditional worst-case to average-case step. Under B at stretched-exponential circuit size one hard connected prefix pair per width implies strong one-wayness. The pair must require more than 2T edits on every common suffix. The probability of that exact ordered pair is N^(-o(1)), enough across N^(1/4) independent blocks. The proof averages over the binomial number of such blocks. The inverter can process the whole input jointly.
* [Page 9](proof.pdf#page=9) derives the worst-case condition from an almost-everywhere nondeterministic lower bound for 3-CNF unsatisfiability, or from the demi-bit conjecture, using the earlier [direct 3-CNF construction](../20261220-172938-additive-transport-bounds/proof.pdf#page=10). NP ≠ coNP gives intervals of widths only.

**Unresolved.** Neither proof length nor generic one-way functions alone supply the computational claim. Inversion hardness with the additional observations remains the sufficient premise. This formulation trades a larger input scale for ordinary weak one-wayness.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Weak one-wayness implies B | Proved implication | Earlier clock inequality | Page 5 | Time telescope and thresholds | Keep |
| Strong inversion bound from one pair | Conditional | Larger B and one far pair per width | Proposition 3 and equation (9) | Joint decision optima and arbitrary openings | Keep scoped |
| Worst-case lower bound supplies pair | Conditional | Earlier direct construction, almost-everywhere nondeterministic hardness | Page 9 | Width interval and padding arithmetic | Review scope |
| Inversion hardness from proof length alone | Unresolved | No independent bridge | Page 10 | Identification of the computational factor | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Designated pairs | Bound on recovery in all blocks | Inapplicable | Inapplicable | Four line graphs, 24 products with exact best joint guessing probabilities | Keep |
| Two encodings | Any-preimage equivalence | Inapplicable | Inapplicable | 3072 checks, four padding scales, three large-width estimates, four lag telescopes | Keep |

[Plan and exact commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, TeX Live 2025, no seeds. 42 records. The checks concern reductions only. There was no change to the production sampler.
