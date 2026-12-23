# Boolean agreement and gate counts

Created 2026-12-20 20:13:27 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target

Push further on equation (8) of the [relative variance note](../20261220-194943-relative-variance/proof.pdf#page=12) and seek a reduction to a known mathematical problem. The original security target is Assumption B of Section 53. Even n at least 26, ordinary positive Toffolis in lists of length M=2n^4+5, rightmost acts first. The public start is iid uniform. A step holds with probability one half. Otherwise it chooses one of w=M-3 consecutive nonwrapping quadruples and uniformly redraws at the same product, including the previous representative. No other noise. Two blocks of length b=M^2 for (8), native time T=M^3 and a public uniform initial mark for B. Test model is polynomial-size nonuniform classical. Any enlarged circuit bound in a sufficient premise must be stated separately.

## Planned results and checks

- Prove a Cheeger-type implication for Boolean disagreement at a public root without assuming a root-dependent median is efficient. Track threshold precision, score randomness and operation counts. Distinguish a sufficient condition for the two-block inequality from the weaker condition directly sufficient for security.
- Reduce the Boolean condition to balanced noninteractive agreement with public side information. Check rare events, imbalance due to public data, and the number of copies.
- For modular histograms of gates on selected positions prove uniformity given a midpoint up to controlled error. Check disjoint-window order, masks with dependent rows, conditioning on the emitted word, and finite time. Keep exact counts and whole-word invariants separate.
- Run fixed, exact controls for the sweep, XOR identity, overlapping time averages, local gate swap, rank and Fourier computations. There is no sampler change and no cryptographic attack testing.

## Reproduction

CPython 3.14.4 standard library. All controls fixed or exhaustive. No random seeds.

~~~sh
out=/tmp/reversible-conditional-1220-agreement
mkdir -p "$out"
python3 -B check.py > results.jsonl
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

Interpretation and claim ledger in report.md.
