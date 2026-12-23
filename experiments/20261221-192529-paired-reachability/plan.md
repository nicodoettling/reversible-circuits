# Distance between equivalent circuits

Started 2026-12-21 at 19:25:29 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target and obligations

Positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³, even n ≥26. At each attempt choose a uniform start and hold with probability 1/2, otherwise redraw four nonwrapping slots uniformly at their old product including self. The target is a pair of words of length 2M, scored by actual distance at most 2T in the unrestricted local rewrite graph. Moves across the join are allowed.

Combine a private choice of two prefixes with an ordinary stationary sample. The initial plan used a secret sign from an unmodified trajectory. Simplify the implementation by extracting an almost uniform mark from the common random suffix and using the marked distributions directly on the second half. On one branch the answer must be YES. Quantify how hardness of predicting the actual decision on even one prefix family implies B without a distance premise. In the converse allow any polynomial gap with a far connected pair. Derive a uniform prefix sampler using the existence of a demi-bit in the sense of Rudich, with all quantitative dependencies. Verify that only the information or distance statement is obtained from the demi-bit premise. Check the role of the short-3-CNF path lemma. Compare with the worst-case prefix construction. Include a variant where the two inputs are always equivalent if available.

## Finite controls

Validate actual near paths and the effect of moves across the join on a small Toffoli system. Check the hidden mark distribution, signed advantage algebra, collision terms and telescoping. Test the direct-product nondeterministic counting bound on small finite examples. Check the universal image size and width exponents. A proof that forbids moves at the join, assumes known hard-generator circuits in a uniform sampler, treats nondeterministic hitting as ordinary indistinguishability, or assumes the hidden branch always equals the actual decision would be invalid.

## Reproduction

Run in this directory with CPython 3.14.4 standard library and TeX Live 2025. All inputs fixed or exhaustive, no seeds.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-paired-reachability
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

Interpretation, sources and limitations go in report.md.
