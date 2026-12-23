# Statistical Difference between future walk laws

**Verdict — promote for mathematical review.** [Theorem 1](proof.pdf) gives a sufficient average-case problem at the original polynomial size. The input is two explicit sampler descriptions. Each selects a row in a shared table, takes a listed Toffoli circuit, runs further ordinary attempts, and reports the row and the output word. The promise is the true TV distance below 1/3 or above 2/3. These are the thresholds of [Sahai and Vadhan, Section 3.1 and Theorem 3.1](https://web.cs.ucla.edu/~sahai/work/web/2003%20Publications/J.ACM2003.pdf#page=13). Completeness of the general problem does not give hardness on these instances.

* [Pages 5–7](proof.pdf#page=5) prove the forward implication without additional assumptions. Conditional entropy telescopes at a random observation time even from a nonstationary root. For a test with optimal excess e on promised instances, β² ≤ 192L(e + ε₀) + 64η. The error terms are exponentially small. A time-zero row with empty prefix deliberately embeds the [ordinary middle-position problem](../20261221-194133-middle-snapshot/proof.pdf). A true NP question on the identical table also suffices.
* [Pages 8–10](proof.pdf#page=8) prove a converse under two geometric conditions. High-probability connectivity is needed for the hybrid. Only constant probability of a long path is needed for label separation. With the conditions, the two decisions agree up to exchanging yes and no outside an exponentially small event.
* [Pages 11–12](proof.pdf#page=11) give a uniform source from the [distance note](../20261221-192529-paired-reachability/proof.pdf), and weaken the generator hypothesis to superpolynomial one-sided hardness. The underlying definition is [Tzameret and Zhang, Definitions 3.11–3.12](https://arxiv.org/pdf/2304.14700#page=17).
* [Pages 13–15](proof.pdf#page=13) give another source from 8r independent random three-literal clauses on r variables. The additional conjecture here explicitly concerns Extended Frege refutation size. The fresh-variable rule is described in the [CSE 599S notes, page 18](https://courses.cs.washington.edu/courses/cse599s/20au/notes/Proof_Complexity_Notes.pdf#page=18). A short rewrite path would give a short refutation using the [specific direct construction](../20261220-172938-additive-transport-bounds/proof.pdf#page=10). This is an author proof and the proof-size hypothesis remains open.

Neither external premise has been shown to imply computational prediction hardness. That further reduction remains open.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Close laws at a random cut | Proved | Finite Markov trajectory | Lemma 2 | 12 entropy sums | Keep |
| True SD and NP decision reductions | Proved implications | Three-snapshot comparison | Equation (4) and page 7 | Promise arithmetic and index laws | Keep |
| Converse | Conditional | Prefix properties on page 8 | Lemma 3 | Source and lag telescopes | Keep scoped |
| Random CNF path gives EF proof | Proved implication for review | Direct product-word construction | Lemma 5 | 128 bounded template tests | Review |
| Average-case EF lower bound | Conjectured | Explicit 8r clause distribution | Page 13 | No lower bound from finite checks | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Generic Markov comparison | TV and entropy at random cuts | Inapplicable | Inapplicable | 12 sums with tolerance 1e-10, 275 far triples, 16 source telescopes | Keep |
| Decision reduction | True promise | Inapplicable | Inapplicable | 18264 score tests and 120 public tables | Keep |
| Proof templates | Circuit wire values | Local identity checked | Inapplicable | 64 clauses and 64 register cases | Keep |

[Plan and exact commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, TeX Live 2025, no seeds. 40 records. The checks concern the reductions only.
