# Two unmarked words and ordinary walk inversion

Started 2026-12-21 at 19:55:04 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target

All ordinary positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³ at even widths n≥26. An ordinary attempt holds with probability 1/2, otherwise redraw four gates uniformly at their product, including self, starting at an independent uniform nonwrapping location. The positive branch is exactly a stationary pair of snapshots at lag T. The negative branch first refreshes an alignment determined by the common product, moves equal pairs to the front, substitutes a connected identity prefix and runs T attempts. The input is two full words. Score the actual shortest-path decision at threshold T.

## Obligations

1. Show an unmarked two-word equivalence by a phase chosen from the first two bits of the image of the all-ones input. Check invariance, typical weight under iid Toffolis and the signed test after wire relabeling.
2. Bound the number of records of moved pairs, conditioning of every intermediate edge, and the loss when padding a hard connected identity. Include the exceptional absence of repeated pairs.
3. Build a uniform source by independent random 3-CNF proofs on disjoint wires. Verify exactly where the extra Extended Frege lower bound or nondeterministic one-sided hypothesis is used. Separate the forward and converse implications.
4. Derive search and ordinary inversion consequences on plain stationary samples using a worst-case formula without assuming a way to find it. State the difference between NP ≠ coNP and eventual hardness.
5. Check what is needed to make the ordinary one-wayness implication run toward B. Keep the compiler dependency separate.

## Finite controls

Validate the product-based phase and its conditional averaging on complete three-wire Toffoli instances and small group actions. Test the birth-death law from individual gates, exceptional weights, stationarity and reversal. Replay deterministic pair extraction on small full words checking each legal edit, metadata reconstruction and failure branch. Test exact signed edge cancellation after selection on a toy model, including changing pair positions, and positive and negative geometric examples. Check all size exponents. Finite tests are controls for identities, never a proof of the computational assumption.

## Commands

In this directory with CPython 3.14.4 standard library and TeX Live 2025, no seeds. All cases exhaustive or fixed.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-stationary-proof-search
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

See report.md for the ledger, limitations and verdict.
