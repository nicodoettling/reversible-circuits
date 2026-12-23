# An average-case SAT problem at the original width

Started 2026-12-21 at 19:21:22 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target and obligations

Positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³, even n ≥26. At each zero-based attempt choose a uniform start even on a hold. With probability 1/2 redraw the four nonwrapping slots uniformly at their old product including self. Use iid uniform root and reveal both ordered endpoint words. Use the parity, coin and Walsh bit of the adjacent unmarked-bit note. Construct a finite sampler for the entire ordinary trajectory and independent time, keeping unused coins.

Use one binary random linear map of the D-bit trajectory tape into D+3n bits, shifted by one public expansion of a secret n-bit seed. Require existence of a matching assignment with positive sign. Prove statistical binding of the tape value for every expansion rule, including the case the expansion is not injective. For the reverse implication use one quantitative generator substitution. Verify the cases of injectivity and random Toeplitz matrices. Give a literal ordinary 3-CNF decision task with a uniform generator, a nearly balanced answer and no scoring promise.

## Finite controls

Enumerate small linear maps, uniform Toeplitz diagonals, planted tapes, injective and many-to-one expansions, and the actual existential labels. Verify the binding bound and the simulated law of a uniformly shifted tape. Test truth-table gate clauses. Check a tiny physical trajectory sign with unused bits and self-redraws. Distinguish binding of the tape from uniqueness of the entire satisfying assignment. No computational assumption is inferred from finite experiments.

## Reproduction

Run in this directory with CPython 3.14.4 standard library and TeX Live 2025. All inputs fixed or exhaustive, no seeds.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-committed-sat
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

Interpretation, sources and limitations go in report.md.

## Additional uniformity check

Before coding, include a universal polynomial-time expansion by enumerating programs, assigning disjoint seed blocks and XORing their padded streams. Use a fixed runtime convention with input rescaling. Check the doubling-to-long-stretch hybrid and the positivity of the surviving security exponent. The generator premise in this part is existential. The final formula generator should not depend on which secure implementation exists.
