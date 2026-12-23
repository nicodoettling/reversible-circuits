# Which snapshot came in the middle?

Created 2026-12-21 at 19:41:33 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target

All ordinary positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³, even n≥26. From an iid uniform word, run 2T ordinary attempts. An attempt holds with probability 1/2, otherwise redraw four gates uniformly at their product, including self, starting at an independent uniform nonwrapping location. Release the three full words at times 0,T,2T in uniformly random order. The correct middle index is the position assigned to time T even on ties.

## Obligations

Show that the ability to identify the middle is equivalent to Assumption B with its original size and precision regime. For a test with an auxiliary reference, square the difference of its two conditional means by two fresh simulations. Bound both squared errors on the common component of two walk laws. This comparison must not depend on evaluating a likelihood or obtaining a conditioned walk algorithmically. Check the first-contact probability at the boundary, the reduction under reversal, and a generalization to labeled trees. Test whether a genuinely unmarked two-word problem can be obtained. Separate two-observation and three-observation statements.

## Finite controls

Validate by exact rational enumeration on native three-wire chains at small lengths and explicitly noncommuting auxiliary projections. Test the B to middle inequalities for all tests on a tiny state space. Include repeated words, T=0, no overlapping updates, and deterministic projection extremes as controls. Check the square statistic by independent summation, verify common-component domination by computing its mass from schedules, and check local edits on tree shapes. Failure modes include exposing an unreported mark or order, dropping tied triples, using a long telescoping path in the size reduction, or assuming the tester can compute a conditional mean exactly.

## Commands

In this directory with CPython 3.14.4 standard library and TeX Live 2025, no seeds. All cases exhaustive or fixed.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-middle-snapshot
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

See report.md for the ledger, limitations and verdict.
