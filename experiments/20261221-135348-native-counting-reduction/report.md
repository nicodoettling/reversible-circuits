# Counting from approximate erasure fractions

**Verdict — keep as an author proof for review.** [Proof](proof.pdf) · [LaTeX](proof.tex) · [Plan](plan.md) · [Checker](check.py) · [Records](results.jsonl)

[Eight-page overview of the five notes](overview.pdf) · [Overview source](overview.tex)

## Main result

For **each fixed rational** \(0<\gamma<1\), there is an explicit efficiently sampled family of bounded scores. A polynomial-time procedure computing the original erasure ratio \(J_t/W_t\) to additive accuracy \(2^{-n^\gamma}\) on 99% of these random scores for all sufficiently large even widths would yield randomized polynomial-time **exact counting of satisfying assignments of arbitrary 3CNF formulas**. This implies NP = RP in the uniform setting. The nonuniform version gives polynomial-size circuits for exact 3SAT counting. These are reductions, without a new complexity separation.

The native stationary model and conditional data are unchanged from [equation (17)](../20261220-201327-boolean-agreement/proof.pdf#page=21). Even \(n\ge26\), \(M=2n^4+5,\ w=M-3,\ T=M^3,\ t=\lfloor T/n\rfloor\) or any specified time through \(T\). The root is iid uniform. Positive Toffolis act rightmost first. Hold with probability half and otherwise redraw a uniformly chosen nonwrapping window of length four uniformly at its old product including itself. The public root is retained throughout. J additionally retains the schedule, products at the disjoint last centers, and uncovered letters.

The random input is a **score description**, with two fixed bits, three small coefficients and two independent products of dense random tables on a prefix. One partition has groups of up to three positions that may be distant. The other has singletons. The layout depends on the width and exponent only. It is fixed before sampling. The random tables have logarithmic bit length per entry. Every random input has \(W_t\ge J_t\ge1/1024\) eventually.

## Proof in brief

1. **Calibrate the quotient.** A first-letter bit and a parity at 512 spaced positions have separated erasure ratios. Polynomial fitting on a fixed grid of coefficients recovers the covariance \(J_t(F,H)\) to within a constant times the oracle error, despite a quarter of the grid being erroneous. No full trajectory denominator has to be reconstructed.
2. **Get a short denominator.** Averaging over the last priorities on a short prefix changes the covariance by a negligible, explicitly bounded amount. A constant number of wiring patterns for four-gate windows gives a polynomial common multiple of their fiber sizes. The local covariance then has a denominator of bit length \(O(r\log n)\) at prefix length \(r=O(n^{3\gamma/4})\). Rounding is reliable at the requested precision.
3. **Encode a count.** Each exact-one constraint occupies four gates. A marker alternating between two names forces a redraw at the precise block start. Its product then forces exactly one selected occurrence. Unique-extension AND gates and equality links keep the architecture independent of the input. All satisfying assignments contribute the same mass.
4. **Decode.** Two lines of randomly shifted tables suffice. One turns off all clauses and cancels the normalization, including the unknown priority probability. A polynomial decoder handles errors with only a marginal success hypothesis. The construction is polynomial with very large constants.

[Proposition 6](proof.pdf#page=15) gives a simpler posterior result. The hidden bit asks whether the last representatives were refreshed. Two locally weighted observations suffice. This differs from [the earlier posterior result](../20261221-133146-posterior-hardness/proof.pdf), which uses the original B bit and a near-copy report with a finer precision requirement.

## Scope of the evidence

This improves the precision and counting consequences of the [earlier exact-ratio reduction](../20261221-133904-native-variance-hardness/proof.pdf). The input distribution changes. The earlier worst-case constant-gap result allows tiny variance. Here every random score has substantial variance, and inverse-polynomial approximation is easy by forward sampling. In fact every score on this distribution satisfies the conjectured lower bound for large n.

**No full-exposure security theorem follows.** The precision is at the same numerical scale as Assumption B. The oracle task is high-success numerical estimation on random score descriptions. A weakly correlated decision bit on a single pair of released words does not supply that oracle. The [hidden-pair note](../20261221-134450-hidden-pairs/proof.pdf) contains independent positive results on the actual inequality and a restricted decision problem.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Stable covariance recovery | Proved | At most 1/4 bad coefficient probes in a good row | Lemmas 2–3 | Overdetermined exact and rounded controls | Keep |
| Rounding at stretched-exponential precision | Proved | Short prefix and stated time | Lemma 4 | Small full-alphabet fibers and finite-time correction | Keep |
| Equal weight per assignment | Proved | Fixed incidence design and alternating markers | Lemma 5 | Direct formula counts, private toggles and priority recursion | Keep |
| Average accuracy implies worst-case counting | Proved reduction | 99% success at stated precision and all large even widths | Theorem 1 | Separate normalized and corrupted line controls | Keep |
| Erasure-bit posterior | Proved reduction | Report channel on page 15 | Proposition 6 | All 64 small report pairs | Keep |
| Joint adaptive observation and variance transfer | Proved given the two stated modular estimates | Fixed positional masks and adaptive odd-modulus columns satisfying the separation conditions | Overview, Theorem 1 and Proposition 2 | Small joint law with 16 adaptive rules and 256 scores | Keep scoped |
| Assumption B | Unresolved | Would require a reduction from the one-sample decision problem | Pages 14–16 | Accuracy and information comparison | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Private gates | Forced equal-product marker windows | Disjoint toggle parity | Inapplicable | 625 tuples, 4,374 shifted starts excluded, 31 assignment patterns | Keep |
| Native small model | Conditional covariance | Product fibers on all eight states | Inapplicable | Nine lattice checks and 64 report pairs | Keep |
| Disjoint alphabet control | Interpolation on a smaller model | Fixed toggle products | Inapplicable | Three degree-eight lines with two bad values each | Keep |

The fixed skeleton agrees with exhaustive evaluation on 265 formulas. Priority probabilities agree from opposite recursions for 4, 8 and 12 slots. An initial square-system check using pivots after rounding was unstable. The final overdetermined control fits 19 unknown entries from 162 equations after dropping a known quarter of the rows. The maximum entry error at 160-bit rounding was below \(2\cdot10^{-39}\). The proof uses large-subset feasibility with unknown errors. These checks cover separate components and do not implement the entire asymptotic oracle reduction.

The overview combines the conditional estimate (11) in the earlier Boolean agreement note with Theorem 5 of the hidden-pair note. A separate exact finite probability-space control checks the total variation and conditional variance transfer on 16 adaptive rules and 256 Boolean scores for each of two information sets. It checks the combination step only.

## Reproduction

Base commit 2fd03c2d382715024983f6dbe1bc3a86f889259d. CPython 3.14.4 standard library, pdfTeX 3.141592653-2.6-1.40.28 from TeX Live 2025. All inputs fixed or exhaustive. No random seeds. All 15 records reproduced byte for byte.

~~~sh
out=/tmp/reversible-conditional-1221-counting
mkdir -p "$out"
python3 -B check.py > results.jsonl
python3 -B check.py > "$out/replay.jsonl"
cmp results.jsonl "$out/replay.jsonl"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex > "$out/1.txt"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex > "$out/2.txt"
cp "$out/proof.pdf" proof.pdf
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" overview.tex > "$out/o1.txt"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" overview.tex > "$out/o2.txt"
cp "$out/overview.pdf" overview.pdf
~~~
