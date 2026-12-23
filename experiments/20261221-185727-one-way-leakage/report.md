# One-wayness with independent leakage

**Verdict — promote for mathematical review.** [Theorem 2](proof.pdf#page=5) reduces the binary walk premise to weak one-wayness of a single deterministic function. [Theorem 4](proof.pdf#page=8) gives a standard-model converse for every weakly one-way base function at an explicitly larger native circuit budget. [Theorem 6](proof.pdf#page=12) supplies a particular base function made entirely of the native sampler and binary linear maps, under a separate statistical condition for the converse.

Let L=n 2^floor(n^δ) and m=L⁸. A uniform m-bit key x is mapped to a public image h(x). Give the observer L full endpoint pairs per bit, sampled independently conditional on that bit, and ask for **any** valid preimage of h(x). If every nonuniform polynomial-size observer fails with probability at least L^(-c) for some c>0 then the native prediction excess is at most the finite-sampler error plus sqrt((8+c) ln L/(2L)). This is sufficient for the [longer-horizon marked theorem](../20261221-145212-hidden-attempt/proof.pdf#page=21). The [compiler](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex) remains a separate dependency.

The [second input encoding](proof.pdf#page=6) makes this game equivalent to ordinary weak one-wayness on uniform inputs. It lets anyone with a correct key answer construct a preimage without reconstructing the sampler's original tapes. The proof does not idealize a public random function. The game is efficiently sampled and checked.

The converse uses stretched-exponential circuit size in n. At that size and accuracy, the binary hypothesis preserves one-wayness of every existing base function for sufficiently small δ. The specific base function in equation (7) needs a statistical separation condition in the converse. With the compiler and NP ≠ coNP it holds infinitely often by [the planted-recovery note](../20261221-182901-planted-recovery/proof.pdf#page=12). The stronger eventual condition is stated on page 14. No such condition is required for the forward implication.

**Open.** Show one base function retains weak one-wayness with the indicated observations, or establish ordinary weak one-wayness for the complete function in equations (5) and (7). Merely assuming an unrelated one-way function exists leaves the preservation step open. The result is a reduction to a concrete inversion problem and gives no unconditional inversion lower bound.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Recovery and one-record hybrid | Proved | iid records given key, nonuniform size | Theorem 1 | Asymmetric, identical and disjoint channels | Keep |
| Weak failure implies the binary bound | Proved implication | Equation (2) | Theorem 2 | Exponent comparison | Keep |
| Ordinary inversion and arbitrary lengths | Proved | Alternative encoding and length tags | Proposition 3 | All preimages in finite toy, 987 length transitions | Keep |
| Preservation for every base function | Conditional | Larger native size and accuracy | Theorem 4 | Independent record replacement with key fixed | Keep scoped |
| Entirely native base image | Conditional converse | Statistical condition, larger native size | Theorem 6 | Hash collision moments and false-orientation bounds | Keep scoped |
| Security under independent assumptions | Unresolved | Specific distributions | Page 15 | No direct worst-case hardness inference | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Deterministic two-encoding function | Ordinary preimage task | Inapplicable | Inapplicable | All input strings for a three-bit noninjective key image | Keep |
| Sampling channel | Conditional bit law and midpoint | Inapplicable | Inapplicable | 12 repeated laws and six-atom symmetric law | Keep |
| Linear hashes | Planted vs uniform target moments | Inapplicable | Inapplicable | Every nonempty subset of cubes through three bits, all matrices through square | Keep |

[Plan and exact commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, TeX Live 2025, no seeds. The 24 records check auxiliary identities. No production sampler was changed and no empirical hardness conclusion is drawn.
