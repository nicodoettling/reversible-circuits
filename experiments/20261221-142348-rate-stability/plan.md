# Can one learn the rates from two endpoint circuits?

Started 2026-12-21 at 14:23:48 UTC on 2fd03c2d382715024983f6dbe1bc3a86f889259d.

## Target

All ordinary positive Toffolis, rightmost gate first, even n at least 26, M=2n^4+5, w=M-3. X is iid uniform. The native K holds with probability one half or redraws a uniform nonwrapping window of length four at its old product including itself. The target is Assumption B with both ordered words and a public mark, T=M^3. Auxiliary models have private homogeneous location rates. At a uniformly chosen start i the probability of redraw is (1+p theta_i)/2. The sign vector is sampled once per path. Nothing else in the kernel changes.

## Proof obligations

- Show that a rate comparison at two adjacent times removes the mark at polynomial cost. Separate comparison with a known baseline from learning a fair bit of an unknown random rate vector.
- Recover a first derivative at zero from ordinary positive, inverse-polynomially separated strengths. Track simulation errors and size losses at stretched-exponential precision.
- Use only a coarse majority bit of the private rates, keeping both complete endpoint words. Quantify a reverse statement under a longer observation horizon and small biases. Check whether a stronger reverse statement holds by conditioning on the location schedule.
- Verify every algebraic step on tiny exact native kernels including overlapping windows, endpoint reflection, Lagrange weights and the majority coefficient. Test the reversed implication at boundary cases. No estimates of cryptographic hardness from finite tests.

## Reproduction

CPython 3.14.4 standard library. All controls fixed or exhaustive. No seeds. Raw records in results.jsonl and interpretation in report.md.

~~~sh
out=/tmp/reversible-conditional-1221-rate-stability
mkdir -p "$out"
python3 -B check.py > results.jsonl
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
~~~
