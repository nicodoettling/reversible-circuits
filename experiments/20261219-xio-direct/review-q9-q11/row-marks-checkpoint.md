# Q82 row marks: halfway audit

20 December 2026. **Keep, conditional at internal proof level.**
[Q82](../row-marks.md), [December B](../plan.md), N=2^n, rightmost
first, same wires, all disclosed fields and nonuniform poly(N)
comparisons at enlarged sizes. Scope: the implication from Q82
Section 1 and Q81's ordinary terms, not an issuer assumption or
external certification.

* Lines 95-147: for invertible H0 the bottom residual is
  mu V + X E_top + E_bottom exactly. The top y is the same at
  the two openings, not just identically distributed. In the
  marked experiment y=Yfull_top, V=Y+F_X(E'); the bottom
  program does not use y except for the final correction.
  The two factors of (-1)^(X y)_m cancel before averaging.
  Sampling H0 unconditionally with a common dummy or test value
  on failure proves the gap without a ratio. The invertible
  fraction >=1/4 and R/C>=1/2 give d/8.
* Lines 159-207: horizontal stacking and the diagonal support
  of w* make the dimensions match; 33/40 < 5/6. The coset
  statement conditions on A,G and the coset only, not T or
  the right-inverse flag. It holds even for zero L*. At P=4
  one of two v_i determines the other correctly.
* Lines 261-294: one G is enough. Fix a scan position, not
  a successful history. Generate past occupancy from the
  proposals independently of G, use the forced-set construction
  to obtain G and a response, and then regenerate **all** earlier
  linear responses on this G with their independent coefficient
  columns. No conditioning on numerical earlier outputs or
  invertibility of the top of H_j. Later values are uniform,
  so this position's proposal is no longer needed there.
  Reuse precisely the same response at both edge incidences.
* Lines 296-348: the argument change and the ordinary comparison
  are separate. At the former both openings are supplied; the
  label likelihoods normalize to p and 1-Bp. Both conditional
  coefficient draws have constant fiber size on every branch.
  Reuse the paired v_i and shared base draws everywhere. After
  all argument changes only the edge values are needed. No
  success conditioning in the costs tau or tau_T.

No blocking issue found yet. Next: finish rates and gain, and
investigate an issuer compatible with this projected interface.
