# Information on long intervals

Started 2026-12-21 at 19:12:04 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target and obligations

Positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³, even n ≥26. At each zero-based attempt choose a uniform start even on a hold. With probability 1/2 redraw the four nonwrapping slots uniformly at their old product including self. Use iid uniform root and reveal both ordered endpoint words. Use the parity, coin and Walsh bit of the adjacent unmarked-bit note.

Given direct fixed-length paths for unsatisfiable formulas and unequal products for satisfiable ones as in Proposition 7 of the earlier additive-transport note, prove the statistical information condition on entire polynomial width intervals. Retain the existential certificate complexity of a probability gap through signed matrix identities. In particular, avoid unproved closure under complement or quantitative test counting. Check the effect of this result on the specific one-way function and the precise order of quantifiers. No full Boolean compiler as a dependency for this part.

## Finite controls

Check same-product fibers, padded suffix cancellation in the law of a fixed edge, and the ball probability telescope on a tiny exact kernel. Check decomposition of a signed test without using complement of an existential language. Test the direct conditional error accounting and the width interval exponents. A construction using access to all preimages or the ability to count accepting paths instead of recognizing a single certificate would not supply the stated existential bound.

## Reproduction

Run in this directory with CPython 3.14.4 standard library and TeX Live 2025. All inputs fixed or exhaustive, no seeds.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-witness-information
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

Interpretation, sources and limitations go in report.md.
