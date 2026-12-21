# Independent count for menu-reset

21 December 2026 on 146675c with direct drafts.
[Intermediate reduction](menu-reset.md), [Q110](../sorted-mixture.md),
[Q134](../component-probes.md), [Q24](../orbit-copies.md).
**Verdict: the intermediate bound fits.** Conditional on the
compared ordinary lists there; this is not a constant exponent
for growing q. NOT, CNOT and two-control Toffoli on n wires,
positive distinct wires, rightmost acts first.

1. The source exponent and print exponent have different budgets.
   At most 2^t-1 triples are used per packed source; a zero mask
   needs no operation. F3 uses constantly many copies of both
   source directions. Relabeling and isolated triples on the r
   slot wires use polynomial cost (Q24 Section 1); the controlled
   flip recursion has polynomial cost even without clean wires.
   Since 2^t<=2(q+2)^16 this is a fixed polynomial enlargement.
   Across slices (J E + O(2^t N/J))/N times p^(-t) is o(1)
   because kt<=alpha n/10^7. Amplification to first success can
   be coupled to unbounded repetition for this calculation only:
   an abort costs the full exhaustion probability, never divided
   by a pointwise conditional probability.
2. With i fixed, c_1 is constant when i!=1. A fixed live slot v
   requires ONE chosen-slice word per list position, evaluated
   by a translation of the original affine injection, including
   a translation by v on the actual slot bits. For i=1 use the
   slice v with zero high translation. The other J-1 slices need
   not occur in the printer. For one listed bit this is J
   mutually exclusive terms at (E+1)2^o(n) each; the conditional
   double swaps in [Q109 Section 4](../weak-reversible.md) add
   the terms linearly. The labels of the other examples, even
   the rival labels and the rejection decision, depend on the
   high block only. They are separate leaves at H poly(n) each,
   not part of each slot term. This statement remains true on
   both specialized comparisons of Q110: one substitutes the
   original x separately in each entire expression.
3. Let S=ceil(128(n+1)/gamma^2), gamma=p^(t-1)/(4t).
   Then log2(S+q+2)<=2 alpha n/10^7+O(log n).
   The initial Boolean membership work is O(log n) depth for
   polynomial q. Three-to-two carry-save on S bits uses at most
   4 log2(S+2)+O(1) stages, <40 AND/NOT layers per stage.
   Even a ripple sum uses <40(log2(S+2)+2) more. Comparison,
   first maximum and the two-index test use O(log n) more.
   Thus the 1024 log2(S+q+2)+O(log n) allowance counts paths
   with all repetitions via 4^depth. The high-table term after
   expansion saves at least

       alpha (1/8 - 4096/10^7) - o(1) > alpha/10.

   The J E term saves strictly more. With b=floor(alpha n/1024),
   the sort saves alpha(1/10-5/1024)-o(1)>alpha/12.
4. Set k'=floor(k/2) and d=floor(k'/100). For each low flip,
   (110.1) counts q copies of the sort and inverse up to a
   constant, poly(n) q N/2^b for interval flips and at most
   (q+1) 2^d N/2^b uncovered points. These are all at most
   poly(n) N/2^k'. The 4(E+q p N) discrepancy charge is
   separate: every bad sorted input belongs to at most one
   kept pair for that flip, across ALL q indices. This is also
   O(N/2^k') since log q=o(k). All omitted and erroneous
   points are repaired once per flip. R=P W^(-1) is even for
   n>=4; apply Q24 to R^(-1) and form R W.
5. In Q24, floor(k'/2)>=50d, so the second assembly term is
   at most N 2^(-22d). The first costs N 2^(-d), where
   d>=k/200-2. The remaining poly(n) factor fits under
   2^floor(n-k/1000) with padding slack because k/log(n+2)
   tends to infinity. The 2^o(n) probe loss was absorbed
   **before** this step, not treated as 2^o(k).

All counts are eventual. If there are fewer than K risks,
use the constant first index (no boosting). If exactly K
risks, capping simply gives the uniform law; one may also
use the same first-index shortcut. This avoids any empty
unsaturated denominator in a numerical implementation.
For >K risks the positive weights leave some uncapped.
The [intermediate note](menu-reset.md) supplies bounded
attempts, all-tape verification, padding, and the hybrid on
the actual equal permutations with possibly different source
lengths. No computational experiment or premise is used here.
