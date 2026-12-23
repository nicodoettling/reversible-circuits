# Planted recovery from whole circuits

Started 2026-12-21 at 18:29:01 UTC at 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target

Positive Toffolis on even n ≥ 26, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³. Use an iid uniform word, uniform nonwrapping start even on holds, fair hold coin, and uniform same-product length-four replacement including self. Conditional on the sign of one uniform secret attempt under the eight-periodic color of the hidden-attempt note, release just the two full ordered words. Study the weighted two-class graph on L=2^floor(n^δ) vertices, δ a fixed positive rational below one, with independent uniform signs on vertices and edge laws indexed by their product.

## Claims to test

1. A slight classification advantage converts to exact graph recovery using two-edge paths, and also to constant-gap detection. Recovery or detection in the other direction gives a weaker single-edge gap. Keep track of which size is polynomial in n and which in L.
2. Use the conditional Boolean compiler, the chosen-edge reduction and unrestricted temporal identities to show that under specified worst-case proof length lower bounds the graph is information-theoretically recoverable. This part gives no computational lower bound.
3. Identify the precise hardness premise and compare its channel and graph parameters with weighted stochastic block models.

## Controls

Verify the conditional sampler and the periodic coloring on finite local walks or in the previous exact checker. Test exact class and cycle marginals for small artificial channels, equality for forests, signs and centering, the error exponents and the witness padding inequalities. Small graphs cannot establish asymptotic hardness. Failure modes include extrapolating a polynomial vertex algorithm to a polynomial width algorithm, a minuscule TV signal, trying to infer computational weakness from distinguishability with no size bound, or assuming a general hardness result for all weighted graphs.

## Reproduction

Run in this directory with CPython 3.14.4 and TeX Live 2025. All inputs fixed or exhaustive, no seeds or nonstandard Python dependencies.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-planted-recovery
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

See report.md for the claim ledger, scope and remaining question.
