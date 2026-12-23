# A hidden phase in the ordinary walk

Started 2026-12-21 at 14:52:12 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target and obligations

Positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³. Use iid uniform root, 1/2 hold, otherwise uniform nonwrapping window of length four and uniform same-product redraw including self. Even on holds sample a start. From an ordinary trajectory guess the window class modulo four at the earlier of two distinct uniform times without being given either time. Compare raw predictions with an independent label, and also use an exactly balanced label. Prove a sufficient condition for the original B at the same time and precision scale. Investigate the converse and the quantitative cost of the same-time step.

## Controls planned

- Exact matrix checks of triangular weighting and its transpose on overlapping three-wire Toffoli windows, including short horizons. Test noncommuting projections.
- Check the balancing channel and quantitative recovery of all phase contributions, including w congruent to two modulo four.
- Check the phase-cleaning telescope and fixed-length difference formula at several small parameters.
- Check the binomial smoothing constants, the polynomial budget and the boundary conditions for the exponent.

Failure modes include treating a hold as a visible action, giving the guesser a time or mark, commuting incompatible redraws, ignoring the unequal class sizes, using an earlier comparison than the hypothesis allows, and an exponential growth of circuit size when expanding a signed expectation. No empirical claim of prediction hardness is planned.

## Commands

From this directory, Python 3.14.4 standard library. All parameters fixed or exhaustive, no pseudorandomness.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-hidden-attempt
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

Interpretation, limitations and next changes go in report.md.
