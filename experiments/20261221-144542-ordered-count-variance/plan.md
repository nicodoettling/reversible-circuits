# Two-block variance for ordered letters and exact counts

Started 2026-12-21 at 14:45:42 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target and obligations

Positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, b=M², T=M³. Use iid uniform root, 1/2 hold, otherwise uniform nonwrapping window of length four and uniform same-product redraw including self. Test a sufficient proof of equation (1) with additive exponentially small error and room beyond its n⁻³ margin. The score sees exact per-interval counts on intervals of length at least 4d. In each cluster of about r=n^δ positions only the first position is omitted from the ordered observation. Target 0<δ<1/13, especially δ=1/14. Root choices initially independent, then extended through the established public observations.

## Controls planned

- Verify the fixed layer and spectral inequalities on small exact chains for arbitrary scores, including times 1, 2 and longer, and with constant scores. Compare operator expressions and direct conditional variances.
- Check staged exchanges with temporary disjoint gates. Include a repeated letter and two noncommuting letters. Check that the arbitrary permutations used only in hidden positions preserve the score data.
- Verify batched routing on permutations with hidden-only, visible-only, mixed, and same-cluster pairs. Check sample slot coverage budgets as exact integer inequalities.
- Check the exponent arithmetic, including limits for δ and the loss of two factors of the number of batches.

Potential failures include confusing an arbitrary position permutation with a legal gate rewrite, conditioning on a rare favorable configuration, a nonuniform intermediate law, a loss growing with every active cluster, and incorrectly interchanging an average over roots with a root-specific score. The numerical checks are controls for identities, not asymptotic evidence.

## Commands

From this directory, Python 3.14.4 standard library. Inputs exhaustive or fixed, no stochastic inference.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-ordered-count-variance
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

Interpretation, limitations and next changes go in report.md.
