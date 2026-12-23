# Separated equal pairs and the full public root

**Verdict — keep as an author proof for review.** [Proof](proof.pdf) · [LaTeX](proof.tex) · [Plan](plan.md) · [Checker](check.py) · [Records](results.jsonl)

## Results

The model is exactly the [stationary walk of Section 53](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex), even \(n\ge26\), \(M=2n^4+5,\ w=M-3,\ T=M^3\), all \(d=n\binom{n-1}{2}\) ordinary positive Toffolis, rightmost gate first. The public starting word is iid uniform. Hold with probability one half, otherwise uniformly redraw a uniform nonwrapping window of length four at its old product including itself. The extra branch first forces a redraw at the independent public uniform mark. There is no other noise.

1. For \(s=\lfloor\sqrt n/10^6\rfloor\) and \(sw\le t\le T\), the reversed process leaves order \(n^{5/4}\) separated equal pairs whose names are conditionally independent uniform over respective allowed sets, even retaining the full starting word. Every two gate names are simultaneously permitted by at least a constant times \(n^{5/4}\) sets on the good event. Lemma 2 states the resulting covariance bound. The proof uses the native distribution, without modifying the walk.
2. With the full root choosing any bounded quadratic function of the histogram, [Theorem 1](proof.pdf#page=2) proves \(J_t\ge c n^{-31/4} W_t-e^{-\Omega(n)}\). This removes the matrix hypotheses in the [earlier count theorem](../20261221-131819-exact-gate-counts/proof.pdf#page=13) while relaxing its coefficient. [Proposition 4](proof.pdf#page=12) shows the new coefficient would suffice at time \(\lfloor T/n^{1/8}\rfloor\) if extended to every admissible score. The full implication requires arbitrary honest continuations, which can leave the quadratic class.
3. [Theorem 5](proof.pdf#page=14) gives **direct statistical security** when the terminal observation is a vector of sums of whole-word gate counts modulo an odd integer with the column separation condition (11). The initial word and mark are fully public and may select the columns. For example, count occurrences of any root-selected half of the alphabet modulo an odd \(q\le n^{5/8-\eta}\) for fixed \(0<\eta<5/8\). The gap for arbitrary processing is stretched-exponentially small. For fixed odd prime q the number of simultaneous suitable coordinates can be a small constant times \(n^{5/4}\).
4. [Theorem 6](proof.pdf#page=17) proves a relative two-block inequality at every root in a new typical set for these modular observations when the stated error budget is small. On the original retained set it proves an additive form with error \(e^{-\Omega(n^{5/4})}\). Neither set inclusion nor a result for unrestricted observations is asserted.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Many hidden names given the whole root | Proved | Stationary law and native kernel | Lemmas 2–3 | First-meeting products, inversion count and finite displacements | Keep |
| All quadratic scores | Proved | Range [0,1] and full-root choice | Theorem 1 | Conditional covariance formula and moment calculation | Keep |
| Amplification | Conditional | All efficient scores, exponent below \(8-\lambda\) at time \(T/n^\lambda\) | Proposition 4 | Block averaging and recheck of the public mark bound | Keep scoped |
| Whole-word modular sums | Proved | Odd q and (11), error as in (12) | Theorem 5 | Character products at four odd moduli | Keep |
| Relative two-block estimate | Proved | New typical set, stated dimension and error | Theorem 6 | Conditional Jensen and explicit small mixtures | Keep scoped |
| Full B | Unresolved | No result for general efficient continuations | Page 19 | Full terminal ordering remains outside the proof | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Shuffle and meeting | Same-product conditional choices | 196,608 evaluations on twelve wires | Inapplicable | 5,184 trajectories, 12,384 nonadjacent inversions, three choices of hidden name | Keep |
| Independent allowed sets | Conditional variance | No transition change | Inapplicable | 625 directions on 81 assignments and 540 relative variance tests | Keep |

The checker also covers 4,320 interior shuffles. Complex character sums use tolerance \(10^{-12}\). All other controls use exact arithmetic. No production sampler was changed. No finite example serves as proof of the asymptotic claims.

## Reproduction

Base commit 2fd03c2d382715024983f6dbe1bc3a86f889259d. CPython 3.14.4 standard library, pdfTeX 3.141592653-2.6-1.40.28 from TeX Live 2025. All inputs fixed or exhaustive. No random seeds. All 12 records reproduced byte for byte.

~~~sh
out=/tmp/reversible-conditional-1221-pairs
mkdir -p "$out"
python3 -B check.py > results.jsonl
python3 -B check.py > "$out/replay.jsonl"
cmp results.jsonl "$out/replay.jsonl"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex > "$out/1.txt"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex > "$out/2.txt"
cp "$out/proof.pdf" proof.pdf
~~~
