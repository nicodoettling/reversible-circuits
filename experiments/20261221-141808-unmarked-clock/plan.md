# Can the clock replace the public mark?

Started 2026-12-21 at 14:18:08 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target

All ordinary positive Toffolis, rightmost gate first, even n at least 26, M=2n^4+5, w=M-3. Start at an iid uniform public X. Each ordinary attempt holds with probability 1/2 or redraws a uniform nonwrapping window of length four uniformly at the old product including its original tuple. No noise. Compare a marked extra initial redraw at a uniformly random public index against no such redraw before T=M^3 ordinary attempts. The alternate public data are two complete words with elapsed time T or T+h, where h is a fixed positive integer. No trajectories or elapsed time are reported. This is a question about affirmative security proofs.

## Obligations

- Relate decision guarantees with and without the public mark using a signed sum of changes on a stationary reference path. Check which end can be extended, what remains fixed and the factor from laziness.
- Use reverse conditional centering and bounded differences to keep the size and advantage losses explicit. Account for the cost of clipping and finite draws. Verify limits when the lag, number of extra attempts or horizon is small.
- Distinguish polynomial and subexponential adversary budgets. Identify the exact step still needed at the polynomial-size stretched-exponential regime.
- Verify the signed identities by exact finite transition laws, small horizons, arbitrary reference lags, schedules, inclusive holds, and explicit path sums. No changes to the production sampler.

## Reproduction

CPython 3.14.4 standard library. Deterministic and exhaustive controls. No random seeds. See results.jsonl and report.md.

~~~sh
out=/tmp/reversible-conditional-1221-unmarked-clock
mkdir -p "$out"
python3 -B check.py > results.jsonl
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~
