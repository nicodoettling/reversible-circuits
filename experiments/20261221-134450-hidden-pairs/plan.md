# Hidden equal pairs in a stationary walk

Created 2026-12-21 at 13:44:50 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target

The native erasure experiment with the full public starting word. All ordinary positive Toffolis, rightmost gate first, even n at least 26, M=2n^4+5, w=M-3. Start iid uniform, hold with probability 1/2, else redraw a uniform nonwrapping length-four window uniformly at fixed product including its old tuple. Use t at least sw where s is of order square root of n, up to T=M^3. The security implication uses a single time floor(T/n^(1/8)).

## Proof obligations

1. Show that in reversed stationary trajectories many nonadjacent pairs with identical labels can be kept hidden after conditioning on the complete public root. Check the effect of nondisjoint windows, initial or final boundaries, the chronology of a meeting, and correlations from the schedule.
2. Prove a covariance lower bound simultaneously for every direction. Use it to compare J with W for arbitrary bounded full-root quadratic count scores. Track the exponent in the sufficient condition for Assumption B. Avoid claiming closure under continuations.
3. Check small finite shuffles, collision erasures, crossing and counting bounds, masks, conditional covariance and moment bounds exactly. No testing of cryptographic attacks.

## Commands

CPython 3.14.4 standard library. Fixed and exhaustive inputs, no seeds. Raw output in results.jsonl, interpretation in report.md. From this directory use

~~~sh
out=/tmp/reversible-conditional-1221-pairs
mkdir -p "$out"
python3 -B check.py > results.jsonl
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~
