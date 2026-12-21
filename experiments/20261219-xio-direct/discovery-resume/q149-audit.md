# Q149 main estimate: two weighted complex projections

21 December 2026 at 146675c with the experiment delta.
[Q149](../random-cuts.md), Sections 1-4, SHA-256
5390e21be925bd6c36f402103d296f91636b7f350ca886795e31fdf36e65954f.
**Keep (149.4)-(149.6). No blocking error found.** Single-reader
independent proof check, not a proof of adequate budget on every
input. Same [December B](../plan.md) model and parameters as
Q149 Section 1, notably h=floor((D-k)/2), K=12(b+1)T and
epsilon=2^(-8(b+1)). [Alternative](sphere-survival.md).

## At one cut

Hold the entire actual past fixed. Write x for the entry and
z=uv for its tail. Rotate the first coordinate in each independent
matrix along the conjugate of u, keeping the same change of
basis in v. The two centered complex estimates of z are
independent with second absolute moment ||u||^2 ||v||^2/h:
the first-column energy contributes |z|^2/h and the other
columns contribute the difference by conditional variance.
The weights sum to one and their squared magnitudes also sum
to one. This proves (149.4), including all head cross terms
and without assuming independence between entries.

Given the first columns, the remaining error is circular,
possibly zero. The circular log average at radius r and
center a is log max(r,|a|) (integrable even at equality
unless both vanish). When |x|^2>epsilon, the center
x+z B/sqrt(h) is almost surely nonzero. The bound reduces
to a difference in log potentials at a=-sqrt(h)x/z for z
nonzero. For z=0 use the circular bound at x directly.
Values with |x|^2<=epsilon need no estimate.

* The standardized Gamma exponent on |y|<=h^(1/16) is
  -y^2/2 plus terms bounded by
  O(|y|/sqrt(h)+y^2/h+|y|^3/sqrt(h)), hence O(h^(-5/16)).
  Chebyshev gives both exterior masses <=h^(-1/8), so
  normalization on the interior gives the claimed TV rate.
  The mode is interior for h>1 and gives a uniform sup bound.
* The real map for the two weights has rows (1,1)/2 and
  (1,-1)/2. Its determinant is -1/2, not zero. Standard real
  normals give independent variance-1/2 coordinates. The two
  planar laws therefore have bounded densities, second moment
  one and L1 distance O(h^(-1/8)).
* For f_a(y)=log(|y-a|/(1+|a|)), the positive part is <=|y|.
  At 0<r<1/4 and |a|<=r^(-1/2) the negative-tail disk has
  area <=4 pi r. Otherwise membership implies |y|>=|a|/2,
  of probability <=4r. Layer integration gives a uniform
  bound on E f_a^2. Against the difference of densities p-q
  apply Cauchy-Schwarz with measure |p-q|, whose second
  moment for f_a is bounded by the sum of the two bounds.
  This costs O(h^(-1/16)), **uniformly** even as x/z tends
  to zero or infinity. The subtracted logarithm cancels,
  as does log(|z|/sqrt(h)). Circular averaging for the normal,
  squaring and clipping give exactly (149.5).

In particular the real column-energy fluctuation problem for
one unmodified sketch does not invalidate this proof. The
second complex coefficient is essential to this comparison.

## Finite and stopped uses

The one-step coupling is conditioned on the finite history,
not on the rank decisions of an ideal trajectory. Grid error
off the polar exceptional set is bounded using the log
derivative and square-root continuity. On that set the fourth
moment of the error costs at most a polynomial in B times
2^(-20 B^2) by the eighth moment. The stated L4 rate has
slack. Tensor contractions use conjugation, and determinant
rebasing over rational real and imaginary parts uses squared
modulus for comparisons. The deterministic norm growth costs
O(K(log R+log B)+b) bits before rounding, absorbed by B.
The conditional L2 estimate on the difference of projected
amplitudes therefore pays the 1/epsilon Lipschitz loss after
the squared entry comparison; no division by x is made in
the finite step.

For (149.6) the normalized mass process divides by the
**incurred predictable** costs only. An expensive stop
does not incur the proposed factor. The contraction is
conditional on entering a filtering round; a list stop
freezes the old mass instead. Killing all stopped branches
only for the restricted first-moment recurrence gives the
4^(-12(b+1)) term. Keep the stopped branches in the log
estimate. Here K h^(-1/16)=o(1) and the residual divided by
epsilon is o(1). The resulting upper bound for the no-halt
probability is asymptotically at most 1/8, sufficient for
1/4. There is no conditioning of the logarithm on meeting
a bill. At zero amplitude use the stated frozen-zero rule
and at T=1 no nontrivial projection is required.

The full comparison on verified success and the all-tape
fallback have the [Q148](q148-audit.md) dependencies; in
Q149 a negligible overall failure probability is additionally
needed. The main estimate does not supply the missing bound
on expensive halts.

**Appended check.** At SHA-256
ea597fe4c751079109e1bdf16dcd285c476f8144e07afe0865fa88e77778c2bf
the Section 5 standard library Python 3.14.4 command
`python3 -B experiments/20261219-xio-direct/check_random_cuts.py`
reproduced [the data](../random-cuts-results.json) byte for
byte: 64 moments with 625 atoms per case, 2,895 budget and
297 stopping checks. Those discrete moment identities do
not imply (149.5).
