# Sampled line publisher: independent review, 2026-12-20

**Keep, partial.** [W](../binary-route/weak.md), including sections 5-6,
SHA-256 `1ac1d80a27b998becc20ba7e72448a85963f973fdda75ffc937ee2cdaa4e1ccc`.
W1-W7 check out with the qualifications below. The unrestricted utility
step is unresolved. This is the [December B](../plan.md) scalar interface
of [Q15](../resilient-shares.md), not a claim about a uniform bridge or
a proof of the external premises.

## Internal checks

* **W1-2 (32-80).** A line vote is the target flag plus the XOR of
  other flags. Complementing all 127 votes complements majority; the
  coefficient of X^64 in (1+X)^s over F2 is the threshold bit for
  0<=s<128. Substitution and Boolean multilinearization therefore
  give the stated coefficient vector. For fixed slopes, at a fixed
  column, the 127 sets of other rows are disjoint. Given A0, the
  ordinary raw flags are independent across rows with probability
  <=d 2^(-4m) by [Q9](../common-affine.md):156-190; the alternate
  Z flags use rate 2^(-4m). At least 64 sets must each contain a
  flag, so the exponent is at most 64(1/2-4)m=-224m. Do not condition
  this estimate on G, V, span or list success.
* **W3-4 (84-144).** In the [Q12](../square-switch.md):70-83
  coupling the programmed tuples have the same G, H and line tables.
  Conditional on both tuples and the view choices, absence of any
  residual at checked positions on either side places each coefficient
  difference in the common kernel. Translating all independent masks
  preserves their joint conditional law, even at kernel dimension zero.
  Charge bad checks before conditioning: 2 B V0 s0 p0 gives exactly
  the stated upper exponent, with no L0, J or M' factor. Slopes shared
  across squares and all other square coins may be matched. G is joint
  proof context, **not** a printed full table. Lines 135-136 concern
  pad programming: the ordinary issuer still uses its own generated
  coefficients, not the programming witnesses. After the switch the
  alternate issuer needs only G and fresh pad coins on that square.
  Thus [Q14](../vanishing-cover.md):274-299 applies with the original
  black-box bounds at enlarged sizes, without a cap decision.
* **W5-6 (148-189).** Off the sampled span, evaluation is a nonzero
  functional on the mask space, hence unbiased and independent across
  the L0 copies. On the span, one gets T exactly. A false unanimous
  one costs 2^(-L0) per unspanned view; a spanned error is covered by
  the unconditional W2 event. Only a true one needs some spanning view.
  At 176-178 require iid view draws given H,G for the power in W5,
  including fresh slope randomization across views if randomized.
  For dependent layouts substitute the actual joint miss probability;
  W2 alone does not imply the power. W6 gives V0 p_ij >= 2^(m/512-1)
  outside its tail. Since 12P <= 12m/2^20, multiplying the resulting
  W5 bound by 2^(12P+O(log n)) still gives o(1) per symbol.
* **W7 (230-288).** The repair uses only the common context. One
  fixed row overflow suffices to charge all offsets in that symbol.
  By exchangeability the expected missed fraction is the expected
  number of indispensable columns in s0+1 draws divided by s0+1.
  These columns are independent as vectors, even with repeated draws
  elsewhere. Thus the rank condition gives <=2^(-m), and Markov at
  the rounded cap gives <=2^(-m/2). No alternate rank bound is needed.
* **Length (191-228).** In [the binary report](../binary-route/report.md)
  (6), the grouped lookup works for arbitrary translated coefficients.
  With fixed slopes per view the line lookup has IM'/Q addresses,
  not one such table per H monomial. The other arm costs
  (I+M') O_d(2^(512dm)) times a polynomial. Parity concatenation
  via involutions and commutators gives identity or the intended
  5-cycle on all states, rightmost first. Charging V0 L0 copies
  and 4^(3 log2 V0 + O(log n)) costs <=2^(7m/256+O(log n)).
  The padded W7 arm fits the line price. With Q15:148-219's 1024P
  charge, 1/2-7/256-1/1024 > 1/3 and b-512dm>=512m. The claimed
  saving and padding fit. Checks, elimination and full tables are
  bounded poly(N) compiler work only. Use the stated finite cutoff.

## Weaker sufficient utility

**Proved modification, conditional application.** Pool corrections
within one party, *after* its inner decoder and before field correction.
Compute the preliminary field table from W3-5. Separately decode the
actual G by the same public inner decoder. On honest tapes this second
table is the true party output by Q9, even with arbitrary garbling coins.
Let E be the number of differing field symbols. For

    T = ceil(I M 2^(-m/6))

append up to T sorted (row, outer column, corrected symbol) slots with
live flags, empty on excess and always padded. Override on a live match.
This is one common function of G and the preliminary release, defined
even for arbitrary G; no comparison uses a private correctness oracle.
In W4 all squares' inputs to this function are coupled, and in the
simulator the selected G is simulated as before. Hence no new loss,
even when excess changes the whole list. Use independent party tapes.

Each slot needs poly(n) instructions by full-address equality and parity
of disjoint matches for the flag and value. Even charging the entire
wrapper to this arm gives log length at most

    h - (1/6 - 7/256 - 1/1024)m + o(n) < h - xi h

eventually, since the coefficient exceeds 1/8 and m>=8 xi h-1.
It suffices that Pr[E>T] <= eta0 for any fixed eta0<1/8 uniformly
over party inputs, by Q15 section 6 (or <1/2 with its retuning).
On no excess every symbol is correct. The vote is on final scalar
outputs of independent unchecked packages, with verification only last.

Here is a concrete relaxed **rank criterion**. Increase the compiler-only
sample size to s=2^floor((223-1/64)m), retaining V0. W4 is still
<=2 C_d 2^(-3m/256). Given honest H,G and the first view's slopes,
for each row allow any subspace of dimension r_i containing all but
a fraction q_i of the **one** columns (normalize the omitted count by
M', not by the number of ones). Choose before the samples; this
subspace is for the proof only. In the exchangeability argument at
most r_i indispensable one columns lie inside, and the expected
number of outliers drawn is (s+1)q_i. Thus, writing avg for the
uniform row average and using only this view for coverage,

    E[E]/(IM) <= (M'/M) [ avg_i E[q_i + r_i/(s+1)]
                           + V0 (p0 + 2^(-L0)) ].

Indeed a wrong symbol needs some wrong inner bit in its own disjoint
offset block. Uncovered zeros need no coverage charge. For example
avg_i E[q_i] <= 2^(-m/5) and avg_i E[r_i] <= 2^((222+3/4)m)
suffice: the rank ratio is <=2^(-15m/64), and 12P+O(log n)
in log width leaves both exponents above m/6. Markov gives o(1)
overflow. This tolerates unrestricted outlier rank and needs no
per-row guarantee. Neither these averages nor the weaker bound on
actual decoded disagreements has been shown on general Q15 inputs.
The formal feature count alone does not supply them.
