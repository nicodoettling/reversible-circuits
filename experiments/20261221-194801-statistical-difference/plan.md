# Statistical Difference between future walk laws

Created 2026-12-21 at 19:48:01 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target

All ordinary positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³ at even widths n≥26. An ordinary attempt holds with probability 1/2, otherwise redraw four gates uniformly at their product, including self, starting at an independent uniform nonwrapping location. The public pair of Boolean circuits uses a common array of triples of words and integer times. Score the actual Statistical Difference promise, conditioning success on the input meeting the promise. Tests receive both descriptions in full.

## Obligations

Apply the entropy chain rule to a random intermediate time of a walk from an arbitrary root. Use two ordinary T-step releases and the law of future samples. Average independent rows with a common hidden bit and a public row index to obtain a true TV promise. One branch should be close except with exponentially small probability without any mixing theorem. The boundary row at time zero with empty prefix should transfer the original B using the middle-snapshot characterization. Control unintended near and gap instances with the always-close algorithm. Conversely, show the role of one long prefix pair, the uniform demi-bit construction, arbitrary advice, and short path versus computational hardness. Check the original thresholds and convention against Sahai and Vadhan, JACM 2003, Section 3.1 and Theorem 3.1.

## Finite controls

Validate the entropy sum, common-clock future distributions, mixture TV identity, promise error accounting, two hybrid transformations with a prefix-conditioned initial state, and extreme distances on line graphs. Include stationary and nonstationary starts. Check every possible position of a time-zero row in the amplification argument. Use exact rational arithmetic for probabilities, logarithms with explicit numerical tolerance only for entropy. Failure modes include conditioning on the hidden branch instead of the true promise, disclosing private walk coins in sampler syntax, or requiring an efficient test for a promise violation.

## Commands

In this directory with CPython 3.14.4 standard library and TeX Live 2025, no seeds. All cases exhaustive or fixed.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-statistical-difference
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

See report.md for the ledger, limitations and verdict.
