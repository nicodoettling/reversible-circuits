# Balanced isolation of a trajectory

Started 2026-12-21 at 18:49:22 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target and obligations

Positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³, even n ≥26. At each attempt choose a uniform start even on a hold. With probability 1/2 redraw the four nonwrapping slots uniformly at their old product including self. Use iid uniform root and reveal both ordered endpoint words. The secret sign is the eight-periodic color of a uniform attempt. Use the fixed-tape version with polynomially many coins and an explicit approximation error.

For a nonempty subset of D-bit strings, sample a public random predicate. Compare the subprobability law of the unique selected element to a uniform element times a known constant independent of set size. Require exponentially small additive error in n. Test a mixture of dyadic rates with a correction coin. Bound the effect of replacing independent values by limited independence, including sets with very large expected occupancy. Apply to the complete sampler tape fiber and translate to a public polynomial-size SAT bit prediction question. Track which direction needs the restriction to be public.

## Finite controls

Check exact rational continuous integrals and finite grids for a range of set sizes, singleton and full included. Enumerate small binary linear projection families, the conditional table law and the local formula conversion. Compare the joint conditional distribution in a small channel with uneven multiplicities. Verify tied cases in the two-SAT-label version. A bias depending on fiber size, an implementation using exponentially many random bits, or assuming that conditioned instances are easy to generate would invalidate the transfer.

## Reproduction

Run in this directory with CPython 3.14.4 standard library and TeX Live 2025. All inputs fixed or exhaustive, no seeds.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-balanced-isolation
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

Interpretation, sources and limitations go in report.md.
