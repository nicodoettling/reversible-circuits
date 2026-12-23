# Quadratic observations of a hidden bit

Started 2026-12-21 at 18:38:23 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target and obligations

Positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³, even n ≥26. At each attempt choose a uniform start even on a hold. With probability 1/2 redraw the four nonwrapping slots uniformly at their old product including self. Use iid uniform root and reveal both ordered endpoint words. The secret bit is the eight-periodic color of a uniform attempt. Replace the exact random integers by a fixed-length sampler with quantified statistical error.

Build a public list of quadratic observations on independent fair input bits over the binary field. Test the positive implication from predicting one bit of the endpoint sampler to predicting one bit of this list by decoding. Use a garbled circuit with a fan-out bound and explicit private randomness. Check exactly where its privacy premise enters. Check the size and model of the external statistical randomized encoding result on the polynomial-size mod-2 branching programs, not just on the full walk circuit. Compare a planted bit with a public shift of one output coordinate. Track the distinction between an explicit incidence pattern and ordinary random systems.

## Finite controls

Verify exact correctness for all input labels and small truth tables including repeated ports, branch-program formulas with parity paths, masking of quadratic polynomials with fresh randomness, rational conditional distributions and the single-coordinate comparison identity. The tests verify syntax and correctness only. The average-case prediction bound is an independent open hypothesis. A mistaken size claim, an extra input-mask leak, or a gap larger than the accuracy required by the compiler would invalidate the transfer.

## Reproduction

Run in this directory with CPython 3.14.4 and TeX Live 2025. All inputs fixed or exhaustive. No seeds or nonstandard Python dependencies.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-quadratic-observations
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

Interpretation, sources, limitations and next changes go in report.md.
