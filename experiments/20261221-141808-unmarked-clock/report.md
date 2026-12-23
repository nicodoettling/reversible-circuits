# Can the clock replace the public mark?

**Verdict — keep as an author proof for review.** [Proof](proof.pdf) · [LaTeX](proof.tex) · [Plan](plan.md) · [Checker](check.py) · [Records](results.jsonl)

## Result

[Section 53](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex) uses all ordinary positive Toffolis, rightmost gate first, even n at least 26, M=2n⁴+5, w=M−3 and T=M³. X is iid uniform. A step holds with probability one half. Otherwise it uniformly redraws a uniform nonwrapping window of length four at its old product including itself. The marked experiment shows X, the independent uniform location and the entire endpoint after T steps with or without a compulsory initial redraw there. The clock experiment shows only the two words at lag T or T+h.

Theorem 1 proves, with circuit overhead stated in the proof, a reverse bound of order
\[
  \sqrt{(M\log d+n+\log r)/r}
   +\sqrt{r(M\log d+n+\log r)}\,\delta_{T,h}+2^{-n}
\]
on the marked advantage for every positive horizon r. This uses a stationary reference path, an independent sibling at selected transitions, reverse conditional centering and triangular weights. It applies to h=1 or h=T without a phase restriction. For h=1 the clock gap is exactly the excess probability of predicting an internal hold coin from the full endpoints of a length-(T+1) trajectory.

- The two notions are equivalent at negligible advantage against all polynomial-size nonuniform tests. They are also equivalent with positive stretched-exponential size and advantage exponents, allowing changes to those exponents.
- Polynomial size with stretched-exponential precision in the clock problem suffices for marked tests with the stated Hilbert space factorization and efficient Gram evaluation. This includes comparison of arbitrary long feature strings for equality and processing a short message from either side.
- The general clock-to-marked reduction uses rh simulated attempts. Its size loss leaves the original mixed regime open. No conclusion that the native security assumptions hold follows.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Two clock inequalities | Proved | Stationary setup, explicit size enlargement | Theorem 1 | Literal path mass propagation and reverse conditional laws | Keep |
| Qualitative and quantitative comparisons | Proved | Corresponding budgets | Proposition 2 | Exponent substitution | Keep scoped |
| Hidden hold coin | Proved | Ordinary hold with replacement | Proposition 3 | 1,940 location checks | Keep |
| Gram comparison | Proved | Feature norms and Gram test | Theorem 4 | 105 projected norm bounds | Keep scoped |
| General implication at polynomial size and stretched precision | Unresolved | Would require a shorter simulation or a new inequality | Page 11 | Cost of simulating the reference horizon | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Native test kernels | Stationary transition identities | Products checked on all eight states | Inapplicable | 81 and 243 words, 240 summation identities | Keep |
| Reverse siblings | Conditional symmetry | All products preserved | Inapplicable | 18,090 choices and six exact marginals in a 15-word cell | Keep |

Base commit 2fd03c2d382715024983f6dbe1bc3a86f889259d, CPython 3.14.4 standard library, pdfTeX from TeX Live 2025. All controls fixed or exhaustive. No seeds, changes to production code or empirical security claims. The commands in [the plan](plan.md) generate the artifacts. The independent replay command is

~~~sh
python3 -B check.py > /tmp/reversible-conditional-1221-unmarked-clock/replay.jsonl
cmp results.jsonl /tmp/reversible-conditional-1221-unmarked-clock/replay.jsonl
~~~
