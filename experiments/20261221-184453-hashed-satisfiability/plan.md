# An average-case satisfiability formulation

Started 2026-12-21 at 18:44:53 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target and obligations

Even n ≥ 26, ordinary positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³. Root iid uniform. Choose one of w nonwrapping window starts uniformly on each attempt. Hold with probability 1/2, otherwise redraw four letters uniformly at the old product including self. Use the complete ordered endpoints conditioned on one hidden color of a uniform attempt. First implement with a polynomial fixed tape and explicit total variation error. Add one fair coin deciding whether to substitute a fair bit for the requested color. This gives a bounded likelihood ratio and comparable supports.

Generate L=2^floor(n^δ) iid outputs, 0<δ<1 rational. Correlate their secret bits to a single fair sign through public fair signs. Test SAT for the public fixed sampler equations with the public signs as inputs and a random number of linear constraints on their private seeds. The label is actual satisfiability. No promise, threshold advice or posterior computation in the main generator.

Prove that a weak predictor gives an accurate nonuniform SAT heuristic by concentration of log fiber size under each orientation. Prove a converse lower bound on errors using separated expectations, pairwise independent hashing and hybrids. Distinguish quantifiers on widths, accuracy and size. Check how a known information gap would permit a constant error version.

## Finite controls

Exhaustively check a small nonsymmetric dyadic channel with shared and exclusive support, its smoothed preimage counts, concentration identities, affine hash transition bounds, and the random threshold loss. Include a completely uninformative channel. Check the gate encoding of ordinary SAT instances. The finite counts cannot establish a circuit lower bound.

## Reproduction

Run in this directory with CPython 3.14.4 standard library and TeX Live 2025. All inputs fixed or exhaustive, no seeds.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-hashed-satisfiability
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

Interpretation, sources and limitations go in report.md.
