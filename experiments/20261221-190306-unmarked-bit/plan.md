# An unmarked bit at the original horizon

Started 2026-12-21 at 19:03:06 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target and obligations

Positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³, even n ≥26. At each zero-based attempt choose a uniform start even on a hold. With probability 1/2 redraw the four nonwrapping slots uniformly at their old product including self. Use iid uniform root and reveal both ordered endpoint words. Compare the manuscript's marked gap to predicting a single fair bit from this pair alone.

Use a selector derived from the first five distinct targets in the root. Under wire relabeling this supplies Walsh signs distinguishing all possible starts. Multiply these signs by the lazy coin and the parity of a uniform secret time. Verify the odd-horizon anticommutator identity and projection recovery. For the reverse implication use signed lazy transitions and binomial smoothing with an explicit tail bound. Check polynomial circuit cost, all root exceptions, and the difference between this bit and earlier phase-only statements. Apply the one-way leakage theorem at the original marked horizon. Optional variants include a first-step version and a phase parity.

## Finite controls

Verify the operator formulas exactly on noncommuting finite redraws at odd and even times including one and two. Test the Neumann remainder with signed powers and numerical bounds via integer arithmetic. Check orthogonality using actual permutations of wire names, selector rejection, tie cases on redraws, and an exact joint bit law on a small Toffoli walk. Failure modes include omitting the sign of a hold, applying the terminal reflection to a root-dependent selector before removing it, and unbounded coefficient growth in the inverse.

## Reproduction

Run in this directory with CPython 3.14.4 standard library and TeX Live 2025. All inputs fixed or exhaustive, no seeds.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-unmarked-bit
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

Interpretation, sources and limitations go in report.md.
