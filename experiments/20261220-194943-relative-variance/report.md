# Progress on equation (1) for the full Toffoli walk

**Verdict — keep the partial theorems for review. Inconclusive for the general inequality and Assumption B.** [Proof](proof.pdf) · [LaTeX](proof.tex) · [Plan](plan.md) · [Checker](check.py) · [Records](results.jsonl)

## Target

Use the [previous two-block experiment](../20261220-192810-two-block-security/proof.pdf#page=3). Even \(n\ge26\), \(M=2n^4+5,\ w=M-3,\ b=M^2,\ T=M^3\). The alphabet contains all ordinary positive Toffolis. Rightmost acts first. A step holds with probability one half. Otherwise it chooses uniformly among nonwrapping four-slot windows and redraws uniformly at the old product, including the old tuple. No other noise. The initial word is iid uniform. The full public comparison also includes the independent mark and terminal word, and uses one compulsory additional initial redraw at the mark in the second law.

Given a public root \(z\), run two ordinary \(b\)-step blocks to \(U,V\). A score is the acceptance probability of a polynomial-size nonuniform randomized classical circuit given \(z,V\), with exact integer coins as specified on page 2. At fixed \(z\), let \(A\) be the variance of the conditional mean of the score given \(U\), \(B\) its expected remaining variance and \(D=A+B\). The target is \(A\le(1-n^{-3})B\), averaged over roots with at least \(n\) doubled designated pairs.

**Correction.** In the exact formulation an efficient score can vanish away from a single hardwired root. Thus eventually within each polynomial budget the bound is required at every retained root. This was corrected on page 3 of the previous note. With additive error the localization argument can lose the entire error budget.

## Main results

1. **Relative loss from a random schedule.** If the conditional midpoint fractions \(A/D\) are bounded by \(c_\sigma\) on schedules chosen independently of the midpoint, the full fraction is at most \(\mathbb E c_\sigma\). Taking the norm of the mean before applying Cauchy–Schwarz avoids division by a tiny variance. This proves equation (1) at every root for functions centered separately at five windows whose starts are at distance at least seven. The fraction is below 0.463. Pages 4–5 include sums and overlapping windows.
2. **Size of the proved subspace.** For all but \(\exp(-\Omega(M\log n))\) of iid roots, a set of reachable words of endpoint mass at least \(1-\exp(-\Omega(M\log n))\) supports a subspace of relative codimension at most \(e^{-M/80}\) with midpoint fraction \(e^{-\Omega(M)}\) or smaller. This counts dimensions inside functions supported on that set. There is no distribution on efficient scores in this statement. Pages 7–10 prove the claim using complete cells, disjoint commutations and a sequence of nested sets that controls boundary effects.
3. **Every retained root.** Theorem 10 bounds the maximum mass of any word after the second block by \((3+2\sqrt2)/\sqrt M\). This proves (1) when a score differs from a constant on at most \(\lfloor\sqrt M/12\rfloor\) reachable words. Under the local condition on page 17 the exceptional set can be exponentially large. Neither result assumes irreducibility.
4. **Remaining efficient class.** An ordinary suffix of \(2w\) attempts gives at least \(k=(M+3)/8\) disjoint first centers except with probability \(e^{-\Omega(M)}\). Its conditional mean depends on \(4k\) gates of the word entering the suffix only through the individual products. The other letters and the full root remain available. No change to either public word in the experiment is proposed.

## First unproved step

For exact (1), [equation (7)](proof.pdf#page=11) asks for the bound on these product scores with the second block shortened by \(2w\) and multiplier \(1-2n^{-3}\). For the security implication, [equation (8)](proof.pdf#page=12) with \(Q=P\) uses two equal blocks and the original multiplier, allowing stretched-exponentially small additive error. Theorem 8 handles the suffix by overlapping the two-block intervals and controlling both ends of the resulting sum. It retains the full public input by reversibility. Neither premise is proved for arbitrary efficient product scores. In particular these functions can have large means on whole cells. The iO implication also needs the compiler in [Section 53](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex).

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Root quantifier | Proved | Nonuniform circuits, no additive error | Page 2 | Hardwire a failing sequence of roots | Correct prior text |
| Relative mixture inequality and centered scores | Proved | Independent schedule, indicated centering | Lemma 1 and Theorem 2 | Integer moments and exact schedule recursion | Keep |
| Dimension on high-mass reachable set | Proved | Asymptotic widths and typical roots | Theorem 4 | Cell count, radius injection and simultaneous erasure | Keep scoped to stated subspace |
| Efficient product reduction | Proved implication | Equation (7) for exact target | Theorem 6 | First-center invariance and variance decomposition | Keep |
| Security from the equal-block product condition | Conditional | Equation (8) with suitable error | Lemma 7 and Theorem 8 | Coefficient enumeration including partial intervals | Keep for review |
| Point masses and sparse functions | Proved | At least one doubled pair for Theorem 10, local condition for Proposition 11 | Pages 15–17 | Energy and shortest-path checks | Keep |
| General (1) and B | Unresolved | No full bound on efficient product scores | Pages 11–14 and 18 | Dimension does not settle alignment | Inconclusive |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Native short walk | Relative moments | Products preserved on all input states | No Hurwitz requirement | 3,159 comparisons, 11,421 conditional checks and 1,057 zero-variance cases | Keep |
| Redraw operators | First and last centers | Same product by enumeration | No Hurwitz requirement | 12 identities on all 6,561 length-eight words on three wires | Keep |
| Native energy | Smoothing and paths | Products preserved | No Hurwitz requirement | 243 roots and 5,433 reachable pairs | Keep |

The 91,496 schedules, two 32-state recurrences, five packing counts, 576 reorderings, and 391 interval coefficients check additional details. The finite inputs are outside the asymptotic regime. They certify no general security claim. No production sampler changed.

## Reproduction

Base commit 2fd03c2d382715024983f6dbe1bc3a86f889259d. The six prior untracked directories were present at the start. Only the correction in the most recent prior note was made outside this directory. The elementary gate and row helpers were copied from its checker. CPython 3.14.4, standard library only. pdfTeX 3.141592653-2.6-1.40.28 from TeX Live 2025. All inputs are fixed or exhaustive. No random seeds. All 22 records reproduced byte for byte.

~~~sh
out=/tmp/reversible-conditional-1220-relative
mkdir -p "$out"
python3 -B check.py > results.jsonl
python3 -B check.py > "$out/replay.jsonl"
cmp results.jsonl "$out/replay.jsonl"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex > "$out/1.txt"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex > "$out/2.txt"
cp "$out/proof.pdf" proof.pdf
~~~
