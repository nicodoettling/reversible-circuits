# From clock leakage to Assumption B

Started 2026-12-21 at 19:15:46 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target and obligations

Positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³, even n ≥26. At each attempt choose a uniform start and hold with probability 1/2, otherwise redraw four nonwrapping slots uniformly at their old product including self. Use iid uniform root and reveal both ordered endpoint words. Key bits independently determine whether their repetitions are drawn at lag T or 2T. Use independent random tapes across records.

At rational 0<δ<1 use L=n 2^floor(n^δ), m=L⁸, R=2^floor(n^(δ/2)) and N=mR². Prove that weak one-wayness for a concrete deterministic length-preserving function with N input bits gives the actual B at T. Use near-linear length in the key size. Provide the proof of the required clock inequality and identify the assumptions for the reverse implication. Explain how to fix the base function without external primitives. Compare the argument with the same-size alternating and worst-case witness results. Preserve evidence and open questions.

## Finite controls

Verify the weighted clock telescope exactly for the three-wire native toy. Check the centering and semi-group terms separately. Check the two encodings on toy images, including arbitrary preimages, independence of repeated rows, sample cost slopes, length ratios and size of the alternative mode. Rebuild and replay the adjacent evidence. No inference of computational hardness from finite data.

## Reproduction

Run in this directory with CPython 3.14.4 standard library and TeX Live 2025. All inputs fixed or exhaustive, no seeds.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-clock-inversion
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

Interpretation, sources and limitations go in report.md.
