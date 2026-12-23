# Worst-case unique witnesses and Assumption B

**Verdict — promote for mathematical review.** [Theorem 2](proof.pdf#page=7) connects the original marked experiment to a worst-case prediction problem at polynomial circuit size in the physical width. Give an algorithm a Boolean circuit with a unique satisfying assignment, one requested coordinate and one independent endpoint record for every bit of the assignment. The record is sampled conditional on that bit by the [alternating-sign rule](../20261221-190306-unmarked-bit/proof.pdf#page=2).

If every polynomial-size randomized nonuniform algorithm has some promised circuit and position at each sufficiently large even width with success at most 1/2 plus a stretched-exponentially small term, B follows. A calibrated one-record predictor would work on every promised circuit and position. The [converse](proof.pdf#page=6) additionally assumes an explicit almost-everywhere nonuniform stretched-exponential circuit-SAT size lower bound. The proof of the required isolation argument follows [Valiant and Vazirani](https://ics.uci.edu/~vazirani/ValVaz.pdf) and is included with its quantitative costs.

**Open.** Hardness on an ordinary formula does not by itself prove hardness with these independent witness-dependent observations. [Proposition 3](proof.pdf#page=8) gives one possible separate list construction obligation. It allows subexponential size, many possible strings and a sublinear number of mistakes. [Page 11](proof.pdf#page=11) gives a proved statistical bound for arbitrary assisted algorithms, of order n^(-11/2). This is insufficient at the target precision. [Page 10](proof.pdf#page=10) gives a constant-error search version at a larger size.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Weak prediction transfer | Proved | Single-record equivalence and nonuniform randomized size | Theorem 1 | Conditional success calibration and product laws | Keep |
| Plain worst-case SAT reduction | Proved | Upper bound on input gate count | Pages 5–6 | All small truth sets and verification | Keep |
| Equivalence with B | Conditional converse | Equation (4) only in reverse | Theorem 2 | Exponent and width accounting | Keep scoped |
| List property suffices | Proved implication | Equation (4) and property on page 8 | Proposition 3 | Ball count and common coin fixing | Keep scoped |
| Statistical replacement | Proved | Independent records conditional on assignment | Page 11 | Exact product second moments | Keep |
| Assisted lower bound or list construction | Unresolved | Specific witness encoding | Page 12 | No elimination from bare SAT hardness | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Calibrated test | Equal guarantees for both conditional labels | Inapplicable | Inapplicable | 222 ordered dyadic cases | Keep |
| Affine isolation | Unique satisfying assignment and sound verification | Inapplicable | Inapplicable | All 276 truth sets through three inputs | Keep |
| Product law | Uniform independent replacement | Inapplicable | Inapplicable | Twelve asymmetric, identical and disjoint channel cases | Keep |

[Plan and exact commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, TeX Live 2025, no seeds. Twenty records verify finite identities. No production sampler was changed and no asymptotic hardness inference is made from the checks.
