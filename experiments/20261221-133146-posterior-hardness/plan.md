# Worst-case to average-case for exact branch inference

Created 2026-12-21 at 13:31:46 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target

The original B pair of Section 53 with a randomized observation. For even n at least 26, ordinary positive Toffolis, rightmost acts first, M=2n^4+5, w=M-3 and T=M^3. Public iid X, public uniform independent mark I. Hold with probability one half and otherwise uniformly redraw a uniform nonwrapping length-four window at fixed product including its old tuple. Branch one adds a compulsory initial redraw at I. Both words pass through independent local channels on blocks of at most three letters. At the near-identity setting the chance either reported word changes is exponentially small. The distinct target studied here is exact Bayesian posterior inference of the fair branch conditional on the channel reports and I. The original security goal is a bound on all efficient single-sample acceptance gaps.

## Obligations

- Exhibit polynomial-size slot constraints for which support of the honest process decides arbitrary 3SAT. Check all-state products and a short fixed-length path in the yes case.
- Prove irreducibility of the joint probability polynomial and coprimality with the posterior denominator for every mark.
- Prove that the required grid is close to the query law and that two stages of interpolation tolerate a constant average error without an independence assumption across queries. Track rational bit sizes.
- Show which precision follows and why this does not prove security. Compare to the no-copy setting of the same channels.
- Verify with finite truth tables, native product paths, channel normalizations, polynomial restrictions, and rational decoding examples. No cryptographic attack testing.

## Reproduction

Run in this directory with CPython 3.14.4 and standard library only. Fixed or exhaustive inputs, no seeds. Raw records in results.jsonl and interpretation in report.md.

~~~sh
out=/tmp/reversible-conditional-1221-inference
mkdir -p "$out"
python3 -B check.py > results.jsonl
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~
