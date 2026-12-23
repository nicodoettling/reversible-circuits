# Parity of all gate counts

Started 2026-12-21 at 14:38:05 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target and tested claim

Positive Toffolis, rightmost gate first, d=n choose(n−1,2), M=2n⁴+5, w=M−3, T=M³. Use iid uniform root, 1/2 hold, otherwise uniform nonwrapping window of length four and uniform same-product redraw including self. Use sw to T attempts with s=floor(αn²) for sufficiently small absolute α. Seek a direct total variation bound for a dense binary linear observation of all gate multiplicities, retaining the entire public root and schedule. Test whether order n/log n independent choices can be realized by meetings of three marked positions.

## Proof obligations and controls

- Check the two three-gate identities, the uniquely ordered two-gate part in the presence of two disjoint auxiliary letters, and uniqueness of the substitution. Use exact Boolean products and exhaustive targets, controls and order within one changed-target class.
- Check the translation-invariant gap chain on small states, edge lower bounds, detailed balance, geometric return calculation and the outward flow.
- Test the forward and backward martingale identity for a fixed sequence of product projections. Test pre-exit meeting counts by exact recursion and reversal.
- Check the directed neighbor frequencies and binary character cancellation on fixed columns.

Risks include a candidate sharing two positions with a different triple, movement changing the order of the interacting marks, conditioning on a rare contact, and assuming a fixed observation works for every adaptive choice. Finite tests only control the indicated identities.

## Commands

From this directory, Python 3.14.4 standard library. All parameters fixed or exhaustive, no pseudorandomness.

~~~sh
python3 -B check.py > results.jsonl
out=/tmp/reversible-conditional-1221-parity-triples
mkdir -p "$out"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~

Interpretation and next changes go in report.md.
