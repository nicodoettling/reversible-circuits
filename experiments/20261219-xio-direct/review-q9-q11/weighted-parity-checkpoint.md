# Q85 checkpoint: conditional implication

20 December 2026. **Keep, conditional at internal proof level.**
[Q85](../weighted-parity.md), [Q84](../protected-rows.md),
[Q83](../parity-reader.md), [prior review](../binary-route/parity-reader.md).
The [December B](../plan.md) target uses N=2^n, complete same-wire
positive words, enlarged nonuniform poly(N) sizes and the stated
ordinary inputs, not an assumption that the voting program exists.

* Q84 uses the corrected D0=k^2+2k+2 for [X | W]. The retained
  row mask is zero before the full permutation. Off the part the
  slope of the PGF interpolation in Section 2 is as printed:
  the opposite linear terms cancel, leaving the difference of
  generating factors and hence a second finite difference.
  The two binomial smoothing bounds give O_c(1/q) also when q
  grows as in Q85. Reconstruction of the marked rows first
  conditions on the count, then the input-one and input-zero
  blocks. At fixed transform the matrix map bijects fibers,
  so it contributes no further likelihood.
* Q85 (85.2): given A and both shares, the independent public
  branches use fresh uniform translations, so the two moments
  are independent of the shares. Only then multiply. The mean
  of the squared conditional second moment needs the dispersion
  term in (85.2); the fixed-permutation Q83 bound supplies it.
  The dyadic grid implies v>=u 2^(-2L), controlling even relative
  errors through fixed K. No sign choice is needed for K even.
* Q54 applies to the two modes of the whole publication, not
  the two possible signs of a reading. The 1/2 is essential.
  At the repeated lift R is a fixed count given public parameters;
  the gain argument is conditional on the parent matrix, while
  the comparison uses a telescope without this conditioning.
  The unconditioned atypical-weight and rounding charges survive
  the polynomial number of parts and the bounds on proof size.
* The written price works, with strict slack. For the public
  examples take L a power of two to fit the dyadic convention;
  it suffices to round its required size upward. No tests run.

Next: a constant number of protected parts via a different mask
count, relative comparison transfer and a smaller carry cost.
