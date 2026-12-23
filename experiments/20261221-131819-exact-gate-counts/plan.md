# Exact gate counts and conditional erasure

Started 2026-12-21 13:18:19 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target

The native positive Toffoli walk of Section 53, all states, rightmost gate first. Even n at least 26, M=2n^4+5, w=M-3. Each step holds with probability one half. Otherwise it chooses a uniformly random nonwrapping window of length four and redraws uniformly at the old product, including self. The public start Z is iid uniform. The original security game includes both full words and a mark. It has no other noise. Here test the affirmative erasure bound in equation (17) of the Boolean agreement note at t=floor(M^3/n), using the actual last-center schedule. State any restriction on the terminal function and dependence on the public data explicitly.

## Planned proofs

- Prove a one-window Poincaré comparison for functions invariant under permutations of positions, using a directed change of a symbol, an exact equal-pair insertion comparison and a local Toffoli identity. Both gate symbol moves and multiplicity correction must be covered.
- Lift to a full layer through the symmetry of unused coordinates and the sum of variance losses. Check the dependence on block size. Test extension to separate contiguous counts, joint public information, and what remains for unrestricted scores.
- Investigate a separate worst-case to average-case path to support the original conjecture. Do not treat hardness of an auxiliary property as a proof of the cryptographic conclusion.

## Controls and risks

Check both types of Toffoli identities on all states for small widths, counts of directed moves, double counting of equal pairs, the projection comparison, and the shrinking symmetric remainder. Include repeated gates, atypical count vectors, clipping and holds. Main risks are assuming a uniform random order given a fixed starting word, losing a length factor in the layer sum, and incorrectly asserting that the walk projects to a Markov chain on histograms.

CPython 3.14.4 standard library. All controls fixed or exhaustive. No random seeds. Machine-readable records in results.jsonl. Conclusions and ledger in report.md. Run from this directory.

~~~sh
out=/tmp/reversible-conditional-1221-counts
mkdir -p "$out"
python3 -B check.py > results.jsonl
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~
