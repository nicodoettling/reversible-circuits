# Exact inference for the stationary rewrite walk

**Verdict — keep as an author proof for review. The hardness result concerns the exact branch posterior under a specified observation. The original decision assumption remains open.** [Proof](proof.pdf) · [LaTeX](proof.tex) · [Plan](plan.md) · [Checks](check.py) · [Records](results.jsonl)

## Statements

Use the stationary pair from [Section 53](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex). Even \(n\ge26\), \(M=2n^4+5\), \(w=M-3\), \(T=M^3\), all \(d=n\binom{n-1}{2}\) ordinary Toffolis, rightmost gate first. The initial word is iid uniform. At each attempt hold with probability one half. Otherwise redraw a uniformly chosen nonwrapping window of length four uniformly at the old product, including the old tuple. The extra branch first forces a redraw at the independent public uniform mark. The branches have equal prior.

1. With one or two choices per triple of the old word and a prescribed endpoint, deciding positive probability at time \(T\) in the honest branch is NP-complete. This uses a reduction from 3SAT and paths of length at most \(M^2+2M\), with no asymptotic mixing hypothesis.
2. On each triple of both words, report the true symbol and an independent table of random odd weights except with probability \(2^{-n}\), when a uniform symbol and a table with one size-biased entry are reported. This postprocessing changes efficient decision gaps by at most \(2D2^{-n}\) allowing polynomial overhead, where \(D=2\lceil M/3\rceil\).
3. Exact posterior inference on 99% of these reports at all sufficiently large widths implies NP = RP for uniform randomized polynomial time or NP contained in P/poly for nonuniform polynomial size. The same implication holds for the all-size-biased channel, or evaluation on iid grids. This is a randomized polynomial-time worst-case to average-case reduction. The decision equivalence only applies to the near-copy version.
4. An efficient test with a small correlation need not estimate the posterior to the requisite accuracy. Even replacing the nearly faithful report by an exact copy could change the complexity of the low-order bits. The inference theorem does not prove security of Assumption B or of any obfuscator.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Constrained support | Proved | Standard NP-completeness of 3SAT | Theorem 1 | Truth tables, formula counts, all-state path checks | Keep |
| No common factor | Proved | Positive diagonal and swap support, conserved product, positive definite lazy kernel | Lemma 2 | Splice both kinds of block partition | Keep |
| Decision comparison | Proved | Efficient channel, original mark retained | Proposition 3 | Exact finite likelihood sums | Keep |
| Average posterior hardness | Proved reduction | 99% success, exact rational answers at all large widths | Theorem 4, Lemmas 5–6 | Two-stage recovery with corrupted answers | Keep |
| Version without copies | Proved | Both words iid marginally | Proposition 7 | Second moment does not assume independence of the words | Keep |
| Weak single-sample decision hardness | Unresolved | No reduction to exact inference proved | Pages 8 and 14–15 | Different accuracy requirements | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Encoded paths | Same-product local moves | 62,549 edits, 3,234,976 all-state checks | Inapplicable | Three satisfiable examples and a contradiction | Keep |
| Small honest and extra laws | Exact finite inference | All redraws preserve product | Inapplicable | Three wires, four slots, three attempts, 675 supported pairs, 392 queries | Keep |

The checker also verified 304 individual channel likelihoods and six synthetic rational decoding cases. These are implementation controls. No sampler logic changed. For the interpolation background see [Aaronson and Arkhipov, Theorems 9.2 and 9.3](https://www.scottaaronson.com/papers/optics-toc.pdf#page=87). The proof gives the rational decoding and discrete-grid arguments in full.

## Reproduction

Base commit 2fd03c2d382715024983f6dbe1bc3a86f889259d. CPython 3.14.4 standard library, pdfTeX 3.141592653-2.6-1.40.28 from TeX Live 2025. All inputs fixed or exhaustive. No random seeds. All 20 records reproduced byte for byte.

~~~sh
out=/tmp/reversible-conditional-1221-inference
mkdir -p "$out"
python3 -B check.py > results.jsonl
python3 -B check.py > "$out/replay.jsonl"
cmp results.jsonl "$out/replay.jsonl"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex > "$out/1.txt"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex > "$out/2.txt"
cp "$out/proof.pdf" proof.pdf
~~~
