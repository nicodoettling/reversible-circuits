# One-wayness with independent leakage

Started 2026-12-21 at 18:57:27 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target and obligations

Positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³, even n ≥26. At each attempt choose a uniform start even on a hold. With probability 1/2 redraw the four nonwrapping slots uniformly at their old product including self. Use iid uniform root and reveal both ordered endpoint words. The secret bit is the eight-periodic color of a uniform attempt. Use the fixed-tape version with polynomially many coins and an explicit approximation error.

Take L=n 2^floor(n^δ) for rational δ in (0,1). Give a public image of an independent uniform key and independent observations of the conditional channel on its individual bits. Compare ordinary preimage inversion to inversion given this leakage. Use a second input encoding to let any valid key holder re-create the output without needing the sampler tape. Make the model an ordinary deterministic function of a uniform input at all lengths. Check every preimage, length ratios, quantifiers and all changes in size.

Investigate a base image made directly from the native channel with one affine hash per sample block. It should be possible to use all cutoffs without advice. A successful converse will need a quantitative statistical separation in addition to the computational premise. Check the dependence on the compilation theorem and any worst-case assumptions. No argument can use the general existence of an unrelated one-way function to assume security under the new leakage.

## Finite controls

Enumerate the two modes and their preimage sets for a small noninjective function. Check midpoint classification, the hybrid inequality, and finite affine hash laws including planted right-hand sides. Verify the indexing and padding convention. Include a channel with no information. These tests are checks of probability and functional correctness, without inference of computational hardness.

## Reproduction

Run in this directory with CPython 3.14.4 standard library and TeX Live 2025. All inputs fixed or exhaustive, no seeds.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-one-way-leakage
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

Interpretation, sources and limitations go in report.md.
