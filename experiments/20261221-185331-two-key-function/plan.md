# Weak one-wayness and the hidden bit

Started 2026-12-21 at 18:53:31 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target and obligations

Positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³, even n ≥26. At each attempt choose a uniform start even on a hold. With probability 1/2 redraw the four nonwrapping slots uniformly at their old product including self. Use iid uniform root and reveal both ordered endpoint words. The secret sign is the eight-periodic color of a uniform attempt. Use the fixed-tape version with polynomially many coins and an explicit approximation error.

Seek a deterministic polynomial-time function of two independent uniform keys of length l=n 2^floor(n^δ) for rational δ in (0,1). Use a public stretch map per key with pairwise uniform tape blocks, or an approximation at a specified accuracy. No random coins beyond the input. Accept any preimage. Check whether ordinary weak one-wayness implies the native bound. Prove a matching conditional statement in the ideal public random function model, handling adaptive queries and distinct preimages. Quantify the difference between security in n and security in key length. No standard-model converse from ideal access.

## Finite controls

Enumerate small pairwise laws and check the majority and variance calculations under fixed and changing signs. Check deterministic expansion with extra deterministic summands, key decoding and preimage verification on a finite channel. Check first-query and alternative-preimage probabilities on a tiny fresh random-function space. Test the input-length indexing near jumps and skipped widths. These checks are algebraic, without any inference of one-wayness.

## Reproduction

Run in this directory with CPython 3.14.4 standard library and TeX Live 2025. All inputs fixed or exhaustive, no seeds.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-two-key-function
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

Interpretation, sources and limitations go in report.md.
