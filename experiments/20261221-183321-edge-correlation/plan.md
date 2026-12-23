# Computational thresholds for edge observations

Started 2026-12-21 at 18:33:21 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target and proof obligations

Complete graph on L vertices with iid fair latent signs and conditionally independent observed strings sampled by the product of endpoint signs. Null law uses independent equal mixtures. Main application is the preceding planted-recovery note. Positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³, no wrapping, 1/2 hold, otherwise exact uniform four-slot redraw at the same product including self. Use iid uniform initial word and the hidden uniform-time color at starts congruent to 2 through 5 modulo eight. L=2^floor(n^δ).

Test two computational criteria at fixed size with polynomial overhead. Detection should require squared one-edge correlation of order 1/L and recovery of order (log L)/L. Derive a universal bounded approximation to the one-edge posterior for small tests, accounting for the self-correlation and graph simulation budget. Prove converse sufficient scales with centered triangles and a truncated matrix estimate. Distinguish the prior model and restricted posterior assumptions in the lower bounds.

## Controls planned

- Exact finite clipped residual iterations, including a nonuniform base measure, clipping and small variance scores.
- Verify the null second moment and the single-flip entropy argument on finite channels.
- Check centered triangle variances and the combinatorial overcount for the even trace expansion.
- Compare resource scales and the role of exceptional edge likelihoods.

Possible failures include using an exponentially large likelihood table, invalid simulation of an adaptive graph procedure, missing log losses, two uses of a data-dependent feature with the same samples, and leakage from an unbounded posterior ratio. No algorithm testing a cryptosystem or measuring the native prediction advantage is planned.

## Commands

From this directory, Python 3.14.4 standard library. All parameters fixed or exhaustive. No random seeds.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-edge-correlation
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

Interpretation, limitations and next changes go in report.md.
