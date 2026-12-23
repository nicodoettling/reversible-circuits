# Worst-case unique witnesses and Assumption B

Started 2026-12-21 at 19:07:36 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target and obligations

Positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³, even n ≥26. At each zero-based attempt choose a uniform start even on a hold. With probability 1/2 redraw the four nonwrapping slots uniformly at their old product including self. Use iid uniform root and reveal both ordered endpoint words. Use the parity, coin and Walsh bit of the adjacent unmarked-bit note. The conditional channel is efficiently simulatable up to an explicit finite-tape error.

At n variables use Boolean circuits of at most 10n³ gates with exactly one satisfying n-bit input. Reveal one conditioned endpoint record per witness coordinate and a requested index. Test a uniform worst-case lower bound on weak prediction using polynomial-size nonuniform randomized circuits. Prove the comparison in both directions, separating assisted from unassisted hard instances. Use a self-contained affine isolation argument to quantify the latter by an ordinary worst-case circuit-SAT size hypothesis. Also examine a larger-size constant error version and a one-sided problem asking for full witnesses.

## Finite controls

Check calibration for asymmetric bit channels, including identical conditionals. Enumerate isolation probabilities at all affine cutoffs for small nonempty sets. Verify that sampling with and without a single assistance record gives the advertised difference on arbitrary bounded tests for a small finite channel. Check the unique-witness circuit restriction and full verification on truth tables, including unsatisfiable and multiple-solution inputs. Failure modes include reversing the worst-case quantifiers, counting promise failures as soundness, and overlooking the exponential cost of amplifying tiny bias.

## Reproduction

Run in this directory with CPython 3.14.4 standard library and TeX Live 2025. All inputs fixed or exhaustive, no seeds.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-worst-case-witness
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

Interpretation, sources and limitations go in report.md.
