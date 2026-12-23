# Hidden pairs at the diffusive scale

Started 2026-12-21 at 14:30:57 UTC, base 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target and claim

For even n sufficiently large, positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³. Use iid uniform root and 1/2-lazy uniform nonwrapping window of length four, uniformly redrawn at fixed product including self. Use sw to T steps with s=floor(αn²) for a sufficiently small absolute α. Keep full root and schedule. Test the intermediate lemmas for order n² conditionally independent common gate names in separated endpoint pairs. This targets conditional variation, not global uniformity.

## Controls planned

- Compute exact algebraic normal forms for q=1 through 4 gates with zero or one repeated wire incidence, every ordering and collision type. Check essential wires, quadratic toggles and isolated-letter insertion counts.
- Enumerate small reversible chains with two empty slots, finite reflecting bands, three-wire redraws and all accepted and rejected moves. Check exact detailed balance, maximal second-moment bound and contact before leaving.
- Check the signed displacements and variance constants for two interior positions.

Potential failures include loss of uniformity at band edges, conditional bias from choosing a successful pair, a name affecting an unrelated window or a later root, and a union bound that counts the same returning gate too often. Finite tests cannot establish the asymptotic probability or full security.

## Commands

From this directory, CPython 3.14.4 standard library. No seeds, all finite inputs exhaustive or fixed.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-diffusive-hidden-pairs
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

Interpretation, limitations and next steps go in report.md.
