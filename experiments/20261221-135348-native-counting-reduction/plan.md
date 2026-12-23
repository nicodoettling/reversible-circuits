# Counting from approximate native erasure fractions

Created 2026-12-21 at 13:53:48 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target

The original J/W quotient of the stationary Toffoli walk at t=floor(M^3/n) or t=floor(M^3/n^(1/8)). Public iid uniform Z, all ordinary positive Toffolis rightmost acts first, even n at least 26, M=2n^4+5. Hold with probability half and otherwise uniformly resample a uniform nonwrapping window of length four at its old product including itself. The order of redraw locations and the full root are retained when defining J. No observation channel is added. Only score tables vary, using two product terms and two fixed bits.

## Obligations

- Recover a bilinear conditional variance from constantly many approximate ratio probes under a constant error fraction. Verify a uniform positive lower bound on both variances on the random input law.
- Prove a short rational denominator for the ideal priority order of window locations on a prefix. Bound the exact finite-time difference at the requested stretched-exponential precision.
- Use an instance-independent grouping of slots. Recover the exact number of satisfying assignments of any 3CNF by two univariate restrictions, including forbidden and unconstrained assignments. Verify path products and why each full four-slot window is forced.
- Test the gadget and the skeleton, small priority orders, moment recovery, cancellation of normalizations, error correction and finite-precision arithmetic. Distinguish the inference problem from the original one-sample decision problem.

## Reproduction

The accompanying overview also combines the positional masks and hidden pairs into one adaptive observation. Validate the variance transfer and the two successive replacements on a small exact joint law.

Run in this directory with CPython 3.14.4 and standard library only. Fixed inputs, no seeds. Raw records in results.jsonl and interpretation in report.md.

~~~sh
out=/tmp/reversible-conditional-1221-counting
mkdir -p "$out"
python3 -B check.py > results.jsonl
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" overview.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" overview.tex
cp "$out/overview.pdf" overview.pdf
~~~
