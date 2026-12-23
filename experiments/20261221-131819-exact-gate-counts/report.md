# Exact counts of every gate

**Verdict — keep as an author proof for review. Full erasure and Assumption B remain unresolved.** [Proof](proof.pdf) · [LaTeX](proof.tex) · [Plan](plan.md) · [Checker](check.py) · [Records](results.jsonl)

## Target and result

Use [equation (17)](../20261220-201327-boolean-agreement/proof.pdf#page=21) of the Boolean agreement note. For even \(n\ge26\), \(M=2n^4+5,\ d=n\binom{n-1}{2},\ w=M-3\), use all ordinary positive Toffolis, rightmost gate first. The public input is iid uniform. Each step holds with probability one half. Otherwise it uniformly redraws a uniformly chosen nonwrapping window of length four at its old product including itself. No additional noise. Keep the root, hold and location schedule, products at every location whose last overlapping redraw was centered there, and every letter outside those windows. The expected residual variance of a score is \(J_t\), and its expected variance given the original root is \(W_t\).

For every sufficiently large even \(n\) and every \(t\ge w\), let \(F\) be any real function of **all exact gate counts**, possibly counted separately on fixed contiguous intervals of length at least \(4d\). For this root-independent score, Theorem 1 proves

\[
 J_t(F)\ge\frac{n-3}{250000d^2}\operatorname{Var}_{\pi}F
      \ge \Omega(n^{-5})W_t(F).
\]

This beats the \(n^{-6}\) requirement eventually with no error. Theorem 8 permits a joint function of those exact counts and a specified collection of \(\Theta(M)\) public bits from the root, with error \(e^{-\Omega(n)}\) for bounded scores. That transfer uses Theorem 6, equation (11), of the [earlier note](../20261220-201327-boolean-agreement/proof.pdf#page=15) with the full schedule retained in reverse. For this class the public observation is restricted. In particular, applying a further conditional walk to a count statistic may destroy position symmetry. No conclusion of full security follows from this class alone.

**Full public root for a different class.** [Theorem 9](proof.pdf#page=13) proves the requested \(n^{-6}\) bound with stretched-exponentially small additive error when the score is affine in the counts or a bounded quadratic with centered matrix of rank at most \(n^{1-\delta}\) for fixed \(0<\delta<1\), or with constant diagonal after centering. The root may choose all coefficients arbitrarily. This includes normalized squared distance of the two histograms. Retaining equal adjacent pairs of the final disjoint redraws leaves order \(n\) independent uniform gate names. The proof compares their exact conditional variance to the difference between two conditional means. It uses no earlier modular theorem.

## Proof idea and claim ledger

The price of forcing two uniformly chosen letters to be equal is bounded in the required direction for every histogram once there are at least \(2d-1\) letters. Two relay identities compare the replacement of any one control or target with one-window erasure, after paying for two square recolorings. Symmetry of the score in unused positions then accumulates the losses of many successive disjoint projections. The count experiment is evaluated at the actual native endpoint. There is no assumption that the native walk projects to a Markov chain of counts.

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Single gate comparison | Proved | Position symmetry, indicated lengths | Lemmas 2–4 | Both wire orientations and pair density enumeration | Keep |
| Recovery of length factor | Proved | Symmetry on remaining coordinates | Lemmas 5–6 | Projection and variance identities | Keep |
| All exact interval counts | Proved | Root-independent function, iid input | Theorem 1 | Last-center and tensor comparison | Keep |
| Joint public selection | Conditional on prior modular proof | Fixed public masks satisfying distance condition | Proposition 7 and Theorem 8 | Schedule reversal and conditional second-moment transfer | Keep scoped |
| Full-root affine and quadratic scores | Proved | Centered matrix satisfies the stated rank or diagonal condition | Theorem 9 and Lemma 10 | 4,972 assignments, 60 moment formulas and 300 mean differences | Keep scoped |
| Full erasure | Unresolved | Requires unrestricted terminal score and public input | Page 12 | No closure of histogram functions under arbitrary continuations shown | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Native relay replacements | Equal products | All states on 4 through 9 wires | Inapplicable | 4,226,304 evaluations | Keep |
| Rank averaging | Projection algebra | All products preserved | Inapplicable | 6,561 length-eight three-wire words and 47 vectors | Keep |

Also checked 32,396 complete count profiles and 126,125 schedules. No production sampler changed. Base commit 2fd03c2d382715024983f6dbe1bc3a86f889259d, eight earlier untracked directories. CPython 3.14.4 standard library and pdfTeX 3.141592653-2.6-1.40.28 from TeX Live 2025. All inputs fixed or exhaustive. No random seeds. All 30 records reproduced byte for byte.

~~~sh
out=/tmp/reversible-conditional-1221-counts
mkdir -p "$out"
python3 -B check.py > results.jsonl
python3 -B check.py > "$out/replay.jsonl"
cmp results.jsonl "$out/replay.jsonl"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex > "$out/1.txt"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex > "$out/2.txt"
cp "$out/proof.pdf" proof.pdf
~~~
