# Can two blocks certify Assumption B?

**Verdict — inconclusive for full security. Keep the two sufficient conditions and the restricted security results for review.** [Proof](proof.pdf) · [LaTeX](proof.tex) · [Plan](plan.md) · [Checker](check.py) · [Records](results.jsonl)

## Target

The native game from [Section 53](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex) uses all ordinary positive Toffolis, rightmost gate first. Even \(n\ge26\), \(M=2n^4+5\), \(w=M-3\) and \(T=M^3\). The initial word is iid uniform. The mark is independent and uniform. A step holds with probability one half. Otherwise it chooses a uniform nonwrapping window of length four and redraws uniformly at its old product including itself. The second world makes one compulsory initial redraw at the mark. The full public view consists of the old word, mark and release. No noise. The goal is a stretched-exponential bound for polynomial-size nonuniform classical tests.

## Main proof attempt

The new route asks for a relative variance inequality on two blocks of \(M^2\) ordinary steps each. With a fixed start, a terminal score is the conditional probability of acceptance of an efficient randomized circuit given that start and the terminal word. Compare the variance accounted for by the first block with the expected remaining variance of the score in the second. Score coins are independent between copies.

Equation (1) on page 3 asks that the first contribution be at most \(1-n^{-3}\) times the second, averaged over iid roots with at least \(n\) doubled disjoint pairs. The omitted mass is at most \(e^{-n/4}\). Page 4 relates this condition to three shared-prefix probabilities and the [conditional expectation formulation of maximal correlation, equation (2)](https://mast.queensu.ca/~communications/Papers/max-cor-mi-priv-cwit15.pdf#page=2). The proof of the connection is included.

**Correction to page 3.** Because a nonuniform circuit can single out any hardwired public root, the exact averaged condition is equivalent to requiring the relative bound at each retained root within each polynomial budget eventually. This implication need not hold with an additive error. See the [follow-up proof](../20261220-194943-relative-variance/proof.pdf).

If (1) holds, Theorem 1 proves B with gap \(2^{-\Omega(n)}\). The proof retains the entire old circuit by generating it conditionally from an intermediate state via reversal. The \(T+1\) step horizon in the martingale makes the initial hold and redraw branches agree exactly with the two experiments at horizon \(T\). The original sampler is unchanged. The relative margin is required even for very small variances. We have no proof of (1) for the full alphabet.

Theorem 2 gives an alternative Poincaré condition using one local step and the actual time-dependent endpoint law. The stronger stationary single-word approach on page 9 would imply statistical security at some polynomial time. With the [prior 3CNF path construction](../20261220-172938-additive-transport-bounds/proof.pdf#page=10) and the [common-suffix argument](../20261220-184103-layer-security-reductions/proof.pdf#page=9), that would imply NP equals coNP. This obstruction concerns the stronger stationary claim. An unrestricted variance estimate should be treated cautiously.

Pages 15–16 give an exact comparison up to polynomial size overhead and a change of exponent. Write \(a_t\) for the variance of a score explained by the first \(t\) steps given the start, using a horizon of \(T+1\). Whenever \(a_T\) is substantial, the full target requires growth of \(\ln(a_T/a_1)\) on a positive power scale in \(n\). The entropy argument proves a logarithmic lower bound for \(a_T\) bounded below by a positive constant. When \(a_T\) is small the available bound may be vacuous.

## What holds without that assumption

- In the unchanged experiment, a centered interaction involving \(k\) fixed windows with starts at least seven apart has gap bounded by its supremum norm times \((6/7)^k + k e^{-2T/w}\). Theorem 5 specifies exactly how the centered part of the test must decompose. Arbitrary joint tests need not have this form.
- For a restricted view, retain the whole release, every old letter outside those windows, all their products and a public random linear summary of the old rank with \(\lfloor k/56\rfloor\) bits. Theorem 6 shows statistical distance at most \(2e^{-k/112}+2k e^{-2T/w}+2^{-k/112}\). The starts include the mark. This result cannot be applied directly to a release with the full old list public.

Both statements use the true native walk. In an infinite schedule the first overlapping redraws for separated windows have independent center choices. Conditioning on the schedule, a centered first redraw removes all dependence on the old representative at that window. The finite-time bound includes missed contacts and holds.

## Ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Two-block amplification | Conditional | Equation (1) or its error version | Theorem 1 | Exact variance and reverse-root identities | Keep for review |
| Conditional endpoint Poincaré route | Conditional | Equation (6) on a sufficient number of times | Theorem 2 | One-step total variance identities | Keep for review |
| Stronger stationary bound entails statistical security | Proved implication | Global energy inequality on retained components | Proposition 3 | Endpoint indicators, energy sum | Avoid using as an automatic premise |
| First contacts and centered interactions | Proved | Specified class of test functions | Lemma 4, Theorem 5 | Schedule enumeration and physical coalescence | Keep within scope |
| Compressed view | Proved | Independent public random matrix | Theorem 6 | Collision counts on four finite inputs | Keep within scope |
| Variance condition on controls | Proved for whole group, conditional for two gates | Separate alphabets, [earlier two-gate theorem](../20261220-113917-stationary-proof-couplings/proof.pdf#page=8) for the latter | Lemma 7 | Exact finite coverage recursion | Keep within scope |
| Variance criterion equivalent to B at some exponent | Proved comparison | Existing prediction identity, reproved in note | Proposition 8 and (12)–(14) | Centered product and information bound | Keep |
| Original B | Unresolved | Either sufficient condition would suffice | Pages 3–8 | No full-alphabet proof of the relative margin | Inconclusive |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Native short walk | Variance identities | All products preserved | No Hurwitz requirement | 31,590 entries for all three-wire words at lengths 4, 5 and 6 with three fixed vectors | Keep |
| Four physical schedules | Independence after successful contacts | All eight input states checked per word | No Hurwitz requirement | 26,244 representative pairs across four schedules | Keep |
| Whole group alphabet | Common component at fixed product | Product fixed by construction | No Hurwitz requirement | Coverage recurrence at lengths 4, 5, 8 and 11 | Keep |

The 145,962 schedules and 325 matrices are exhaustive in the specified small controls. Integer arithmetic and rational identities are used throughout, except for rounded display of coverage ratios. No asymptotic conclusion is drawn from these sizes. No production sampler was changed. The study is a positive proof attempt and performs no cryptographic attack testing.

## Reproduction

Base commit 2fd03c2d382715024983f6dbe1bc3a86f889259d. Five pre-existing untracked notes were left unchanged. CPython 3.14.4, standard library only, and pdfTeX 3.141592653-2.6-1.40.28 from TeX Live 2025. All inputs are fixed or exhaustive and no random seeds are used. All 21 records reproduced byte for byte. Run from this directory.

~~~sh
out=/tmp/reversible-conditional-1220-192810
mkdir -p "$out"
python3 -B check.py > results.jsonl
python3 -B check.py > "$out/replay.jsonl"
cmp results.jsonl "$out/replay.jsonl"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex > "$out/1.txt"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex > "$out/2.txt"
cp "$out/proof.pdf" proof.pdf
~~~
