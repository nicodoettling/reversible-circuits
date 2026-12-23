# From one hard pair to inversion on uniform inputs

Created 2026-12-21 at 19:37:49 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target

Uniform input, any preimage accepted, classical nonuniform circuits. Ordinary positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³ at even widths n≥26. Each ordinary step holds with probability one half. Otherwise redraw four gates uniformly at their product, including self, starting at an independent uniform nonwrapping location. No marked step in the function.

## Obligations

Draw two independent short prefixes, a common uniform suffix and a T-step release from one of the resulting roots. One connected pair at padded distance greater than 2T should suffice for inversion hardness on uniform inputs under a larger-size B. Prove the loss in prefix probability, conditional disjointness for every preimage, and amplification across independent rows without assuming a direct product theorem for circuits. Make the function sufficient for B by incorporating ordinary clock pairs as in the clock inversion note. Distinguish the base inversion implication, joint inversion obligation, size change, almost-everywhere and interval dependence. Check if bare NP ≠ coNP gives the right quantifiers. Check whether a standard one-way family independent of the walk can replace the premise.

## Finite controls

Enumerate a short line graph conditioned on a fixed pair and full product experiments at small sizes. Test the bound on arbitrary preimages using disjoint path balls and the change to a fixed source only on selected rows. Include an example of overlapping balls where changing the hidden bit is not excluded. Verify the base-parameter, rarity and input-size inequalities, clock reduction, and padding scale. A conclusion about computational hardness from a finite instance, a forward invocation of the very B to be proved, or a worst-case to average-case claim without the computational assumption would be a failure.

## Commands

In this directory with CPython 3.14.4 standard library and TeX Live 2025, no seeds. All cases exhaustive or fixed.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-prefix-inversion
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

See report.md for the ledger, limitations and verdict.
