# Relative variance for public-root Toffoli scores

Created 2026-12-20 19:49:43 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target and objective

Push on equation (1) in the [two-block note](../20261220-192810-two-block-security/proof.pdf#page=3). Even \(n\ge26\), all positive Toffolis, rightmost gate first, \(M=2n^4+5,\ w=M-3,\ b=M^2,\ T=M^3\). Public iid uniform word, uniform independent mark for the long comparison. A step holds with probability one half and otherwise redraws a uniform nonwrapping four-slot window uniformly at fixed product, including the old representative. No extra noise. Target the actual endpoint distribution from a fixed public root after two independent blocks. The score is a polynomial-size nonuniform randomized classical acceptance probability depending on the public root and terminal word. Compare the variance explained by the midpoint to the expected remaining variance. Check the effect of allowing the score to single out a root.

## Proof obligations

1. Obtain a relative bound by conditioning on independent second-block schedules. Check centering at separated windows, clipped neighborhoods, sums of interactions and vanishing variances.
2. Factor out a suffix to force insensitivity to many representatives, retaining all products. Quantify the cost of the different block lengths. Check whether a criterion at equal lengths suffices for the long comparison.
3. Identify the first open inequality. Distinguish exact relative control from additive error and avoid drawing an asymptotic conclusion from small controls.

## Exact controls and failure modes

Use deterministic standard-library Python. Check the schedule counts on small nonwrapping lines, endpoint coverage by exact recurrence, representative averaging for the three-wire native alphabet, variance decomposition using finite Markov rows, and coefficient accounting in overlapping sums. Risks include conditioning on the redraw ranks, reversing operator order, treating overlapping contacts as independent, losing the ratio for small variance, and dropping partial intervals at either end of the walk. No search for distinguishers or simulation of hardness. No sampler changes.

## Reproduction

Run in this directory with CPython 3.14.4. No random seeds. Raw results go to results.jsonl and conclusions to report.md.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1220-relative
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~
