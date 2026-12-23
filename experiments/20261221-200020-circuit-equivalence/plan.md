# From identity rewrites to ordinary circuit equivalence

Started 2026-12-21 at 20:00:20 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target

All ordinary positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³ at even widths n≥26. An ordinary attempt holds with probability 1/2, otherwise redraw four gates uniformly at their product, including self, starting at an independent uniform nonwrapping location. The positive branch is exactly a stationary pair of snapshots at lag T. The negative branch chooses a product-invariant aligned redraw, extracts equal pairs and replaces their identity by a padded product word for a satisfiable formula. The two words of length M are the full input. Score exact equality on all 2ⁿ states, with no promise on distance.

## Obligations

1. Show true equivalence for one branch and true inequivalence for the other on every run. Make the fallback explicit. Add a private pattern constraint to sparsify the truth table difference and test forward and inverse query bounds when the second word is withheld. State how this limited access differs from full exposure.
2. Transfer a marked predictor via phase invariance with polynomial loss independent of the construction of the satisfiable formulas. Prove the reverse comparison from a computationally indistinguishable unsatisfiable source and B.
3. Instantiate first with an ordinary quantitative pseudorandom generator and then internally with a smaller stationary pair whose bounded reachability is always satisfiable. Construct the alternate unsatisfiable source using B at a smaller width and one worst-case 3-CNF, for proof only. Audit all quantifiers and costs at polynomial size. Check the almost-everywhere and interval cases separately.
4. Clarify what is known, what remains an independent assumption, and the path to the project's compiler. Include a short guide to the related results and a file manifest for the current work.

## Finite controls

Validate the semantic support calculation on small formula product words and assignments with arbitrary auxiliary values, and the hidden pattern bound under forward and inverse queries. Check branching and fallback, range versus off-range examples, short path CNFs and collision choices. Exercise the branch comparison, polynomial loss and nested exponent accounting. The checks are not security trials.

## Commands

In this directory with CPython 3.14.4 standard library and TeX Live 2025, no seeds. All cases exhaustive or fixed.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-circuit-equivalence
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

See report.md for the ledger, limitations and verdict.
