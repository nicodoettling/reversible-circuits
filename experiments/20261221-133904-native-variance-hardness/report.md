# Hardness of computing the native variance ratio

**Verdict — keep as an author proof for review.** [Proof](proof.pdf) · [LaTeX](proof.tex) · [Plan](plan.md) · [Checker](check.py) · [Records](results.jsonl)

## Result

Use precisely [the erasure experiment on page 21](../20261220-201327-boolean-agreement/proof.pdf#page=21) with public iid root, even \(n\ge26\), \(M=2n^4+5\), \(t=\lfloor M^3/n\rfloor\) and ordinary positive Toffolis, rightmost gate first. Each step holds with probability one half, else redraws a uniform nonwrapping window of length four uniformly at its old product including itself. The full root is always retained. The data for J additionally retain the schedule, products at disjoint last centers and uncovered letters. The inputs describe score weights only. There is no observation channel.

**Theorem 1** gives two consequences for scores consisting of a first-letter bit and a product of local weights across triples of both words.

- The worst-case promise problem \(J_t/W_t\le1/3\) versus \(J_t/W_t\ge3/4\) is NP-hard even with positive denominator. Variance can be extremely small.
- On independent random dyadic score tables of logarithmic entry length, 99% success at exact ratio computation at all large widths implies NP = RP in randomized polynomial time or NP contained in P/poly for nonuniform polynomial size. The reduction needs 96D nonadaptive queries for \(D=2\lceil M/3\rceil\), and tolerates correlated errors. The same holds for the high-precision rounding guarantee on pages 9–10.

On **every** average-case input, \(W_t\ge J_t\ge25/32768\). Thus the original inequality is already proved on this family. Estimating the ratio to inverse-polynomial additive error on this family takes polynomial time by two-copy simulation. Computing low-order bits and establishing a lower bound are different problems. A proof for all efficient scores and Assumption B remain open.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| First-letter ratio | Proved | Sufficiently large even n | Lemma 2 | Last nonhold versus last surviving center | Keep |
| Support-event ratio | Proved | [Support construction, Theorem 1](../20261221-133146-posterior-hardness/proof.pdf#page=3) | Lemma 3 | Witness paths fit the shorter time | Keep |
| Worst-case constant gap | Proved | Positive variance, no uniform lower bound | Page 5 | Feasible and impossible native roots | Keep |
| Typical lower bound | Proved | Stated product table law only | Proposition 4 | Independent copies given the retained data | Keep |
| Average exact evaluation | Proved reduction | Correct on 99% of tables at every large width | Lemma 5 and pages 8–10 | Six native lines including common limits and separate cancellation tests | Keep |
| General erasure and B | Unresolved | Would require a bound uniform over efficient scores | Page 11 | High-precision evaluation has different quantifiers | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Seven-slot kernel | Fraction of variance erased | All updates preserve full three-wire product | Inapplicable | Twelve attempts, ratios 0.23936 and 0.93860 | Keep |
| Five-slot kernel | Two conditional second moments | All updates preserve product | Inapplicable | Explicit paths versus operator contraction, 126 line values, 12 corrupted | Keep |

The three-wire bit tests for one of three gates. These are control cases outside the stated asymptotic range. Additional checks include two instances of common-factor cancellation at maximum error tolerance and 3,975 rational rounding checks. No change to production sampler logic.

## Reproduction

Base commit 2fd03c2d382715024983f6dbe1bc3a86f889259d. CPython 3.14.4 standard library, pdfTeX 3.141592653-2.6-1.40.28 from TeX Live 2025. All inputs fixed or exhaustive. No random seeds. All 13 records reproduced byte for byte. The checker uses the adjacent posterior-hardness checker for small gate tables and rational decoding.

~~~sh
out=/tmp/reversible-conditional-1221-native
mkdir -p "$out"
python3 -B check.py > results.jsonl
python3 -B check.py > "$out/replay.jsonl"
cmp results.jsonl "$out/replay.jsonl"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex > "$out/1.txt"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex > "$out/2.txt"
cp "$out/proof.pdf" proof.pdf
~~~
