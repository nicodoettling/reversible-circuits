# Evaluating the native erasure fraction

Created 2026-12-21 at 13:39:04 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target and obligations

Study the ratio J/W in the original equation (17) of the Boolean agreement note, without changing its observation. Start a length M=2n^4+5 word of iid uniform ordinary positive Toffolis, rightmost gate first, even n at least 26. At each of t=floor(M^3/n) attempts hold with probability 1/2 and otherwise uniformly redraw a uniform nonwrapping window of length four at its old product including itself. Keep the full public starting word throughout. J erases the representatives of disjoint last centers. W conditions on the root.

- Prove constant-gap worst-case hardness of the ratio even under positive variance for simple product-weight scores plus a single terminal letter test. Test the dependency on tiny variance.
- Reduce to exact evaluation on independent random weights. Check leading coefficients, cancellation and rational arithmetic. Verify the scores are actual polynomial-size acceptance means. Bound the total variance and J uniformly on these random inputs.
- Validate a small native law from exact distributions, including the last-center condition, representative erasure, a positive instance and an impossible instance. Check interpolation at maximum error tolerance and when the denominator loses a factor. Only the local moves, conditioning and algebra are being checked. No security testing.

## Reproduction

Run in this directory with CPython 3.14.4 and standard library only. Fixed inputs, no seeds. Raw records in results.jsonl and interpretation in report.md. Uses the independent support and decoder lemmas from the posterior-hardness note.

~~~sh
out=/tmp/reversible-conditional-1221-native
mkdir -p "$out"
python3 -B check.py > results.jsonl
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~
