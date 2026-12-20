# Q72 probe check

20 December 2026. **Conditional, no blocking issue found** in
[Q72](../five-labels.md) Sections 3 and 5 for [December B](../plan.md).
Rightmost first; using the stated individual gaps and the requested
publisher's two properties only as inputs to a reduction. This checks
the probe uses, not the general transcript audit.

* With y=j XOR p, the first label is C^(-f_l(j)) S_l(j) Z(d)_y
  and the second is S_(l-1)(j) Z(e)_y. Multiplying the equality
  by S_l(j)^(-1) C^f gives exactly (72.4), with the e probe on
  the input. Affine coefficient substitution is invertible, including
  its constant shift. Even T=2 uses two distinct boundary draws.
  At a comparison call both supplied probe seeds must generate all
  other rows' corresponding operands and the public columns. No Z
  replacement in the public comparison.
* For the marked mean, conditioning on the second label stream
  and all Z values, an iid D on the first side gives exactly iid
  Bernoulli(1/5), since the offset permutes addresses. The centered
  mean is (4/5)(m1-m0), with statistic range five. Consequently
  m1-m0 >= 5 delta/8 eventually. This is a separate calculation
  from the row failure bound.
* For that bound, take the marginal event on **one row** and
  switch all its calls before replacing either Z. The event reads
  just the two probe tables, not their seeds; the bank and M take
  no extra probe or shift input. Given the frames, p and the two
  values at y, the other J-1 comparisons are independent with
  success 1/5. Each ordered probe pair has probability 1/25 at
  every y, so conditioning on it still leaves y uniform. The
  entire column, not just its addressed bit, therefore has the
  required conditional law. The frame-conditioned trial blocks
  are fresh even after previous trial scores are exposed; there
  is no selection on shared bank data or on successful rows.
  Shared rows require a union bound, not independence.
* Mean advantage per competitor is >= delta/40 on [-1,1].
  Hoeffding gives exp(-K delta^2/3200), and 5 times 4 competitors
  per position is correct. The two Z changes cost 2TK eps_Z per
  row, not per address. The score reader can use just the two
  precomposed public tables and the packed program. No probe
  table per row. The verification statement should mean a wrong
  **output bit or five-state output**, not that every incorrect
  intermediate permutation must be detected: two nonidentity
  products can give the same correct bit.

Next: rowwise simulation from the marked law and a separate direct
inner-product option without a punctured seed tree.
