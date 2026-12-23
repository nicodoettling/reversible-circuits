# Balanced isolation of a trajectory

**Verdict — keep as a reduction for review.** [Theorem 1](proof.pdf#page=2) gives an isolation bound for every nonempty subset of D-bit strings. The probability of isolation is within 2^(-3n) of 1/J, where J is a power of two of order D+n, independently of the size of the subset. The subprobability distribution of the surviving element is correspondingly close to uniform times 1/J.

The choice of rate and a common acceptance coin make the ideal integral telescope across adjacent dyadic intervals. Finite grids and a polynomial amount of independence suffice. The proof is self-contained. Background on isolation and witness generation is available in [Valiant and Vazirani](https://ics.uci.edu/~vazirani/ValVaz.pdf) and [Bellare, Goldreich and Petrank](https://csaws.cs.technion.ac.il/~erez/Papers/bgp.pdf).

[Theorem 4](proof.pdf#page=8) applies the calculation to the complete random tape of the finite Toffoli walk. On the event of a unique solution the first bit and both ordered words have nearly the native joint law. A predictor restricted to the two words has the same optimum up to exponentially small error. Hardness for a predictor given the entire formula suffices and is a stronger premise. Its input also includes the particular public restriction. No indistinguishability claim is made about that additional information.

The formula size is polynomial in n. The unconditioned draw is efficient. Recognizing when to score an answer, or directly sampling the distribution conditioned on uniqueness, may be difficult. [Page 9](proof.pdf#page=9) gives an alternative scoring rule based on two actual SAT answers, with ties contributing zero. The [companion decision note](../20261221-184453-hashed-satisfiability/proof.pdf) uses longer instances and ordinary inverse polynomial error.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Size-independent isolation up to exponential error | Proved | Nonempty subset, fair coins | Theorem 1 | Rational integrals and finite grids | Keep |
| Limited independence construction | Proved | Polynomial evaluation cost allowed | Lemma 2 and page 5 | 704 finite table and mask cases | Keep |
| Joint law after successful isolation | Proved | Complete uniform tape | Theorem 3 | Unequal three-fiber channel | Keep |
| Native prediction transfer | Proved | Fixed tape approximation | Theorem 4 | Truth-table and tie cases | Keep |
| Prediction hardness given the full formula | Unresolved | Distribution in equation (3) | Page 10 | No computational claim from isolation | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Dyadic grid | Uniform element times nearly fixed mass | Inapplicable | Inapplicable | Eight sizes, three conditional grids | Keep |
| Table and formula syntax | Correct restrictions and score | Inapplicable | Inapplicable | All maps on two bits, all truth tables through three bits | Keep |

[Plan and exact commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, TeX Live 2025, no seeds. The 18 records are finite checks on auxiliary calculations. No empirical hardness conclusion is drawn.
